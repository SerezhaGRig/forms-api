from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    email_key: str
    to_email: str
    sender_email: str
    dynamodb_table: str



@lru_cache
def get_settings() -> Settings:
    return Settings()
