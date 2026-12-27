#!/usr/bin/env bash
# Run from the project root in the environment described in README.md.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for seed in 71 83 97; do
    original="runs/replication/seed-$seed/full-8192"
    if [[ ! -f "$original/models.pt" || ! -f "$original/posteriors.npz" ]]; then
        python -m trace2spike.replication --seed "$seed"
    fi
    python -m trace2spike.extended_models --seed "$seed"
    python -m trace2spike.extended_evaluation --seed "$seed"
    python -m trace2spike.extended_evaluation --consistency --seed "$seed"
    python -m trace2spike.analytic_benchmark --seed "$seed"
    python -m trace2spike.analytic_benchmark --consistency --seed "$seed"
    python -m trace2spike.stimulus_transfer --seed "$seed"
done
python -m trace2spike.allen_cohort
for seed in 71 83 97; do
    python -m trace2spike.allen_student --seed "$seed"
done
for seed in 71 83 97; do
    python -m trace2spike.extended_evaluation --timing --seed "$seed"
done
python -m trace2spike.extended_report
