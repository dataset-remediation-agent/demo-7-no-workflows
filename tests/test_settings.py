"""Tests for the settings import and export."""

from app.settings import export_settings
from app.web import app


def test_exported_settings_can_be_imported():
    text = export_settings({"theme": "dark"})
    body = app.test_client().get("/settings/import", query_string={"data": text}).get_json()
    assert body == {"theme": "dark"}
