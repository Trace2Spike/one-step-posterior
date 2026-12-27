# Reports and figures

The [eight-page report](report.pdf) and [extended report](extended-report.pdf) share the main findings. The extended version adds the simulator and training settings, posterior checks, simulation controls, recording protocols and sequential measurements. Both [short](report.tex) and [extended](extended-report.tex) sources compile offline with XeLaTeX and Latin Modern fonts.

| Figure | Input |
| --- | --- |
| 1 · One simulated neuron | [Predictions](../experiments/response-transfer/test.npz), row 9. The archived [figure](figures/cell.pdf) also includes the voltage traces and conductance samples from the presentation. |
| 2 · Stimulus grid | [Firing rates and paired differences](../experiments/sampling-supplement/grid.csv) |
| 3 · Teacher ablation | [Seed-specific errors](../experiments/claim-check/teacher.json) |
| 4 · Sample budget | [Budget and timing results](../experiments/sampling-supplement/budgets.csv) |
| 5 · First-spike timing | [Outcomes](../experiments/cross-waveform/time-outcomes.npz), [predictions](../experiments/cross-waveform/time-forecasts.npz) and [gain-adjusted predictions](../experiments/cross-waveform/gain-forecasts.npz) |
| C1 · Six methods | [Full stimulus grid](../experiments/sampling-supplement/grid.csv) |
| E1 · Two timing protocols | [Cached voltage](../experiments/closed-loop/latency-samples.npz), [run 1](../experiments/active-inference/latency.npz) and [run 2](../experiments/active-inference/latency-repeat.npz) |

Run these from the repository root. The first script regenerates Figures C1 and E1 in this directory. The second creates standalone versions of the comparison plots under `experiments/report-figures/` with the source values and aggregation rules.

```bash
python scripts/plot_report_appendix.py
python scripts/plot_project_results.py --figures sampling-budget stimulus-grid stimulus-grid-methods
```
