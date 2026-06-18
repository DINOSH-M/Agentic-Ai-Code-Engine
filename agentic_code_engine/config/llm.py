from langchain_openai import ChatOpenAI

from agentic_code_engine.config.settings import settings


def build_llm() -> ChatOpenAI:
    """Create the shared LLM client used by agent nodes."""

    return ChatOpenAI(model=settings.openai_model, temperature=settings.temperature)
