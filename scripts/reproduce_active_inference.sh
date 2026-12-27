#!/usr/bin/env bash
set -euo pipefail
repo=$(cd "$(dirname "$0")/.." && pwd)
cd "$repo"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python_bin=${PYTHON:-python}
python_bin=$("$python_bin" -c 'import sys; print(sys.executable)')
mode=${1:-audit}
sha256sum --quiet -c experiments/active-inference/weights.sha256
if [[ $mode == audit ]]; then
    sha256sum --quiet -c experiments/active-inference/results.sha256
    "$python_bin" -m unittest discover -s tests -p test_active_inference.py
    exit
fi
if [[ $mode != replay && $mode != train && $mode != external ]]; then
    echo "Usage: $0 [audit|replay|train|external]" >&2
    exit 2
fi
# Each run gets its own workspace. Published timings are held fixed in the numerical replay.
mkdir -p "$repo/runs"
work=$(mktemp -d "$repo/runs/active-verify-XXXXXX")
export PYTHONPATH="$repo${PYTHONPATH:+:$PYTHONPATH}"
cd "$work"
mkdir -p experiments/active-inference runs
for old in frontier joint-input waveform-design closed-loop cross-current extended; do
    ln -s "$repo/experiments/$old" "experiments/$old"
done
if [[ $mode == external ]]; then
    ln -s "$repo/artifacts" artifacts
    mkdir -p runs/cross-current/raw
    cp "$repo/experiments/active-inference/morphology-source.json" experiments/active-inference
    "$python_bin" -m trace2spike.active_replay replay
    "$python_bin" -m trace2spike.active_replay latency
    "$python_bin" -m trace2spike.active_real score
    echo "Output directory $work"
    exit
elif [[ $mode == replay ]]; then
    ln -s "$repo/artifacts" artifacts
    cp "$repo/experiments/active-inference/spectral-runtime.npz" experiments/active-inference
else
    mkdir artifacts
    for path in "$repo"/artifacts/*; do
        if [[ $(basename "$path") != active-inference ]]; then ln -s "$path" artifacts/; fi
    done
    mkdir -p artifacts/active-inference
    cp -R "$repo/artifacts/active-inference/history" artifacts/active-inference/
    "$python_bin" -m trace2spike.active_data train valid design select test repeat stopping-cal
    "$python_bin" -m trace2spike.active_fit phase waveform timing transients prefix
    "$python_bin" -m trace2spike.active_observer train
    "$python_bin" -m trace2spike.active_observer development
    "$python_bin" -m trace2spike.active_design freeze
    "$python_bin" -m trace2spike.active_observer test
    "$python_bin" -m trace2spike.active_design score
    "$python_bin" -m trace2spike.active_properties
    "$python_bin" -m trace2spike.sequential_posterior
    "$python_bin" -m trace2spike.sequential_posterior --direct
    for stage in freeze calibrate score; do "$python_bin" -m trace2spike.sequential_stop "$stage"; done
    for stage in freeze time score; do "$python_bin" -m trace2spike.accuracy_budget "$stage"; done
    "$python_bin" -m trace2spike.spectral_data train valid design spectral-cal
    "$python_bin" -m trace2spike.spectral_fit encoder
    "$python_bin" -m trace2spike.spectral_fit diffusion
    for stage in freeze calibrate time; do "$python_bin" -m trace2spike.spectral_design "$stage"; done
    "$python_bin" -m trace2spike.matched_accuracy freeze
    for stage in fit freeze score; do "$python_bin" -m trace2spike.active_transfer "$stage" two seven nine; done
fi
"$python_bin" -m trace2spike.spectral_data spectral-test spectral-repeat match-test match-repeat
"$python_bin" -m trace2spike.spectral_design score
"$python_bin" -m trace2spike.matched_accuracy score
if [[ $mode == replay ]]; then
    "$python_bin" - "$repo/experiments/active-inference" <<'PY'
import sys
from pathlib import Path
import numpy as np
for filename in ("spectral-test.npz","spectral-repeat.npz","matched-90.npz"):
    with np.load(Path(sys.argv[1])/filename) as ref, np.load(Path("experiments/active-inference")/filename) as new:
        assert set(ref.files)==set(new.files)
        for name in ref.files:
            np.testing.assert_allclose(new[name],ref[name],atol=1e-6,rtol=1e-6,err_msg=f"{filename}/{name}")
print("All confirmations reproduce from independently regenerated voltages.")
PY
fi
echo "Output directory $work"
