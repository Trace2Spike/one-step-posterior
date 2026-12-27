# Replication across training seeds and comparison with ConDiSim

The balanced mixture trained with seed 71 had the lowest energy score in both design-shift tests. Repeat the comparison with seeds 71, 83 and 97. Keep the bank of 6,144 curves, parameter-group split, design views and architectures fixed. Fit each seed's mixture coefficients by the original rule on the same 512 calibration observations. Include the four-component non-diffusion mixture, its constituents and the published ConDiSim HH architecture as a stand-alone comparator.

## ConDiSim adaptation

The original seven-parameter, eight-feature experiment used a different simulator. We evaluate ConDiSim on the same nine-parameter problem and energy score as the other methods. Use the model, quadratic beta schedule, sampling rule, widths, optimizer and early stopping from the authors' HH implementation at 965a8f538eecb72192c008fefffdb2962639f97e.

Adapt the input and output dimensions, standardize the physical parameters using the training group and standardize the six conditioning values. Use the same four design views and grouped data split. Train on CPU with batch size 128 and a fixed validation noise draw to reduce variation in model selection.

Run the full 300-step sampler and record how often it draws parameters outside the physical prior. For the primary score, clip these coordinates to the prior bounds. Clipping can reduce the distance to the true parameter, so report the raw score as well.

## Evaluation

Commit the fitted weight hashes before simulating 512 new cases per family (seed 912027). For each of the three seeds, use 128 nine-dimensional draws and the full-pair energy score. Report per-seed means and marginal 90% coverage.

Average the three seed scores within each observation, then bootstrap paired observations 10,000 times. For each non-diffusion method and ConDiSim, compute the difference in energy score between the balanced mixture and that comparator. For each comparator in both families, the upper bound on the seed-averaged difference must fall below zero. The mean difference must also be negative for each training seed. The marginal intervals condition on the three training runs.

## Retrospective prediction on recorded cells

Replay the frozen seed-71 parameter samplers and mixture weights on 24 complete Allen cells and ten independent iSteps recordings. Earlier studies reported predictions from other models on both cohorts. This exploratory replay evaluates responses at withheld currents. The true biophysical parameters of these cells are unknown.

Use the same three counts to generate 32 parameter samples per method and cell, without fitting weights or discrepancy terms to these recordings. Simulate responses at the exact withheld currents with common noise by draw number. Report the median response and marginal 90% posterior predictive coverage.
