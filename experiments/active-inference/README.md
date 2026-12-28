# How many pulses are needed to classify input synchrony?

With a fixed current order, the student used 2.344 pulses per cell and classified 91.9% of 4,096 test cells correctly. Three pulses gave 91.6%. The direct classifier reached 91.2% using 2.251 pulses. [Operating points](operating-points.csv) give the cohort results. The [summary](summary.json) includes paired differences.

- [Voltage features and calibration](spectral-protocol.md) describe the primary comparison in Appendix E.2.
- [Accuracy at fixed deadlines](summary.json) supplies Figure E2 in Appendix E.3. Each point pools two cohorts of 2,048 cells. For each of nine deadlines we scored the latest available prediction without applying the stopping rule. Each pulse adds 530 ms of simulated recording time plus measured software time.
- [Stopping criteria](stopping-protocol.md) separate confidence sets from forced decisions.
- [Matched accuracy](matched-accuracy.md) describes the additional threshold comparison.
- [Local command replay](protocol.md) gives the clock used in Appendix E.1 and the two [timing](latency.json) [runs](latency-repeat.json).

Audit mode checks the supplied weights and results and runs the focused tests. Replay mode uses the fitted models and saved timing observations. The train option also fits the earlier control models.

## Run from the repository root

```bash
bash scripts/reproduce_active_inference.sh audit
bash scripts/reproduce_active_inference.sh replay
```

[Experiment index](../README.md)
