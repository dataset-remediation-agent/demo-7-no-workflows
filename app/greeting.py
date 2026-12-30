"""Greeting page."""

from flask import Blueprint, request

bp = Blueprint("greeting", __name__)


@bp.route("/greeting")
def show():
    """Greet the visitor named by the ?name= query parameter."""
    name = request.args.get("name", "guest")
    return "<html><body><h1>Hello " + name + "</h1></body></html>"
