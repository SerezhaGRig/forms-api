from decimal import Decimal
from typing import Any

from pydantic import BaseModel, Field, field_validator


class FormTableSchema(BaseModel):
    form_id: str = Field(min_length=1)
    form_fields: dict[str, Any]

    @field_validator("form_fields")
    @classmethod
    def convert_floats(cls, value: dict[str, Any]) -> dict[str, Any]:
        return _floats_to_decimal(value)


def _floats_to_decimal(value: Any) -> Any:
    """Convert floats at any depth, since DynamoDB only accepts Decimal."""
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, dict):
        return {key: _floats_to_decimal(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_floats_to_decimal(item) for item in value]
    return value
