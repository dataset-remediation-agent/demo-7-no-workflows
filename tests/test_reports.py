"""Tests for reports."""

from app.web import app


def test_file_is_returned():
    response = app.test_client().get("/reports?name=intro.txt")
    assert response.get_data(as_text=True) == "Introduction\n"
