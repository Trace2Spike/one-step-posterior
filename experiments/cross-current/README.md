# Predicting a response curve from three counts

The observations here are measured spike counts at three currents. [Held-out predictions](held-predictions.csv) and [cell-level errors](per-cell.json) allow comparisons across currents. The [main results](results.json) and [independent cohort](external/results.json) use held-out cells. See also the [human transfer study](human/README.md) and [nine-parameter benchmark](../frontier/README.md).

Training and recording acquisition may take considerable time. Run the script from a fresh checkout to keep the archived tables unchanged.

## Run from the repository root

```bash
bash scripts/reproduce_cross_current.sh
```

[Experiment index](../README.md) · [Protocol](protocol.md)
