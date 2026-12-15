from brevo import Brevo

from src.services.message_service import MessageService
from src.config import get_settings
from functools import lru_cache
from src.integrations.brevo_client import BrevoClient
from src.services.form_service import FormService
from src.integrations.dynamo_client import DynamoClient
import boto3


@lru_cache
def get_message_service():
    settings = get_settings()
    return MessageService(BrevoClient(Brevo(api_key=settings.email_key),settings), settings)

@lru_cache
def get_form_service():
    settings = get_settings()
    return FormService(DynamoClient(boto3.resource('dynamodb')), settings)