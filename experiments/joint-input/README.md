# Seven parameters from one simulated trace

The sampler infers three conductances and four input rates. Compare the [inference results](results.json) with [the held-out stimulus](probe-all.json) to see how parameter error translates into count error. The first command uses one supplied [voltage trace](example-voltage.npy). The second reproduces the comparison using frozen fits.

## Run from the repository root

```bash
python -m trace2spike.joint_input_eval sample --voltage experiments/joint-input/example-voltage.npy --out posterior.npz
bash scripts/reproduce_joint_input.sh replay
```

[Experiment index](../README.md) · [Protocol](protocol.md)
