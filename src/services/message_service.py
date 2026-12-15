from typing import Protocol
from src.config import Settings

class MessagingStrategy(Protocol):
    def send(self, body: str): ...

class MessageService():
    def __init__(self, strategy: MessagingStrategy, settings: Settings):
        self.strategy = strategy
        self.settings = settings
    
    def send(self,body: str):
        self.strategy.send(body)
