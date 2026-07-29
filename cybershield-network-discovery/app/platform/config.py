from app.core.config import settings, Settings

# Single shared settings instance throughout the entire application
platform_config = settings
__all__ = ["settings", "platform_config", "Settings"]
