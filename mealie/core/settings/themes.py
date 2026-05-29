from pydantic_settings import BaseSettings, SettingsConfigDict


class Theme(BaseSettings):
    light_primary: str = "#C0392B"
    light_accent: str = "#007A99"
    light_secondary: str = "#7B1C2E"
    light_success: str = "#43A047"
    light_info: str = "#1976D2"
    light_warning: str = "#E53935"
    light_error: str = "#EF5350"

    dark_primary: str = "#C0392B"
    dark_accent: str = "#007A99"
    dark_secondary: str = "#7B1C2E"
    dark_success: str = "#43A047"
    dark_info: str = "#1976D2"
    dark_warning: str = "#E53935"
    dark_error: str = "#EF5350"
    model_config = SettingsConfigDict(env_prefix="theme_", extra="allow")
