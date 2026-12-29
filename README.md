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
