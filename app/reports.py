"""Text files of the reports folder."""

import os

from flask import Blueprint, request

bp = Blueprint("reports", __name__)

FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "reports")


def read(name):
    """The text of one file of the folder."""
    with open(os.path.join(FOLDER, name), encoding="utf-8") as file:
        return file.read()


@bp.route("/reports")
def show():
    """Return the file named by the ?name= query parameter."""
    return read(request.args.get("name", "")), 200, {"Content-Type": "text/plain"}
