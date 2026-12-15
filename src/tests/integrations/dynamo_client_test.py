from unittest.mock import MagicMock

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
