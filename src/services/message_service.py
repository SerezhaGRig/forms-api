from typing import Any, Protocol
from src.config import Settings
from src.utils.email import render_form_html

class MessagingStrategy(Protocol):
    def send(self, body: str): ...

class MessageService():
    def __init__(self, strategy: MessagingStrategy, settings: Settings):
        self.strategy = strategy
        self.settings = settings
    
    def send(self, form: dict[str, Any]):
        self.strategy.send(render_form_html(form))
