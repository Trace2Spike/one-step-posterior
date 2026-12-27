# Training and recording controls

## Student initialization

Use the two existing 2,048-cell cohorts and 5 ms Brier score. Also evaluate the 2 and 10 ms pulses, synchrony classification and the energy score on the five prior quantiles. Hold the waveform encoder and training cells fixed. Pair seeds 71, 83, 97, 107 and 127 across the distilled and randomly initialized generators. Seed 71 reuses the original fitted model.

Share the initial generator state, normalization, minibatches, refinement noise, stopping rule and evaluation noise within each pair. Give the longer scratch run 32 additional epochs and increase patience from 15 to 47. The prespecified criterion for a consistent benefit requires both the paired 95% interval for the mean difference and at least four of five seeds to favor distillation in each cohort.

In the [paired runs](teacher.json), distillation lowered the 5 ms Brier score relative to standard training from scratch for two of five seeds in each cohort. Those seeds were 71 and 97 in the first cohort and 107 and 127 in the second.

## Recorded responses and matched simulations

Use +100, −100 and +300 pA to predict held-out iSteps sweeps. Compare event probabilities and spike counts over 480 ms with linear interpolation between observed currents, holding the nearest endpoint outside their range. Score each cell equally. Keep the eFEL example separate. The manifest in [recordings.json](recordings.json) records the sources.

For a matching simulation use +360, −360 and +1,080 pA as observations and +720 pA as the query. Take the first 256 cells from each cohort. Retain background activity during observation, then start the query at rest with no background input. Use 64 draws per distributional method.

Two follow-up checks examine interpolation blends and voltage errors. Compare equal weights and weights fitted on other recording dates. For voltage, divide 480 ms into 24 windows and compare the median simulated window mean against the observed value. Save voltage predictions before computing the errors.
