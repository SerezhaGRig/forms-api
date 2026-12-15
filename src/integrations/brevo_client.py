from brevo import Brevo
from brevo.transactional_emails import (
    SendTransacEmailRequestSender,
    SendTransacEmailRequestToItem,
)

from src.config import Settings


class BrevoClient:
    def __init__(self, client: Brevo, settings: Settings):
        self.to_email = settings.to_email
        self.sender_email = settings.sender_email
        self.client = client

    def send(self, body: str):
        self.client.transactional_emails.send_transac_email(
            subject="New form submission",
            html_content=body,
            sender=SendTransacEmailRequestSender(email=self.sender_email),
            to=[SendTransacEmailRequestToItem(email=self.to_email)],
        )
