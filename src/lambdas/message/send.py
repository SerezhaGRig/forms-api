import logging
import time
from typing import Any

from src.dependencies import get_form_service, get_message_service
from src.schemas.forms import FormTableSchema
from src.utils.responses import response
from src.utils.validation import validate_body

logger = logging.getLogger()
logger.setLevel(logging.INFO)


@validate_body(FormTableSchema)
def handler(
    body: FormTableSchema, event: dict[str, Any], context: Any
) -> dict[str, Any]:
    # Log only the form id: form_fields can hold personal information.
    logger.info("received form %r", body.form_id)
    data = body.model_dump()
    get_form_service().save(data, timestamp=int(time.time()))
    get_message_service().send(data)
    return response(200, "Success")
