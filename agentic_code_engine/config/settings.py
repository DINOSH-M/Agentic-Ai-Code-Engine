from pydantic import BaseModel, Field


class AppSettings(BaseModel):
    """Runtime settings for ACE."""

    app_name: str = "Agentic Code-Engine"
    environment: str = Field(default="development")
    openai_model: str = Field(default="gpt-4o-mini")
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)


settings = AppSettings()
