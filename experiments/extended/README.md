# Two-conductance and analytic benchmarks

We compare posteriors at three training seeds (71, 83 and 97). For each seed, the two-conductance model uses 8,192 simulation pairs for training and validation. The student learns a 32-step teacher's endpoints and then minimizes the energy score against the simulator parameters.

[Conductance results](hh.csv) include 19 configurations, joint-pair classifier accuracy, interval coverage, energy scores and CPU time. Compare NPSE-32 with Energy-warm for the 256-draw timing in Table 3. The [analytic distribution](analytic.csv) has two Gaussian modes. We evaluate sliced Wasserstein distance and errors in the mass between the modes. The five-component mixture density network had the lowest sliced Wasserstein distance among the fitted models (0.0682).

[Seed-level results](results.json), [parameter widths](parameter-widths.csv) and [Allen comparisons](allen.csv) support the additional distribution and recording checks. The script below trains the benchmark models and evaluates them on the simulated data and Allen recordings.

## Run from the repository root

```bash
bash scripts/reproduce_extension.sh
```

[Experiment index](../README.md)
