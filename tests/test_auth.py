from merget_demo.auth import validate


def test_validate():
    assert validate("demo-token")
    assert not validate("other")
