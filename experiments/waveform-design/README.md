# Choosing a second waveform

The first voltage trace informs a choice among eight second waveforms. Compare [test](test.json) and [repeat](repeat.json) with the same frozen policy. The [joint objective](joint-objective.md) uses separate cohorts. The [repeat-trial analysis](repeat-trials.md) checks how stable a cell's preferred waveform is across independent background draws.

## Run from the repository root

```bash
python -m trace2spike.waveform_policy choose experiments/waveform-design/first-voltage.npy --objective joint
bash scripts/reproduce_waveform_design.sh replay
```

[Experiment index](../README.md) · [Protocol](protocol.md)
