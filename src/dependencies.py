from functools import lru_cache

import boto3
from brevo import Brevo

from src.config import get_settings
from src.integrations.brevo_client import BrevoClient
from src.integrations.dynamo_client import DynamoClient
from src.services.form_service import FormService
from src.services.message_service import MessageService


@lru_cache
def get_message_service():
    settings = get_settings()
    return MessageService(
        BrevoClient(Brevo(api_key=settings.email_key), settings), settings
    )


@lru_cache
def get_form_service():
    settings = get_settings()
    return FormService(DynamoClient(boto3.resource("dynamodb")), settings)
