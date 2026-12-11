"""Fixtures for pytest-flask. This file also makes the app importable in tests"""

import pytest

from app import app as flask_app


@pytest.fixture(name="app")
def fixture_app():
    """Provide the Flask app to pytest-flask"""
    return flask_app
