# Fixed-size independent precision study

In the three-seed replication with 512 new observations per stimulus population, the mixture had lower mean energy than each non-diffusion method and the ConDiSim adaptation. The paired two-sided intervals against ConDiSim included zero. We increase the number of independent observations per population to 4,096 while keeping the three fitted models, mixture weights (937ea0c), calibration, stimulus populations and sampling budget fixed.

## Sample size and generation

The sample size follows from the uncertainty in the preceding study. A paired per-observation standard deviation near 0.032 and a one-sided threshold near 2.7 give a margin of about 0.00135 at 4,096 cases per population.

After committing this protocol, use seed 187413 to generate 4,096 independent nine-parameter vectors per family with independent simulator noise. Give each method the original inputs and training budget and use 128 draws per inference. Evaluate eight blocks of 512 observations per family with independent posterior draws by block and family. Stop at the fixed sample size and include every block, all training seeds and both populations.

## Paired comparisons

For each observation, average each method's energy score over the three training seeds and subtract the comparator score from the mixture score. Use 20,000 paired observation bootstrap draws per family. Compare the mixture with the matched non-diffusion mixture, adjusted ABC, unadjusted ABC, MAF, the generator trained from scratch, the prior and adapted ConDiSim.

Across the seven comparisons in each of two families, report individual two-sided 95% intervals and one-sided 1 − 0.05/14 bootstrap upper bounds with a Bonferroni adjustment. To rank first on this nine-parameter simulation benchmark, the mixture must have all 14 adjusted upper bounds below zero and a lower mean energy score for each of the three training seeds in every comparison. Report effect sizes and coverage, and repeat the ConDiSim comparison on raw unbounded draws as a robustness check. The recorded-cell analysis evaluates response prediction separately.
