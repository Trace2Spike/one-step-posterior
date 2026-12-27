# Reusing one posterior across three pulses

We use the same three long recordings to predict firing on three shorter pulses. In [cohort 1](test.json) and [cohort 2](repeat.json), the one-step student improves the 5 ms Brier score over replaying a single parameter estimate. A classifier trained on the three new outcomes scores best on those specific pulses.

The [first](test.npz) and [second](repeat.npz) arrays contain per-cell outcomes and predictions. Row 9 of the first array (Python index 8) supplies the example in Figure 1. It has observed outcomes 0, 0 and 1. The student produces 20, 40 and 53 spikes in 64 replays per pulse.

The [original timing run](timing.json) generates 128 joint draws for several samplers and replays 64. For equal numbers of generated and replayed samples use the [budget scan](../sampling-supplement/README.md).

## Run from the repository root

```bash
python -m trace2spike.spectral_data valid spectral-test spectral-repeat
python -m trace2spike.response_transfer test
python -m trace2spike.response_transfer repeat
python -m trace2spike.response_transfer_timing
```

[Experiment index](../README.md) · [Protocol](protocol.md)
