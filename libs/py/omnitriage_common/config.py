from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    service_name: str = "omnitriage"
    database_url: str = "postgresql+psycopg://omnitriage:change-me-for-local-use@localhost:5432/omnitriage"
    redis_url: str = "redis://localhost:6379/0"


settings = Settings()
