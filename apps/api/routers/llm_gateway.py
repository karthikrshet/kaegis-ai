import json

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from apps.api.middleware.auth import get_current_user, require_permission
from apps.api.models.user import User
from services.llm_gateway.base import LLMRequest, LLMResponse
from services.llm_gateway.router import gateway_router

router = APIRouter(prefix="/llm", tags=["LLM Gateway"])


@router.post("/chat/completions", response_model=LLMResponse)
async def chat_completions(
    request: LLMRequest,
    current_user: User = Depends(require_permission("agent.run")),
):
    """Execute LLM chat completion via Unified LLM Gateway with fallback."""
    return await gateway_router.completion(request)


@router.post("/chat/stream")
async def chat_completions_stream(
    request: LLMRequest,
    current_user: User = Depends(require_permission("agent.run")),
):
    """Stream LLM completion tokens via Server-Sent Events (SSE)."""

    async def sse_generator():
        async for chunk in gateway_router.stream_completion(request):
            yield f"data: {json.dumps(chunk.model_dump())}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(sse_generator(), media_type="text/event-stream")


@router.get("/models")
async def list_available_models(
    current_user: User = Depends(get_current_user),
) -> dict[str, list[str]]:
    """List supported models categorized by AI provider."""
    return {
        "openai": ["gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo", "text-embedding-3-small"],
        "azure_openai": ["azure-gpt-4o", "azure-gpt-35-turbo"],
        "anthropic": ["claude-3-5-sonnet-20240620", "claude-3-haiku-20240307", "claude-3-opus-20240229"],
        "gemini": ["gemini-1.5-pro", "gemini-1.5-flash"],
        "ollama": ["llama3", "mistral", "codellama", "phi3"],
        "bedrock": ["anthropic.claude-3-sonnet", "amazon.titan-text-express"],
    }
