from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import get_current_user
from apps.api.models.user import User
from services.feature_flags.evaluator import (
    FeatureFlagEvaluationRequest,
    feature_flag_evaluator,
)

router = APIRouter(prefix="/flags", tags=["Feature Flags & Rollouts"])


@router.post("/evaluate")
async def evaluate_feature_flag(
    request: FeatureFlagEvaluationRequest,
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Evaluate feature flag for user, canary release, or environment target."""
    return feature_flag_evaluator.evaluate(request)
