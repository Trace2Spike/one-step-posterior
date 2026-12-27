# Prediction under new pulses

Freeze the encoder, classification head and generator before computing test outcomes. Use the fixed order +360, −1,080 and −360 pA. Score two cohorts of 2,048 cells independently. For each query initialize the simulator at rest, omit background events and measurement noise, and check for a spike through 15 ms after offset.

The primary duration is 5 ms. For each of 2, 5 and 10 ms select the amplitude giving a firing rate closest to 50% among the first 512 training cells. The candidate amplitudes are 90, 135, 180, 270, 405, 540, 810, 1,080, 1,620 and 2,430 pA. The selected amplitudes are 1,620, 810 and 540 pA, respectively. The training rate gives a constant forecast.

Replay 64 draws per cell per distributional method. Compare a single point estimate, complete validation residual vectors added to that estimate, a full-covariance mixture density network, a conditional spline flow and the student. Independently shuffling each parameter within a cell preserves its empirical marginal. A separate classifier receives the three additional training labels.

Report mean squared probability error (Brier score), accuracy at 0.5 and observed frequencies within probability bins. Use 10,000 paired cell bootstrap samples per cohort. Measure forward simulation separately from the original synchrony readout.
