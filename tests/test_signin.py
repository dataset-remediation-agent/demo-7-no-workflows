"""Tests for the sign in."""

from app.web import app


def test_signin_returns_to_the_page():
    response = app.test_client().post("/signin?next=/cart")
    assert response.headers["Location"] == "/cart"
