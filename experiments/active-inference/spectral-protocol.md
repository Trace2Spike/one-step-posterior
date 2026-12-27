# Spectral representation and forced classification

An earlier five-pulse calibration missed the accuracy criterion. The follow-up adds spectral features, subthreshold voltage differences and variation across time scales. Train on the original training cells, choose the fixed order and adaptive policy on development cells, and calibrate anew on 1,536 cells with seed 9651721. Evaluate two independent cohorts of 2,048 cells with seeds 9651743 and 9651773.

Compare direct supervision, posterior samples and accumulated single-pulse classification evidence. For the posterior, count shared-input labels among 128 draws and use (count + 0.5) / 129. Check both class probabilities after each pulse. For each configuration minimize mean pulse count subject to an exact one-sided 95% lower accuracy bound of at least 90% on the calibration set. Calibrate the five- and nine-pulse caps separately.

The five-pulse fixed-order thresholds are 0.82 for the student and 0.89 for direct classification. Every cell receives a label by its last allowed pulse. [Frozen thresholds](../../artifacts/active-inference/spectral-workpoints.json) include the calibration accuracy and pulse count for each rule.
