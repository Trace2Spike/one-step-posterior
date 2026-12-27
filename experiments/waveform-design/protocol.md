# Second-waveform selection

Keep the cell parameters and hidden input class fixed across pulses. Draw independent synaptic events and noise and initialize at rest each time. Start at +3 µA/cm². Combine positive, negative, positive–negative and negative–positive steps with magnitudes of 3 or 9 µA/cm². Both windows last 240 ms.

Use 2,048 training cells, 384 validation cells and 1,024 policy development cells. Evaluate on two groups of 1,024 new cells. Fit 200 extremely randomized trees with at least 48 cells per leaf to centered action losses. At decision time the selector receives first-trace features alone.

Compare energy scores for the conductance posterior against the best fixed waveform, a step-only policy, uniform selection and shuffled recommendations. Compare synchrony log loss separately. The criterion for replication is a paired interval favoring feedback in each cohort. For an optimistic reference, select the best waveform for each cell using its true parameters.
