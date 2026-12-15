from src.config import Settings
from typing import Any, Protocol
from uuid import uuid4

class DBStrategy(Protocol):
    def save(self, table: str, data: dict[str, Any]) -> object: ...

class FormService():
    def __init__(self, strategy: DBStrategy, settings: Settings):
        self.strategy = strategy
        self.settings = settings
    
    def save(self, form: dict[str, Any], timestamp: int):
        form_to_save = { 
            **form, 
            "id": str(uuid4()),
            "createdAt": timestamp, 
            "updatedAt": timestamp, 
        }
        self.strategy.save(self.settings.dynamodb_table, form_to_save)
