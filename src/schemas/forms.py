from pydantic import BaseModel, Field
from typing import Any

class FormTableSchema(BaseModel):
    form_id: str = Field(min_length=1)
    form_fields: dict[str, Any]
