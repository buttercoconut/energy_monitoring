# Configuration using pydantic settings
# -------------------------------------
# All environment variables are loaded from a .env file or the system.
# The settings are used throughout the application.

from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = Field(
        "postgresql+asyncpg://postgres:postgres@localhost:5432/energy_db",
        env="DATABASE_URL",
    )

    # Redis
    REDIS_URL: str = Field("redis://localhost:6379/0", env="REDIS_URL")

    # MQTT broker
    MQTT_BROKER_URL: str = Field("mqtt://localhost:1883", env="MQTT_BROKER_URL")
    MQTT_TOPIC: str = Field("energy/+/data", env="MQTT_TOPIC")

    # OAuth2
    SECRET_KEY: str = Field("supersecret", env="SECRET_KEY")
    ALGORITHM: str = Field("HS256", env="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")

    # ARIMA
    ARIMA_ORDER: tuple[int, int, int] = (1, 1, 1)

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
