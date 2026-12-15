from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from mypy_boto3_dynamodb.service_resource import DynamoDBServiceResource
    from mypy_boto3_dynamodb.type_defs import PutItemOutputTableTypeDef


class DynamoClient:
    def __init__(self, dynamodb: DynamoDBServiceResource):
        self.dynamodb = dynamodb

    def save(self, table: str, data: dict[str, Any]) -> PutItemOutputTableTypeDef:
        dynamo_table = self.dynamodb.Table(table)
        return dynamo_table.put_item(Item=data)
