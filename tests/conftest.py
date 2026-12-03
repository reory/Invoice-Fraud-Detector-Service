import pytest

from app import app


@pytest.fixture
def client():
    """Provide Flask test client for route tests."""
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client