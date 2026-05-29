from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_url: str = "postgresql+asyncpg://user:password@localhost:5432/payments"
    rabbit_url: str = "amqp://guest:guest@localhost:5672/"
    api_key: str = "super-secret-key"
    debug: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

