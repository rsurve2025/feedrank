# Design decisions: feedrank

## 1. Baselines
- Chosen: popularity and co-watch counts
- Rejected: two-tower first: no reference point
- Cost: weak for rare items
- Revisit when: baselines are recorded on MovieLens

## 2. Split
- Chosen: by time
- Rejected: random split: trains on the future
- Cost: users new in the test period are not scored
- Revisit when: never for offline ranking

## 3. Data
- Chosen: synthetic for serving, MovieLens for evaluation
- Rejected: committing data: license and size
- Cost: the API does not serve real movies
- Revisit when: a data pipeline exists

## 4. Metrics
- Chosen: recall@100 and NDCG@10
- Rejected: accuracy: meaningless for ranked lists
- Cost: no coverage or online measure yet
- Revisit when: a ranker is added
