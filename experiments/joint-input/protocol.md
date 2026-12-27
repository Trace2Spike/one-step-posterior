# Joint conductance and input-rate recovery

Draw sodium, potassium and leak conductances independently over 10–80, 2–15 and 0.05–0.30 mS/cm². After 50 ms at rest, use two 240 ms windows at a bias of 3 µA/cm². Draw independent excitatory and inhibitory rates from 200–1,000 events per second in each window. Opposite exponential current jumps have magnitude 1.5 µA/cm² and decay over 5 ms. Integrate every 0.05 ms and sample voltage every 0.25 ms with independent 0.25 mV noise.

Use 8,192 training vectors, 1,024 validation vectors and 1,024 held-out vectors from seed 621483. Fit seeds 71, 83 and 97 share the same training and validation sets. The model sees voltage summaries and the known window boundaries. Evaluate net and total input separately, then replay simulated conductances under a new stimulus. The [freeze record](freeze.json) identifies fitted models and the [score archive](scores.npz) contains individual losses.
