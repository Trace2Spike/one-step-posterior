#!/usr/bin/env bash
# Activate the project's virtual environment and run from its root.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -m trace2spike.cross_current_sim
for seed in 71 83 97; do python -m trace2spike.cross_current_fit --seed "$seed"; done
python -m trace2spike.cross_current_predict --split dev
python -m trace2spike.cross_current_score lock
python -m trace2spike.cross_current_predict --split test
python -m trace2spike.cross_current_score score
python -m trace2spike.cross_current_external
python -m trace2spike.cross_current_audit
python -m trace2spike.cross_current_figures
python -m trace2spike.cross_current_guidance
bash scripts/reproduce_human_transfer.sh
