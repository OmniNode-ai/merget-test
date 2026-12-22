"""Token validation against the synthetic demo values carried by a context."""

from typing import NamedTuple


class Context(NamedTuple):
    allowed_tokens: frozenset


DEFAULT_CONTEXT = Context(allowed_tokens=frozenset({"demo-token"}))


def validate(ctx, token):
    """Return True when the context allows the token."""
    return token in ctx.allowed_tokens
