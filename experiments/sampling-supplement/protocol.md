# Sampling and timing protocol

Keep the five-parameter simulator, three observations and event window fixed. Use seed 71 for the distilled student and the same architecture trained from scratch. Compare both with point estimates plus validation residuals, the MDN and the spline flow. A single point estimate serves as a reference.

## Cost at a fixed budget

For each cell, split the 128 archived draws into disjoint blocks of 8, 16, 32, 64 or 128. Score each block separately and average losses within a cell. Bootstrap cells, retaining the blocks together. The main endpoint is the Brier score for the 5 ms pulse at 810 pA. Report the other durations and the mean across pulses as well.

On one CPU thread, warm up on 20 cells and interleave the method and budget pairs for each of 128 validation cells. Each call encodes cached features, generates exactly the requested draws and replays all three pulses. Record median and 95th percentile times for readout and for the full prediction. Model loading, acquisition and raw feature extraction precede the timer.

Choose the fastest budget with cohort 1 Brier score at most 0.070. Apply that choice unchanged to cohort 2. Both cohorts had already appeared in the original 64-draw study.

## Stimulus grid

Sample 512 cells without replacement from each cohort with seeds 15431 and 15432. Cross 135, 270, 405, 540, 810, 1,080, 1,620 and 2,430 pA with durations of 1, 2, 5, 10 and 20 ms. Reuse each cell's first 64 draws throughout. Check the three overlapping conditions against the original archive.

Group conditions by pooled firing rate below 20%, between 20% and 80% inclusive, or above 80%. Weight stimuli equally within a group. For 2,000 paired bootstrap replicates sample cells within cohort and keep all 40 responses together. The group assignment stays fixed. Individual stimulus intervals are pointwise.
