"""Tests for the greeting page."""

from app.web import app


def test_greeting_shows_the_name():
    page = app.test_client().get("/greeting?name=alice").get_data(as_text=True)
    assert "<h1>Hello alice</h1>" in page
