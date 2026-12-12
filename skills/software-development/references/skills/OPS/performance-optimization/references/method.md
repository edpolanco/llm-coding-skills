# Performance Optimization: method notes

Inputs: performance evidence, workload, resource constraints, code baseline.

## Decision and evidence rules
- Establish representative repeatable baseline and target metric. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Profile or inspect to identify measured bottleneck. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Compare optimization options and correctness risks. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Make smallest authorized change and repeat equivalent workload. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.
- Check correctness, resource trade-offs and variability before claiming improvement. Record the applicable observation or decision and its source; distinguish planned actions from executed outcomes.

## Boundary case
Benchmark workload changed between trials; comparison invalid. Do not reinterpret missing evidence as success.

## Record guidance
Populate these domain fields as applicable: bottleneck, baseline, change, workload, after_metric, correctness, tradeoff. Use separate entries for separate decisions or observations; reference exact versions and actual results. Unknown material values are blockers when required for the requested outcome.
