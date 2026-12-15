from src.config import Settings
from brevo import Brevo

from brevo.transactional_emails import (
    SendTransacEmailRequestSender,
    SendTransacEmailRequestToItem,
)

class BrevoClient:
    def __init__(self, client: Brevo, settings: Settings):
        self.to_email = settings.to_email
        self.sender_email = settings.sender_email
        self.client = client

    def send(self, body):
        self.client.transactional_emails.send_transac_email(
            subject="Hello from Brevo!",
            html_content=body,
            sender=SendTransacEmailRequestSender(
                name="Alex from Brevo",
                email=self.sender_email,
            ),
            to=[
                SendTransacEmailRequestToItem(
                    email=self.to_email,
                    name="John Doe",
                )
            ],
        )
