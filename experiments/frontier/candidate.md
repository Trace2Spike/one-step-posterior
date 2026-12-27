# Selected ensemble and comparison models

## Development results

Across 151 recordings from 79 development donors (821 held current levels), the selected ensemble had a mean absolute error of 4.8967 spikes. The strongest non-diffusion control scored 4.9189. The difference of −0.0222 spikes met the [development criterion](protocol.md) for blind evaluation. The 95% donor bootstrap interval was [−0.0795, 0.0343].

## Ensemble comparison

Both ensembles average four predictors. They share three members.

1. A median network trained on the original three-anchor design.
2. A median network trained on that design and two alternative three-anchor designs for the training cells.
3. A boosted tree trained on the same three designs.

The fourth member in each ensemble uses the same ABC-derived HH curve features and set architecture. The candidate learns a joint residual distribution by diffusion and takes the median of its samples. The control fits the median directly. For each neural predictor, take the median over three training seeds before averaging the four members. The ensemble predicts the count at each current without constraining the curve to a single HH parameter vector.

Report the individual predictors, a matched CatBoost model and region-wise convex combinations fitted with out-of-fold predictions from held-out development donors.

## Mechanistic comparison

All guides use the same bank of 6,144 HH parameter vectors. Select four vectors per seed using the anchor counts together with a deterministic guide, empirical response draws or diffusion response draws. Simulate each selected vector at the exact held-out amplitudes with fresh matched noise. On development data, the diffusion guide scored 5.54 spikes MAE and the deterministic guide scored 5.65. The selected vectors support simulation replay. The selection rule ranks candidates without assigning Bayesian posterior probabilities.

## Prediction and scoring

This revision fixes the model states, training seeds, selection rule, stacking weights and development errors. Blind forecasting uses the three anchor counts and the planned grid. Publish the immutable prediction receipt before the scoring command reads the hidden counts. The repository includes the frozen files and code.
