# Spikes: feedrank

## 1. Does co-watch beat popularity?
- Status: Blocked: MovieLens unreachable from the build machine
- Method: python evaluate.py
- Result: none
- Decision: No claim either way.

## 2. Two-tower and ranker gain?
- Status: Not started
- Method: compare with the recorded baselines on the same split
- Result: none
- Decision: Not built.

## 3. Scaling and A/B testing?
- Status: Design only
- Method: precompute candidates, rank online; A/B by user id with a guardrail on p95 latency
- Result: not measured
- Decision: Revisit after offline gains exist.
