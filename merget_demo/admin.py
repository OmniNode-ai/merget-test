"""A second caller of validate()."""

from merget_demo.auth import validate


def delete_record(token, record_id):
    if not validate(token):
        return "denied"
    return f"deleted {record_id}"
