import json
import time
import logging

from src.dependencies import get_form_service, get_message_service
from src.schemas.forms import FormTableSchema
from src.utils.validation import validate_body

logger = logging.getLogger()
logger.setLevel(logging.INFO)


@validate_body(FormTableSchema)
def handler(body: FormTableSchema, event, context):
    logger.info("event: %s", json.dumps(event))
    logger.info("context: %s", json.dumps(vars(context), default=str))
    data = body.model_dump()
    get_form_service().save(data, timestamp=int(time.time()))
    get_message_service().send(data)
    return {"statusCode": 200, "body": "Success"}
