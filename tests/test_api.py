from merget_demo.api import handle_request


def test_known_token_is_accepted():
    assert handle_request("demo-token") == "ok"


def test_unknown_token_is_denied():
    assert handle_request("other") == "denied"
