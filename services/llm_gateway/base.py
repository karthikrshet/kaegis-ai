from abc import ABC, abstractmethod
from collections.abc import AsyncGenerator
from typing import Any

from pydantic import BaseModel, Field


class Message(BaseModel):
    role: str = Field(description="system | user | assistant | tool")
    content: str
    name: str | None = None


class LLMRequest(BaseModel):
    provider: str = Field(default="openai", description="openai | azure | anthropic | gemini | ollama | bedrock")
    model: str = Field(default="gpt-4o")
    messages: list[Message]
    temperature: float = 0.7
    max_tokens: int | None = 2048
    top_p: float = 1.0
    stream: bool = False
    tools: list[dict[str, Any]] | None = None
    extra_params: dict[str, Any] = Field(default_factory=dict)


class LLMResponse(BaseModel):
    id: str
    provider: str
    model: str
    content: str
    finish_reason: str = "stop"
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    estimated_cost: float = 0.0
    latency_ms: float = 0.0


class LLMStreamChunk(BaseModel):
    id: str
    model: str
    delta: str
    finish_reason: str | None = None


class BaseLLMProvider(ABC):
    @abstractmethod
    async def generate(self, request: LLMRequest) -> LLMResponse:
        """Generate full completion response."""

    @abstractmethod
    async def generate_stream(self, request: LLMRequest) -> AsyncGenerator[LLMStreamChunk, None]:
        """Stream completion response chunks."""
