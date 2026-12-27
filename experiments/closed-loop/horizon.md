# Three-pulse planning

The fixed plan optimizes expected final error on the training curves. To give the online policy the same horizon, evaluate every pair of remaining levels after the common initial pulse. Find the pair minimizing expected final interpolation error on posterior response curves. Deliver the member giving lower expected two-pulse error first. Update the posterior on the second count and reselect the final level.

Use training seed 71 and 1,024 newly drawn cells with seed 5119378. Compare rolling selection minus the optimized static plan on the same cells. The paired difference in mean absolute error is +0.03 spikes with a 95% interval of [−0.25, +0.31]. The [complete results](horizon.json) also include a frozen plan after the first response, a fixed second pulse followed by replanning, a simulation-bank policy and retrospective recorded cohorts.
