# Teacher initialization and transfer to recorded neurons

The [paired runs](teacher.json) compare five initializations in two simulated cohorts. See [cohort 1](teacher-test.npz) and [cohort 2](teacher-repeat.npz) for cell-level quantities. The three training schedules give similar prediction errors.

For the recorded-current comparison, [recording identities](recordings.json) and [the input archive](three-observations.npz) specify exactly what the encoder sees. Read the [predictions](real-predictions.json), [spike scores](real-scores.json) and [voltage scores](voltage-scores.json) alongside the [matched simulation](matched.json). In iSteps, interpolation gives smaller mean spike count and voltage errors.

The scripts below include the optional blend diagnostic. The recording loaders use external data. Run them in order so that outcomes are read after the forecasts have been saved.

## Run from the repository root

```bash
python -m trace2spike.spectral_data spectral-test spectral-repeat
python -m trace2spike.claim_teacher score
python -m trace2spike.claim_recordings
python -m trace2spike.claim_replay
python -m trace2spike.claim_real_score
python -m trace2spike.claim_voltage predict
python -m trace2spike.claim_voltage score
python -m trace2spike.claim_blend
python -m trace2spike.claim_matched
python -m trace2spike.claim_figures
```

[Experiment index](../README.md) · [Protocol](protocol.md)
