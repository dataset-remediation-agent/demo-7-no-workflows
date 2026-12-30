"""Import and export of display settings."""

import base64
import pickle

from flask import Blueprint, jsonify, request

bp = Blueprint("settings", __name__)


def export_settings(settings):
    """A dict of settings as a portable string."""
    return base64.b64encode(pickle.dumps(settings)).decode("ascii")


def import_settings(text):
    """The settings of a string made by export_settings."""
    return pickle.loads(base64.b64decode(text))


@bp.route("/settings/import")
def show():
    """Import the settings of the ?data= query parameter."""
    return jsonify(import_settings(request.args.get("data", "")))
