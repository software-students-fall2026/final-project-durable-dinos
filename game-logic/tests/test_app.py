"""Tests for the game API placeholder app"""

from app import app


def test_check():
    """The health route reports 'ok'"""
    response = app.test_client().get("/check")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
