"""Two stages: co-watched candidates, then ranking by (co-watch score, popularity). Synthetic data."""
from collections import Counter

from fastapi import FastAPI

from monitoring import instrument

# (user, movie, time)
EVENTS = [(1, "Alien", 1), (1, "Aliens", 2), (2, "Alien", 3), (2, "Aliens", 4), (2, "Heat", 5),
          (3, "Heat", 6), (3, "Ronin", 7), (4, "Alien", 8)]
app = FastAPI(title="FeedRank")

def recommend_from(events: list, user: int, k: int = 3) -> list[str]:
    seen = {m for u, m, _ in events if u == user}
    pop = Counter(m for _, m, _ in events)
    peers = {u for u, m, _ in events if m in seen and u != user}
    co = Counter(m for u, m, _ in events if u in peers)
    candidates = [m for m in pop if m not in seen]
    return sorted(candidates, key=lambda m: (-co[m], -pop[m], m))[:k]

@app.get("/recommend/{user_id}")
def recommend(user_id: int) -> dict:
    return {"user": user_id, "movies": recommend_from(EVENTS, user_id)}

instrument(app)
