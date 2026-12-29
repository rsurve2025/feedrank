# Architecture
Events -> unseen candidates -> rank by co-watch count, then popularity (also the cold start).

## Operations
Prometheus scrapes `/metrics`; alerts fire on 5xx ratio and downtime. State is in memory and lost on restart.
