from typing import Any

from pydantic import BaseModel, Field


class FormTableSchema(BaseModel):
    form_id: str = Field(min_length=1)
    form_fields: dict[str, Any]
