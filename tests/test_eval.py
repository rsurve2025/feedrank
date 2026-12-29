from evaluate import evaluate, popular, split


def test_split_has_no_leakage_and_metrics_work():
    events = [(1, "a", 1), (2, "a", 2), (2, "b", 3), (3, "c", 4), (1, "b", 5)]
    train, test = split(events)
    assert max(t for *_, t in train) < min(t for *_, t in test)
    assert evaluate(train, test, popular) == (1.0, 1.0)
