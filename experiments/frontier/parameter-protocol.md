# Recovering known parameters in simulation

The recorded-data study evaluates response prediction. Here we use simulated cells with known parameters to measure parameter recovery. Fix the protocol before generating observations and keep the biological test outcomes separate.

Use seed 116023 to draw 384 independent nine-dimensional parameter vectors from the uniform prior for each of two stimulus populations. The first uses the original Allen development designs seen by the frozen sampler. The second uses the 900 training designs in the new inventory. Simulate one-second spike counts at the same three known currents.

Give each method 128 parameter draws per observation. Compare the frozen seed-71 diffusion teacher, its refined one-step student, a matched four-transform MAF trained on the same simulated pairs, a nearest-64 ABC posterior sampled with replacement and the uniform prior.

The primary outcome is the expected multivariate energy score in unit parameter coordinates. Lower values indicate better recovery. Report marginal 90% coverage and width, errors in the median sodium and potassium estimates, and paired differences with bootstrap intervals over independent simulated observations.
