from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # MiniMax (Anthropic-compatible)
    ANTHROPIC_BASE_URL: str
    ANTHROPIC_API_KEY: str

    # Mistral (DevStral Small 2)
    MISTRAL_API_KEY: str

    # System config
    REQUEST_TIMEOUT: int = 30
    MAX_RETRIES: int = 3

    class Config:
        env_file = ".env"


settings = Settings()
