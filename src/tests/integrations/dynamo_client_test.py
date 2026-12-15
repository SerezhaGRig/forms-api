from decimal import Decimal
from unittest.mock import MagicMock

from boto3.dynamodb.types import TypeSerializer

from src.integrations.dynamo_client import DynamoClient


def test_save_puts_item_in_the_named_table():
    dynamodb = MagicMock()
    client = DynamoClient(dynamodb)
    item = {"form_id": "contact", "id": "1"}

    result = client.save("forms", item)

    dynamodb.Table.assert_called_once_with("forms")
    put_item = dynamodb.Table.return_value.put_item
    put_item.assert_called_once_with(Item=item)
    assert result is put_item.return_value


def test_save_converts_floats_at_any_depth():
    dynamodb = MagicMock()
    fields = {"price": 1.1, "count": 2, "ok": True, "nested": [{"score": 0.5}]}

    DynamoClient(dynamodb).save("forms", {"form_fields": fields})

    item = dynamodb.Table.return_value.put_item.call_args.kwargs["Item"]
    TypeSerializer().serialize(item)
    assert item["form_fields"] == {
        "price": Decimal("1.1"),
        "count": 2,
        "ok": True,
        "nested": [{"score": Decimal("0.5")}],
    }
