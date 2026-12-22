"""The existing caller of validate()."""

from merget_demo.auth import DEFAULT_CONTEXT, validate


def handle_request(token, ctx=DEFAULT_CONTEXT):
    if not validate(ctx, token):
        return "denied"
    return "ok"
