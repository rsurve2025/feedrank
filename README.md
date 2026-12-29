# FeedRank
A toy two-step movie recommender on synthetic data.

## Run locally (Python 3.12)
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app:app --reload    # http://localhost:8000/docs
Test: `ruff check . && python -m pytest -q`

Try: GET /recommend/4

## Not built yet
MovieLens, time split, two-tower, FAISS, LightGBM, explanations, metrics.

## Evaluate on MovieLens
`python evaluate.py` compares popularity and co-watch with a time split. It replaces the MovieLens, time split and metrics items above. No results recorded yet.

## Monitoring and docs
`/metrics` is scraped by Prometheus (`docker compose up`, port 9090). Grafana, tracing and alert delivery are not set up.
Eval: `python evaluate.py`.
See `docs/decisions.md` and `docs/spikes.md`.
