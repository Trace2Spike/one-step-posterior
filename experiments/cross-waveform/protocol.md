# Transfer across pulse durations

Use all 44 candidate cells in the [recording archive](https://github.com/BlueBrain/SSCxEModelExamples/tree/f19bf232a4ae6bd1c7499b2d60cfea932cf8c5c5/feature_extraction/input-traces). Select three distinct IV or IDrest sweeps close to +b, −b and +3b from the current channel, breaking ties by sweep number. Require magnitudes of at least 10 pA and relative discrepancies at most 15%. Apply the source's 14 mV junction correction. Repeat each available baseline to fill 50 ms where necessary and use the next 480 ms as input.

## Event score

Retain all positive APWaveform steps of at least 10 pA (50 ms) and evaluate positive SpikeRec pulses (3.5 ms) separately. Estimate amplitude from the current channel. Save forecasts before extracting held-out voltage outcomes. Replay each ideal step with 64 draws from a common resting state without background input. Include a point estimate, residual ensemble, MDN, flow, prior, cyclically swapped cell samples and interpolated event indicators.

Count an upward crossing of −10 mV from onset through 4 ms after offset. Report cell-weighted Brier score, accuracy, frequency, calibration and within-cell ranking. Bootstrap paired differences by cell and by recording date separately. Repeated sweeps share the same cell.

## Follow-up timing and gain analyses

After examining the endpoint rates, evaluate the probability of a first spike by each time on a 0.25 ms grid. Cap silent trials at the end of the window. Average Brier scores across time, sweeps and cells, in that order. Also report median first-spike absolute error and recount events at −20, −10 and 0 mV.

After seeing the timing error, fit one current multiplier per cell and model from the first 54 ms of the three long recordings. Minimize integrated Brier score over 0.25, 0.35, 0.5, 0.7, 1, 1.4, 2, 2.8 and 4. Break ties in favor of the value nearest one. Apply the same procedure to the prior and residual controls and score both short durations.
