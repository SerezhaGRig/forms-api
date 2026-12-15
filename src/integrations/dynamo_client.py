from decimal import Decimal
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mypy_boto3_dynamodb.service_resource import DynamoDBServiceResource
    from mypy_boto3_dynamodb.type_defs import PutItemOutputTableTypeDef


class DynamoClient:
    def __init__(self, dynamodb: DynamoDBServiceResource):
        self.dynamodb = dynamodb

    def save(self, table: str, data: dict[str, Any]) -> PutItemOutputTableTypeDef:
        dynamo_table = self.dynamodb.Table(table)
        return dynamo_table.put_item(Item=_floats_to_decimal(data))


def _floats_to_decimal(value: Any) -> Any:
    """Convert floats at any depth, since boto3 rejects them."""
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, dict):
        return {key: _floats_to_decimal(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_floats_to_decimal(item) for item in value]
    return value
