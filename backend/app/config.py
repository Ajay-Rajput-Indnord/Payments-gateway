"""Application settings loaded from environment variables."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for the refund API.

    Amounts are expressed in integer minor units (e.g. cents) throughout,
    so ``auto_approve_threshold_minor_units`` of 5000 means 50.00 in a
    two-decimal currency.
    """

    model_config = SettingsConfigDict(env_prefix="REFUND_API_")

    database_url: str = "sqlite:///./refund_api.db"
    auto_approve_threshold_minor_units: int = 5000
    max_capture_age_days: int = 180


settings = Settings()
