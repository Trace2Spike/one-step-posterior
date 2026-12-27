# Decision protocol

Fit the count encoder, diffusion teacher, one-step student, spline flow and a shared forward network on a bank of 6,144 simulated nine-parameter response curves. Split by cell. The posterior accepts histories of one to three current and count pairs.

For the initial comparison draw 512 new cells with seed 2480321 at 12 positive currents. Also reveal previously recorded counts in the order chosen by the policy. For each cell, sort the positive currents. Reserve even indices (starting at zero) and the highest current for selection. Use the other levels as common evaluation points. Require six currents and at least four selectable levels. Begin near the first quarter of the available range.

For each decision draw 128 parameter vectors. Compare expected information gain, expected prediction error, fixed schedules and a threshold policy. For information gain use binned counts with noise of standard deviation 0.25 in log(1 + count) space. Evaluate held-out counts by piecewise linear interpolation with constant endpoints. Average absolute error within each cell first. A follow-up optimized the static schedule on training curves and a [second comparison](horizon.md) matched the planning horizon.

Time the methods in interleaved order on one CPU thread, from a cached trace to the chosen current. Acquisition, physical delivery and inter-pulse intervals are outside this clock. The [local socket experiment](../active-inference/protocol.md) uses a different starting point.
