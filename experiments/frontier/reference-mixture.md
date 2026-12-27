# Matching the calibration budget for ConDiSim

The original diffusion and non-diffusion mixtures each use 512 calibration simulations to fit their weights. The stand-alone ConDiSim model uses none. This follow-up gives ConDiSim the same four mixture slots, calibration data, scoring objective and 128 final draws.

## Additional control

We specified this control after generating the 8,192 precision observations, while individual blocks were running and before computing or inspecting precision scores for any method. Use all 8,192 observations from the original study. Freeze the reference mixture weights before accessing aggregate scores.

Replace the one-step network with bounded ConDiSim alongside unadjusted ABC, locally adjusted ABC and MAF. Fit weights independently for seeds 71, 83 and 97. Pair the results with the original frozen mixture forecasts. Share ABC and MAF draws and the uniform draws for mixture membership. Draw DDPM samples for the slots assigned to that model and verify that each observation has 128 vectors.

Report all three seed differences, the paired two-sided 95% interval and a one-sided bound at 1 − 0.05/16 for the new comparison and the original seven in each family. Report all 16 comparisons alongside the original 14 prespecified comparisons.

## Exploratory ranking

We specified this ranking after seeing the original 14 contrasts and before computing the reference-mixture results. To account for choosing the better of the two mixtures, compare each candidate with all 11 other configurations, including the raw published DDPM and the one-step component. Report bounds in both directions for the two candidates. With 2 candidates × 11 comparisons × 2 populations, the adjustment covers 44 one-sided bounds at 1 − 0.05/44.
