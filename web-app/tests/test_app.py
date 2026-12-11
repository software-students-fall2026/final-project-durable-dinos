"""Tests for the web app"""


def test_health(client):
    """The health route reports ok."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
