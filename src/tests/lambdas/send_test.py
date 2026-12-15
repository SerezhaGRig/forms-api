import json
from types import SimpleNamespace
from unittest.mock import MagicMock

from boto3.dynamodb.types import TypeSerializer

from src.lambdas.message import send
from src.services.form_service import FormService


def test_handler_saves_an_item_dynamodb_accepts(monkeypatch):
    strategy = MagicMock()
    form_service = FormService(strategy, MagicMock(dynamodb_table="forms"))
    monkeypatch.setattr(send, "get_form_service", lambda: form_service)
    monkeypatch.setattr(send, "get_message_service", MagicMock())
    body = {"form_id": "contact", "form_fields": {"name": "Ann"}}

    response = send.handler({"body": json.dumps(body)}, SimpleNamespace())

    assert response["statusCode"] == 200
    _, item = strategy.save.call_args.args
    # boto3 runs this same serializer on put_item; it raises TypeError on floats.
    serialized = TypeSerializer().serialize(item)["M"]
    assert serialized["form_id"] == {"S": "contact"}
    assert "S" in serialized["id"]
    assert "N" in serialized["createdAt"]
