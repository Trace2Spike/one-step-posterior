# External evaluation on human cortical recordings

We fixed the protocol after inspecting the archive schema, stimulus designs, extraction code and recording identifiers, before reading held-out counts or running predictions. Project revision 3c7a752 fixes the fitted weights, candidate filter and 27 Allen development curves. We reserved the human data for external evaluation, keeping them separate from training, donor selection, tuning and seed selection.

## Recordings

Use all human records in the published feature file for DANDI 000293, version 0.220708.1652, at Neurosift analysis revision 3f9f262319ddfcd8d52e242f5351b95ce89278c9. The SHA-256 digest of cell_features.json is 3caec7707879c323974d9a64b4506164f18be955cd45bda22b0063677be52c2d. This independently collected convenience sample supplies spike counts extracted from voltage recordings.

## Held-out currents

For the primary test, select recordings with step duration within 0.01 s of one second and at least six distinct positive commands. Round measured commands to the nearest 5 pA to allow for digitization drift, discard nonpositive levels and take the median whole-step count across repeat sweeps. Include silent and atypical recordings regardless of firing threshold or model performance.

Use the same three rank-based anchor currents as in the Allen study. Give all models the planned current grid and predict counts at the held-out positive amplitudes. The human counts cover the stimulus window. The simulator retains its longer counting window.

For the duration sensitivity analysis, include all otherwise eligible recordings with steps of 0.5–1.5 s, including the primary records. Divide whole-step counts by duration in seconds for both the anchors and the outcome. Interpret the frozen model output as a one-second-equivalent rate. This conversion averages firing over the step without correcting for adaptation.

## Models and scoring

The primary contrast is donor-guided diffusion MAE minus anchor-only diffusion MAE. Negative differences favor guidance. Use 48 diffusion proposals, retain four and set the guidance weight to one. Use training seeds 71, 83 and 97. Compare the frozen methods with the 27-cell empirical donor curve, linear extrapolation and the threshold-power fit.

For the mechanistic control, draw 48 ABC proposals without replacement from the 64 best bank matches. Apply the same guidance loss and replay procedure and score the unguided ABC proposals as well.

Average absolute error over held currents and seeds within a recording, then weight recordings equally. Report paired differences, counts of wins, ties and losses, and a 95% percentile interval from 10,000 cluster bootstrap replicates. Resample subject-ID prefixes following the archive convention and preserve recording weights. Prefixes approximate donor groups because the file lacks verified patient identifiers. Also report equal-prefix means, per-seed errors and separate errors for interpolation and the upper current range.

## First-spike timing

After freezing predictions, identify the lowest positive amplitude with a recorded spike within 500 ms. The observed response determines this amplitude, so the analysis measures timing conditional on firing at that current. Use the upstream absolute first-peak index and sampling rate to locate the first peak relative to stimulus onset.

Replay the previously selected HH candidates at that amplitude. Report the response fraction and the paired peak-latency error for simulated responses within the same 500 ms window. Flag whether the amplitude was an anchor or a held-out current and summarize nonresponses separately. Timing data enter this diagnostic after fitting. Select one illustrative trace and curve by lexical source asset ID.
