import os

class Settings:
    """
    Application configuration settings.
    """

    PROJECT_NAME: str = "Address Book API"
    VERSION: str = "1.0.0"

    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", "sqlite:///./addresses.db"
    )


settings = Settings()