from unittest.mock import MagicMock

from src.services.form_service import FormService


def test_save_adds_id_and_timestamps_to_the_form():
    strategy = MagicMock()
    settings = MagicMock(dynamodb_table="forms")
    form = {"form_id": "contact", "form_fields": {"name": "Ann"}}

    FormService(strategy, settings).save(form, timestamp=1700000000)

    table, item = strategy.save.call_args.args
    assert table == "forms"
    assert isinstance(item["id"], str) and item["id"]
    assert item == {
        **form,
        "id": item["id"],
        "createdAt": 1700000000,
        "updatedAt": 1700000000,
    }


def test_save_gives_each_submission_its_own_id():
    strategy = MagicMock()
    service = FormService(strategy, MagicMock(dynamodb_table="forms"))
    form = {"form_id": "contact", "form_fields": {}}

    service.save(form, timestamp=1700000000)
    service.save(form, timestamp=1700000000)

    first, second = (call.args[1]["id"] for call in strategy.save.call_args_list)
    assert first != second
