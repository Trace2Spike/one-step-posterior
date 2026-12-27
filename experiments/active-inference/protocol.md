# Predicting the next waveform from a partial trace

The model uses an initial +360 pA step and a menu of eight two-window waveforms at ±360 or ±1,080 pA. Training, validation, policy fitting and selection use 4,096, 768, 2,048 and 768 cells. Compare policies within each of two 2,048-cell test cohorts using 10,000 paired cell resamples. Compare spike timing features, voltage features, phase-plane slopes and onset transients under matched training conditions.

For the timing study reveal the 50 ms baseline and exactly 0.5, 1, 10, 100 or 480 ms after onset. The primary deadline analysis uses 0.5 ms, leaving half a millisecond for processing. Draw 128 five-parameter vectors and send the next waveform's two currents to a local receiver. Repeat over four recorded traces. Add the observed duration to the software time to measure arrival from onset.

The [first](latency.npz) and [second](latency-repeat.npz) timing archives store software time in milliseconds. Figure E1b adds 0.5 ms to the corresponding arrays. The timer stops at the receiving socket. Electrode hardware and pulse delivery fall outside this measurement.
