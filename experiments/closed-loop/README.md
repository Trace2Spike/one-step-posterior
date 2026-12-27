# Selecting the next current

A count-conditioned model selects the next current using a shared forward network. Given a cached voltage trace, the student takes 0.783 ms at the median and the flow takes 8.096 ms. The [timing archive](latency.json) distinguishes the decision rules. The [individual observations](latency-samples.npz) supply Figure E1a.

[Three-pulse replanning](horizon.md) asks a separate question. On 1,024 simulated cells, mean absolute count error was 3.13 spikes for an optimized fixed schedule and 3.16 after replanning. See the [initial comparison](results.json), [fixed-plan check](static-check.json) and [matched-horizon comparison](horizon.json).

The first command makes one decision from the observed count at 60 pA. The second runs the simulation and recording comparisons with the released models.

## Run from the repository root

```bash
python -m trace2spike.closed_loop --amps '[20,60,100,140,180,220]' --history '{"60":0}' --policy horizon
bash scripts/reproduce_closed_loop.sh replay
```

[Experiment index](../README.md) · [Protocol](protocol.md)
