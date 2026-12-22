"""Token validation against a fixed set of synthetic demo values."""

DEMO_TOKENS = frozenset({"demo-token"})


def validate(token):
    """Return True when the token is a known demo value."""
    return token in DEMO_TOKENS
