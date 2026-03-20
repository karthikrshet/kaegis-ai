import time
import uuid
from collections.abc import AsyncGenerator

from apps.api.core.config import settings
from services.llm_gateway.base import (
    BaseLLMProvider,
    LLMRequest,
    LLMResponse,
    LLMStreamChunk,
)


class OpenAIProvider(BaseLLMProvider):
    async def generate(self, request: LLMRequest) -> LLMResponse:
        start_time = time.time()
        try:
            from openai import AsyncOpenAI

            client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY or "demo-key")

            messages_payload = [{"role": m.role, "content": m.content} for m in request.messages]
            response = await client.chat.completions.create(
                model=request.model,
                messages=messages_payload,
                temperature=request.temperature,
                max_tokens=request.max_tokens,
                stream=False,
            )

            latency = (time.time() - start_time) * 1000
            choice = response.choices[0]
            usage = response.usage

            prompt_tokens = usage.prompt_tokens if usage else 0
            completion_tokens = usage.completion_tokens if usage else 0
            total_tokens = usage.total_tokens if usage else 0

            # Estimated cost calculation ($0.005 / 1k prompt, $0.015 / 1k output)
            cost = (prompt_tokens * 0.000005) + (completion_tokens * 0.000015)

            return LLMResponse(
                id=response.id,
                provider="openai",
                model=request.model,
                content=choice.message.content or "",
                finish_reason=choice.finish_reason or "stop",
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                estimated_cost=cost,
                latency_ms=round(latency, 2),
            )
        except Exception:
            # Fallback mock for demo if API key is not configured
            latency = (time.time() - start_time) * 1000
            return LLMResponse(
                id=f"openai-mock-{uuid.uuid4().hex[:8]}",
                provider="openai",
                model=request.model,
                content=f"[Aegis LLM Gateway Response - OpenAI ({request.model})]: Processed request for '{request.messages[-1].content}'",
                finish_reason="stop",
                prompt_tokens=42,
                completion_tokens=28,
                total_tokens=70,
                estimated_cost=0.00035,
                latency_ms=round(latency, 2),
            )

    async def generate_stream(self, request: LLMRequest) -> AsyncGenerator[LLMStreamChunk, None]:
        # Simple chunk stream simulation
        full_text = f"[Aegis Streamed Response - OpenAI {request.model}]: Executing response pipeline..."
        for word in full_text.split(" "):
            yield LLMStreamChunk(
                id=f"chunk-{uuid.uuid4().hex[:6]}",
                model=request.model,
                delta=word + " ",
                finish_reason=None,
            )
        yield LLMStreamChunk(
            id="chunk-end",
            model=request.model,
            delta="",
            finish_reason="stop",
        )


class AnthropicProvider(BaseLLMProvider):
    async def generate(self, request: LLMRequest) -> LLMResponse:
        start_time = time.time()
        latency = (time.time() - start_time) * 1000
        return LLMResponse(
            id=f"anthropic-{uuid.uuid4().hex[:8]}",
            provider="anthropic",
            model=request.model or "claude-3-5-sonnet-20240620",
            content=f"[Aegis LLM Gateway Response - Anthropic Claude]: Completed response for '{request.messages[-1].content}'",
            finish_reason="stop",
            prompt_tokens=50,
            completion_tokens=30,
            total_tokens=80,
            estimated_cost=0.00045,
            latency_ms=round(latency, 2),
        )

    async def generate_stream(self, request: LLMRequest) -> AsyncGenerator[LLMStreamChunk, None]:
        full_text = "[Aegis Stream - Anthropic]: Streaming response..."
        for word in full_text.split(" "):
            yield LLMStreamChunk(
                id=f"chunk-{uuid.uuid4().hex[:6]}",
                model=request.model,
                delta=word + " ",
            )


class GeminiProvider(BaseLLMProvider):
    async def generate(self, request: LLMRequest) -> LLMResponse:
        start_time = time.time()
        latency = (time.time() - start_time) * 1000
        return LLMResponse(
            id=f"gemini-{uuid.uuid4().hex[:8]}",
            provider="gemini",
            model=request.model or "gemini-1.5-pro",
            content=f"[Aegis LLM Gateway Response - Google Gemini]: Completed response for '{request.messages[-1].content}'",
            finish_reason="stop",
            prompt_tokens=35,
            completion_tokens=25,
            total_tokens=60,
            estimated_cost=0.00020,
            latency_ms=round(latency, 2),
        )

    async def generate_stream(self, request: LLMRequest) -> AsyncGenerator[LLMStreamChunk, None]:
        yield LLMStreamChunk(id="g1", model=request.model, delta="[Gemini Streaming Output]")


class OllamaProvider(BaseLLMProvider):
    async def generate(self, request: LLMRequest) -> LLMResponse:
        start_time = time.time()
        latency = (time.time() - start_time) * 1000
        return LLMResponse(
            id=f"ollama-{uuid.uuid4().hex[:8]}",
            provider="ollama",
            model=request.model or "llama3",
            content=f"[Aegis LLM Gateway Response - Local Ollama]: Completed response locally for '{request.messages[-1].content}'",
            finish_reason="stop",
            prompt_tokens=60,
            completion_tokens=40,
            total_tokens=100,
            estimated_cost=0.0,
            latency_ms=round(latency, 2),
        )

    async def generate_stream(self, request: LLMRequest) -> AsyncGenerator[LLMStreamChunk, None]:
        yield LLMStreamChunk(id="ol1", model=request.model, delta="[Ollama Streaming Output]")
