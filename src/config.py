from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    email_key: str
    to_email: str
    sender_email: str
    dynamodb_table: str


@lru_cache
def get_settings() -> Settings:
    # The values come from environment variables, which pyright cannot see.
    return Settings()  # pyright: ignore[reportCallIssue]
