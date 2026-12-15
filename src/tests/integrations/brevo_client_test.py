from unittest.mock import MagicMock

from brevo.transactional_emails import (
    SendTransacEmailRequestSender,
    SendTransacEmailRequestToItem,
)

from src.integrations.brevo_client import BrevoClient
from src.config import Settings


def test_send_passes_body_and_addresses_to_brevo():
    brevo = MagicMock()
    settings = Settings(
        email_key="test-key",
        to_email="to@example.com",
        sender_email="from@example.com",
        dynamodb_table="forms",
    )
    client = BrevoClient(brevo, settings)

    client.send("<p>hello</p>")

    brevo.transactional_emails.send_transac_email.assert_called_once_with(
        subject="Hello from Brevo!",
        html_content="<p>hello</p>",
        sender=SendTransacEmailRequestSender(name="Alex from Brevo", email="from@example.com"),
        to=[SendTransacEmailRequestToItem(email="to@example.com", name="John Doe")],
    )
