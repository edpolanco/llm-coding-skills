# Performance Testing: method notes

Inputs: workload model, thresholds, test environment, resource limits.

## Decision and evidence rules
- Define dataset, concurrency, duration, warmup and latency/throughput targets. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Confirm isolated authorized load target and stop thresholds. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Establish baseline and run repeatable workload. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Capture percentiles, errors, saturation and resource metrics. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare against thresholds with variability and environmental limitations. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Load test targets shared production without approval; block. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: workload, environment, metric, threshold, observed, trial, stop_reason. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
