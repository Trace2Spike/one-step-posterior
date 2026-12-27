# Matching expected accuracy at 90%

The main study requires a common lower bound. To compare equal expected accuracy, take the two adjacent confidence cutoffs bracketing 90% calibration accuracy for each model and interpolate their mixing probability. Assign a cutoff randomly before each new cell. Use a five-pulse cap, fixed or adaptive selection and two fresh test cohorts. The [matched results](matched-90.json) give a separate estimate of measurement cost at this operating point. This rule targets the calibration mean rather than the lower confidence bound in Table E1.
