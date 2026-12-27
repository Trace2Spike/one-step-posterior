# Transfer to human cortical recordings

We applied the guidance rule selected on the Allen development cells to an independent set of human cortical recordings. The primary group contains 14 one-second recordings. Compare the [forecasts](forecasts.csv.gz), [parameter samples](parameters.csv.gz) and [latency observations](latencies.csv.gz) with the [reported errors](results.json). A straight line fitted to the three measured points gave the lowest count error for this group.

## Run from the repository root

```bash
bash scripts/reproduce_human_transfer.sh
```

[Experiment index](../../README.md) · [Protocol](protocol.md)
