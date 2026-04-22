"""Application settings loaded from environment variables."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Telecom Support Agent"
    debug: bool = False

    # Database
    database_url: str

    # Claude / Anthropic
    anthropic_api_key: str
    model: str = "claude-sonnet-4-6"

    # Auth
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    class Config:
        env_file = ".env"


settings = Settings()
