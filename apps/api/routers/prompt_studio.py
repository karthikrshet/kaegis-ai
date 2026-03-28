from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.prompt_studio.studio import PromptABTestRequest, prompt_studio_service

router = APIRouter(prefix="/prompt-studio", tags=["Prompt Engineering Studio"])


@router.post("/ab-test")
async def run_prompt_ab_test(
    request: PromptABTestRequest,
    current_user: User = Depends(require_permission("prompt.create")),
) -> dict[str, Any]:
    """Execute prompt A/B testing experiment to evaluate performance and user satisfaction."""
    return await prompt_studio_service.run_ab_test(request)
