# Report, appendix and figures

The [main report](report.pdf) presents the methods and findings in eight pages. The [standalone appendix](extended-report.pdf) opens with the simulation protocol. Its first page links to all five sections.

| Section | Topic | Appendix pages |
| --- | --- | --- |
| A | Simulation and training | 1 |
| B | Five-spike example and posterior benchmarks | 2 |
| C | Prediction controls, sample budgets and stimulus grid | 3–5 |
| D | Recorded neurons and first-spike timing | 6 |
| E | Sequential measurements and reproduction commands | 7–9 |

The [report source](report.tex) and [appendix source](extended-report.tex) compile independently with XeLaTeX and Latin Modern fonts. The appendix keeps its original filename so links in earlier copies of the report still work.

## Figure sources

| Figure | Input |
| --- | --- |
| 1 · One simulated neuron | [Predictions](../experiments/response-transfer/test.npz), row 9. The archived [figure](figures/cell.pdf) also includes the voltage traces and conductance samples from the presentation. |
| 2 · Stimulus grid | [Firing rates and paired differences](../experiments/sampling-supplement/grid.csv) |
| 3 · Teacher ablation | [Seed-specific errors](../experiments/claim-check/teacher.json) |
| 4 · Sample budget | [Budget and timing results](../experiments/sampling-supplement/budgets.csv) |
| 5 · First-spike timing | [Outcomes](../experiments/cross-waveform/time-outcomes.npz), [predictions](../experiments/cross-waveform/time-forecasts.npz) and [gain-adjusted predictions](../experiments/cross-waveform/gain-forecasts.npz) |
| B1 · Two traces with five spikes | [Voltage traces, conductance pairs and posterior draws](../experiments/extended/five-spikes.npz) and [sampling details](../experiments/extended/README.md#two-traces-with-five-spikes) |
| C1 · Six methods | [Full stimulus grid](../experiments/sampling-supplement/grid.csv) |
| E1 · Two timing protocols | [Cached voltage](../experiments/closed-loop/latency-samples.npz), [run 1](../experiments/active-inference/latency.npz) and [run 2](../experiments/active-inference/latency-repeat.npz) |
| E2 · Accuracy at fixed deadlines | [Pooled accuracy](../experiments/active-inference/summary.json) and [per-cohort results](../experiments/active-inference/operating-points.csv) for nine deadlines |

Run these from the repository root. The first script regenerates Figures B1, C1, E1 and E2 in this directory. The second creates standalone versions of the comparison plots under `experiments/report-figures/` with the source values and aggregation rules.

```bash
python scripts/plot_report_appendix.py
python scripts/plot_project_results.py --figures sampling-budget stimulus-grid stimulus-grid-methods
```
