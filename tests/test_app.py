from app import EVENTS, recommend_from


def test_ranks_cowatched_and_hides_seen():
    assert recommend_from(EVENTS, 4)[0] == "Aliens"
    assert "Alien" not in recommend_from(EVENTS, 4)

def test_cold_start_uses_popularity():
    assert recommend_from(EVENTS, 99)[0] == "Alien"
