from merget_demo.admin import delete_record


def test_known_token_can_delete():
    assert delete_record("demo-token", 7) == "deleted 7"


def test_unknown_token_cannot_delete():
    assert delete_record("other", 7) == "denied"
