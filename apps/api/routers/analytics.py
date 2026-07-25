from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import get_current_user
from apps.api.models.user import User
from services.analytics.engine import analytics_engine

router = APIRouter(prefix="/analytics", tags=["Enterprise Analytics & BI"])


@router.get("/summary")
async def get_analytics_summary(
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Get enterprise usage, departmental cost allocation, and model performance analytics."""
    return await analytics_engine.get_enterprise_analytics()
