"""The existing caller of validate()."""

from merget_demo.auth import validate


def handle_request(token):
    if not validate(token):
        return "denied"
    return "ok"
