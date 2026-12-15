import json
import logging
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from boto3.dynamodb.types import TypeSerializer

from src.integrations.dynamo_client import DynamoClient
from src.lambdas.message import send
from src.services.form_service import FormService
from src.services.message_service import MessageService

BODY = {"form_id": "contact", "form_fields": {"name": "Ann", "score": 1.5}}


@pytest.fixture
def clients(monkeypatch):
    """Run the real services on a fake DynamoDB resource and email client."""
    dynamodb, email = MagicMock(), MagicMock()
    settings = MagicMock(dynamodb_table="forms")
    form_service = FormService(DynamoClient(dynamodb), settings)
    message_service = MessageService(email, settings)
    monkeypatch.setattr(send, "get_form_service", lambda: form_service)
    monkeypatch.setattr(send, "get_message_service", lambda: message_service)
    return SimpleNamespace(table=dynamodb.Table.return_value, email=email)


def call(body: str):
    return send.handler({"body": body}, SimpleNamespace())


def test_handler_saves_an_item_dynamodb_accepts(clients):
    result = call(json.dumps(BODY))

    assert result["statusCode"] == 200
    item = clients.table.put_item.call_args.kwargs["Item"]
    # boto3 runs this same serializer on put_item; it raises TypeError on floats.
    serializer = TypeSerializer()
    serialized = {name: serializer.serialize(value) for name, value in item.items()}
    assert serialized["form_id"] == {"S": "contact"}
    assert "S" in serialized["id"]
    assert "N" in serialized["createdAt"]


def test_handler_emails_the_form_as_html(clients):
    call(json.dumps(BODY))

    html = clients.email.send.call_args.args[0]
    assert "<li><strong>name:</strong> Ann</li>" in html
    assert "<li><strong>score:</strong> 1.5</li>" in html


@pytest.mark.parametrize("body, status", [(json.dumps(BODY), 200), ("not json", 400)])
def test_responses_allow_other_origins(clients, body, status):
    result = call(body)

    assert result["statusCode"] == status
    assert result["headers"]["Access-Control-Allow-Origin"] == "*"


def test_handler_does_not_log_submitted_values(clients, caplog):
    with caplog.at_level(logging.DEBUG):
        call(json.dumps(BODY))

    assert "contact" in caplog.text
    assert "Ann" not in caplog.text
