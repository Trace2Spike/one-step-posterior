# Forecasting a spike count curve from three currents

Given three measured spike counts and the planned grid of positive one-second currents for a new recording, predict the counts at every other level. For a sorted grid of n levels, the observed indices are 0, floor((n−1)/2) and floor(3(n−1)/4). Each model receives the grid and those three counts. Additional sweeps, subject labels, cell type, rheobase and waveform features are excluded.

The primary outcome is mean absolute error (MAE) in spikes. Average errors across held currents within a cell, then weight cells equally. Report predictions from fitted HH parameters separately from forecasts that learn a correction to the simulated response.

## Cohorts fixed before inspecting held-out responses

### Allen recordings

Use the public Allen RMA inventory exported by Patel-Princy/INCM_project at e035f400a43729528293d37b557682b5aeb0dbc7. Select Long Square sweeps in pA of duration one second ±0.02 s. Round positive currents to 0.001 pA and take the median of explicit counts at each level. Treat absent counts as missing. Require at least six distinct labelled currents.

Exclude all previously accessed Allen specimen IDs from the primary and GLIF source manifests, the original ten cells and the waveform audit. Also exclude other cells from any of their known donors.

- **Primary blind test.** Use all 24 new cells from 24 donors with at least one explicit count at every distinct positive protocol amplitude. Reserve all other records from these donors outside the analysis.
- **Partially labelled recordings.** For each remaining eligible donor, take the first 8 hexadecimal digits of SHA256("frontier-v1/"+donor_id) modulo 10. Assign 0–6 to training, 7 to development and 8–9 to the secondary blind test. Use the labelled grid for each recording. Label availability can depend on the response, so report this test separately from the complete-grid test.

### Independent laboratory test

Use Garrett Scarpa's iSteps at revision 3bf3e38637dd38875b5c94b2b5526053b5cd6f17. The step-1 table includes silent and spiking sweeps. Combine repeated positive currents within each recording and verify duration and units against the supplied raw ABF files and protocol. Include both conditions. For sensitivity analysis, cluster by recording date. Animal identities remain unverified. Reserve these responses for evaluation, with methods and examples selected independently.

Report the earlier Allen and UHN results separately from the new blind cohorts. The frozen HH diffusion weights and simulation bank from revision 93be825 are available for reuse. List the inputs to each model.

## Model selection

Compare linear extrapolation, a threshold-power curve and empirical shape transfer with a saturating Hill-family fit, a population-covariance predictor for sparse curves and supervised non-diffusion regression. For each learned diffusion response model, fit a point predictor independently with the same inputs. For models that use HH diffusion proposals, include simulation-bank ABC or an ablation of the diffusion component.

Give every method the same three counts, current grid and access to training recordings. Use donor-split development data to choose hyperparameters, one diffusion candidate and the non-diffusion control with the lowest development MAE. Track MAE by source and region. Report the contribution of diffusion separately from the overall score.

## Blind evaluation

Proceed to blind evaluation if the diffusion candidate has lower development MAE than the selected control. Otherwise report the development scores and reserve all three blind sets for the next iteration. Before scoring any blind responses, commit the selected candidate, baselines, training artefact hashes, prediction procedure and development results.

On the primary test, the candidate must have lower MAE and a paired 95% donor bootstrap interval entirely below zero for candidate minus control. Report all named baselines on every blind cohort, including the direction and size of each difference. For comparisons with published methods, match the task, data and evaluation protocol.
