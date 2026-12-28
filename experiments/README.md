# Experiment index

The [report](../paper/report.pdf) follows one prediction problem from simulated cells to recordings. The [appendix](../paper/extended-report.pdf) covers protocols, controls and reproduction commands. Letters A–E in the table refer to its sections. Each directory below pairs a short guide with the data behind its results.

## Results in the report and appendix

| Question | Report and appendix | Evidence |
| --- | --- | --- |
| Can one sample bank predict three different pulses? | Fig. 1, Table 2, C.1 | [Predictions and calibration](response-transfer/README.md) |
| When do ensemble predictions help? | Fig. 2, C.4 | [40 stimuli](sampling-supplement/grid.csv) and [regional scores](sampling-supplement/regions.csv) |
| How well does the student approximate the posterior? | Table 3, B | [Two conductances and an analytic posterior](extended/README.md) |
| Does teacher initialization improve predictions? | Fig. 3, C.2 | [Five paired seeds](claim-check/README.md) |
| How many samples justify their cost? | Fig. 4, C.3 | [Budget scan](sampling-supplement/README.md) |
| How quickly can we select a current? | Table 4, E.1 | [Current selection](closed-loop/README.md) and [command replay](active-inference/protocol.md) |
| How does synchrony accuracy vary with the measurement budget? | Table 4, E.2–E.3 | [Stopping rules and fixed deadlines](active-inference/README.md) |
| Can we predict an unseen current in a recorded neuron? | §4.5, D.1 | [iSteps and matched simulations](claim-check/README.md) |
| Do the simulated cells fire at the right time? | Table 5, Fig. 5, D.2–D.3 | [Held-out pulse durations](cross-waveform/README.md) |

## Related studies

These studies use different observations or parameter spaces. Each has its own evaluation split and reference methods.

- [Seven parameters from one voltage trace](joint-input/README.md) separates conductance estimation from input-rate recovery.
- [Two-pulse waveform design](waveform-design/README.md) compares a fixed second waveform with a choice based on the first response.
- [Spike count curves](cross-current/README.md) and [human cortical recordings](cross-current/human/README.md) test interpolation and extrapolation from three measured counts.
- [Nine-parameter benchmark](frontier/README.md) records independent parameter checks, held-out count predictions and comparisons across stimulus designs.

## Reproduction

Run `python scripts/verify_results.py` from the repository root to check the recorded summaries and file hashes. The [project guide](../README.md) lists dependencies for the test suite and model runs. Several scripts overwrite timing files and result tables. Use a separate checkout to preserve the archived measurements. The recording studies download data from the cited archives.
