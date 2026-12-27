# Matching expected accuracy at 90%

Table E1 sets a common lower confidence bound on accuracy. Here we match mean calibration accuracy at 90%. For each model, find the two adjacent confidence cutoffs that bracket 90% and interpolate to obtain the mixing probability. Assign a cutoff randomly before each new cell. Use a five-pulse cap, fixed or adaptive selection and two fresh test cohorts. The [matched results](matched-90.json) give a separate estimate of measurement cost at this operating point.
