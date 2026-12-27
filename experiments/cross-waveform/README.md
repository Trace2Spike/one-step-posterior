# Predicting spikes after a change in pulse duration

The [sweep manifest](design.json) lists three long input steps and the held-out stimuli for each of 44 cells. The student predicts near-certain firing for many 50 ms pulses. It often puts that spike too early.

- [Event forecasts](forecasts.npz) and [event scores](scores.json) cover the two pulse durations.
- [First-spike forecasts](time-forecasts.npz) and [time scores](time-scores.json) evaluate the full onset curve.
- [Current gains](gains.json) and [adjusted scores](gain-scores.json) record the exploratory timing correction.

The calibration command regenerates a separate leave-date-out analysis. The timing correction uses the three long recordings of each cell.

## Run from the repository root

```bash
python -m trace2spike.cross_wave_data
python -m trace2spike.cross_wave_predict
python -m trace2spike.cross_wave_score
python -m trace2spike.cross_wave_time predict
python -m trace2spike.cross_wave_time score
python -m trace2spike.cross_wave_gain
python -m trace2spike.cross_wave_calibrate
python -m trace2spike.cross_wave_figure
```

[Experiment index](../README.md) · [Protocol](protocol.md)
