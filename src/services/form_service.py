from src.config import Settings
from typing import Any, Protocol

class DBStrategy(Protocol):
    def save(self, table: str, data: dict[str, Any]) -> object: ...

class FormService():
    def __init__(self, strategy: DBStrategy, settings: Settings):
        self.strategy = strategy
        self.settings = settings
    
    def save(self, form: dict[str, Any], timestamp: float | None):
        form_to_save = { 
            **form, 
            "createdAt": timestamp, 
            "updatedAt": timestamp, 
        }
        self.strategy.save(self.settings.dynamodb_table, form_to_save)
