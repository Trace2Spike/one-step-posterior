# Two-conductance and analytic benchmarks

We compare posteriors at three training seeds (71, 83 and 97). For each seed, the two-conductance model uses 8,192 simulation pairs for training and validation. The student learns a 32-step teacher's endpoints and then minimizes the energy score against the simulator parameters.

[Conductance results](hh.csv) include 19 configurations, joint-pair classifier accuracy, interval coverage, energy scores and CPU time. Compare NPSE-32 with Energy-warm for the 256-draw timing in Table 3. The [analytic distribution](analytic.csv) has two Gaussian modes. We evaluate sliced Wasserstein distance and errors in the mass between the modes. The five-component mixture density network had the lowest sliced Wasserstein distance among the fitted models (0.0682).

[Seed-level results](results.json), [parameter widths](parameter-widths.csv) and [Allen comparisons](allen.csv) support the additional distribution and recording checks. The script below trains the benchmark models and evaluates them on the simulated data and Allen recordings.

## Two traces with five spikes

In Figure B1, both conductance pairs produce five spikes under the same current. Trace B reaches lower voltages between spikes. The [figure data](five-spikes.npz) include the voltage traces, current noise seeds, seven summaries, conductance pairs and 256 posterior draws for A. Panel c enlarges the box in panel b using the same points.

- **Trace A.** Use row 105 of the 192 test cases for the full 8,192-simulation model at seed 71. The 32-step teacher draws come from the same row of the NPSE-32 output in the [evaluation](../../trace2spike/evaluation.py).
- **Trace B.** Use row 6,802 of an independent reference bank generated with seed 1301 and 16,384 training rows by the [simulator](../../trace2spike/data.py). Of these rows, 12,940 had five spikes. The gray points show every eighth match in generation order, starting with the first.
- **Selection.** Rows are zero-indexed. After rescaling each conductance to its unit prior interval, we selected the five-spike pair nearest (0.25, 0.25) in the test set and nearest (0.75, 0.75) in the reference bank.

Run `python scripts/plot_report_appendix.py` to redraw the figure from the supplied arrays.

## Run from the repository root

```bash
bash scripts/reproduce_extension.sh
```

[Experiment index](../README.md)
