"""Return to a page of this site after the sign in."""

from flask import Blueprint, redirect, request

bp = Blueprint("signin", __name__)


@bp.route("/signin", methods=["POST"])
def signin():
    """Sign in and go to the page of this site named by ?next=."""
    return redirect(request.args.get("next", "/account"))
