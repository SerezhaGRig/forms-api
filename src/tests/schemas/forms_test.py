from decimal import Decimal

from boto3.dynamodb.types import TypeSerializer

from src.schemas.forms import FormTableSchema


def test_converts_floats_at_any_depth():
    form = FormTableSchema.model_validate_json(
        """{
            "form_id": "contact",
            "form_fields": {
                "price": 1.1, "count": 2, "ok": true, "nested": [{"score": 0.5}]
            }
        }"""
    )

    assert form.form_fields == {
        "price": Decimal("1.1"),
        "count": 2,
        "ok": True,
        "nested": [{"score": Decimal("0.5")}],
    }
    TypeSerializer().serialize(form.model_dump())
