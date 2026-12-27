from datetime import date, datetime, timedelta, timezone

from fastapi.testclient import TestClient

from src.main import app


def test_get_datetime():
    before = datetime.now(timezone.utc)
    with TestClient(app) as client:
        response = client.get("/datetime")
    after = datetime.now(timezone.utc)

    assert response.status_code == 200
    data = response.json()
    assert set(data) == {"datetime"}
    result = datetime.fromisoformat(data["datetime"])
    assert result.utcoffset() == timedelta(0)
    assert before <= result <= after


def test_get_tomorrow():
    before = datetime.now(timezone.utc).date() + timedelta(days=1)
    with TestClient(app) as client:
        response = client.get("/tomorrow")
    after = datetime.now(timezone.utc).date() + timedelta(days=1)

    assert response.status_code == 200
    data = response.json()
    assert set(data) == {"date"}
    result = date.fromisoformat(data["date"])
    assert before <= result <= after
