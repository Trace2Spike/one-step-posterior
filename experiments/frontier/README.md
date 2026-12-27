# Nine-parameter inference and prediction across currents

A three-count observation can constrain the response curve while leaving several conductances uncertain. We examine these questions separately using simulated parameters and held-out recorded responses.

1. [Forecasting protocol](protocol.md) and [locked candidate](candidate.md) specify the recorded comparison. The [prediction receipt](prediction-receipt.json) ties the forecasts to the [locked configuration](lock.json). Compare [predictions](blind-forecasts.json.gz) with [outcomes](blind-outcomes.json.gz) and [scores](blind-results.json).
2. [Parameter recovery](parameter-protocol.md) and the [design shift](design-shift-protocol.md) use simulated truths. See the [parameter results](parameter-results.json) and [shift results](design-shift-results.json).
3. [Training-seed replication](replication-protocol.md), [independent precision study](precision-protocol.md) and [reference mixture](reference-mixture.md) record additional controls. Read the [replication](replication-results.json), [precision](precision-results.json) and [mixture](reference-mixture-results.json) results together.

Both scripts use frozen models in replay mode. They write new results under `runs/`.

## Run from the repository root

```bash
bash scripts/reproduce_frontier.sh replay
bash scripts/reproduce_frontier_posterior.sh replay
```

[Experiment index](../README.md)
