# Joint objective

Normalize the conductance energy score and synchrony log loss by their respective one-pulse means in the policy development cohort. Give both ratios equal weight. Refit the 200-tree selector and choose the best fixed waveform for this objective, keeping the posterior models fixed. Compare them on two new cohorts of 1,024 cells with seeds 3441167 and 3441191. See [first run](joint-test.json) and [repeat](joint-repeat.json).
