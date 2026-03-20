import logging
from collections.abc import AsyncGenerator

from apps.api.core.exceptions import LLMProviderError
from services.llm_gateway.base import (
    BaseLLMProvider,
    LLMRequest,
    LLMResponse,
    LLMStreamChunk,
)
from services.llm_gateway.providers import (
    AnthropicProvider,
    GeminiProvider,
    OllamaProvider,
    OpenAIProvider,
)

logger = logging.getLogger("aegis.llm_gateway")


class LLMGatewayRouter:
    def __init__(self):
        self.providers: dict[str, BaseLLMProvider] = {
            "openai": OpenAIProvider(),
            "anthropic": AnthropicProvider(),
            "gemini": GeminiProvider(),
            "ollama": OllamaProvider(),
        }
        # Fallback priority order
        self.fallback_chain = ["openai", "anthropic", "gemini", "ollama"]

    async def completion(self, request: LLMRequest) -> LLMResponse:
        """Route completion request to specified provider with automatic fallback on failure."""
        primary_provider = request.provider.lower()
        chain = [primary_provider] + [p for p in self.fallback_chain if p != primary_provider]

        last_error = None
        for p_name in chain:
            if p_name in self.providers:
                try:
                    logger.info(f"LLM Gateway attempting completion via provider: '{p_name}'")
                    provider_impl = self.providers[p_name]
                    response = await provider_impl.generate(request)
                    return response
                except Exception as e:
                    logger.warning(f"Provider '{p_name}' failed: {e!s}. Triggering fallback...")
                    last_error = e

        raise LLMProviderError("All_Providers_Failed", f"All fallback providers failed. Last error: {last_error!s}")

    async def stream_completion(self, request: LLMRequest) -> AsyncGenerator[LLMStreamChunk, None]:
        """Stream completion response from requested provider."""
        provider_name = request.provider.lower()
        provider_impl = self.providers.get(provider_name, self.providers["openai"])
        async for chunk in provider_impl.generate_stream(request):
            yield chunk


# Singleton instance
gateway_router = LLMGatewayRouter()
