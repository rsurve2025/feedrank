"""Time-split evaluation on MovieLens. Downloads data; follow GroupLens usage terms."""
import csv
import io
import math
import urllib.request
import zipfile
from collections import Counter

from app import recommend_from

URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"

def split(events: list, share: float = 0.8):
    cut = sorted(t for *_, t in events)[int(len(events) * share)]
    return [e for e in events if e[2] < cut], [e for e in events if e[2] >= cut]

def evaluate(train: list, test: list, rec, k: int = 100) -> tuple[float, float]:
    known = {u for u, *_ in train}
    recalls, ndcgs = [], []
    for user in sorted({u for u, *_ in test} & known):
        truth = {m for u, m, _ in test if u == user}
        got = rec(train, user, k)
        recalls.append(len(truth & set(got)) / len(truth))
        dcg = sum(1 / math.log2(i + 2) for i, m in enumerate(got[:10]) if m in truth)
        ndcgs.append(dcg / sum(1 / math.log2(i + 2) for i in range(min(len(truth), 10))))
    n = max(len(recalls), 1)
    return sum(recalls) / n, sum(ndcgs) / n

def popular(train: list, user, k: int) -> list:
    seen = {m for u, m, _ in train if u == user}
    return [m for m, _ in Counter(m for _, m, _ in train).most_common() if m not in seen][:k]

if __name__ == "__main__":
    raw = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(URL, timeout=60).read()))
    rows = csv.DictReader(io.TextIOWrapper(raw.open("ml-latest-small/ratings.csv")))
    events = [(int(r["userId"]), r["movieId"], int(r["timestamp"])) for r in rows if float(r["rating"]) >= 4]
    train, test = split(events)
    for name, rec in (("popularity", popular), ("co-watch", recommend_from)):
        r, n = evaluate(train, test, rec)
        print(f"{name}: recall@100={r:.3f} ndcg@10={n:.3f}")
