from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import get_current_user
from apps.api.models.user import User
from services.search.engine import SearchQueryRequest, search_engine

router = APIRouter(prefix="/search", tags=["Global Enterprise Search"])


@router.post("/query")
async def execute_global_search(
    request: SearchQueryRequest,
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Search across Agents, Workflows, Prompts, Documents, and Audit Logs."""
    return await search_engine.global_search(request)
