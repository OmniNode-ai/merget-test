from merget_demo.auth import DEFAULT_CONTEXT, validate


def test_validate():
    assert validate(DEFAULT_CONTEXT, "demo-token")
    assert not validate(DEFAULT_CONTEXT, "other")
