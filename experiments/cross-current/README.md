# Predicting a response curve from three counts

The observations here are measured spike counts at three currents. [Held-out predictions](held-predictions.csv) and [cell-level errors](per-cell.json) allow comparisons across currents. The [main results](results.json) and [independent cohort](external/results.json) use held-out cells. See also the [human transfer study](human/README.md) and [nine-parameter benchmark](../frontier/README.md).

The script downloads recordings, trains the models and regenerates the tables. Run it in a fresh checkout to preserve the archived results.

## Run from the repository root

```bash
bash scripts/reproduce_cross_current.sh
```

[Experiment index](../README.md) · [Protocol](protocol.md)
