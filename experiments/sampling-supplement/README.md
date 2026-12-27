# Sample budgets and the stimulus grid

[Budget scores](budgets.csv) give error, readout time and full prediction time for the same number of draws. The [selection table](target.csv) tests the budget chosen in cohort 1 on cohort 2. Every sampler selected 16 draws. All five exceeded the 0.070 target on the second cohort.

[Per-stimulus results](grid.csv) cover eight amplitudes and five durations. The [regional comparison](regions.csv) shows the largest absolute gain over point prediction for stimuli with 20–80% firing rates.

The first command below rebuilds the CSVs from the archived counts and timings. The remaining commands generate new measurements and repeat the summary.

## Run from the repository root

```bash
python -m trace2spike.sampling_summary
python -m trace2spike.spectral_data valid spectral-test spectral-repeat
python -m trace2spike.sampling_supplement timing
python -m trace2spike.sampling_supplement test
python -m trace2spike.sampling_supplement repeat
python -m trace2spike.sampling_summary
```

[Experiment index](../README.md) · [Protocol](protocol.md)
