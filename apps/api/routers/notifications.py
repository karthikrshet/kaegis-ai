from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import get_current_user
from apps.api.models.user import User
from services.notifications.dispatcher import (
    NotificationPayload,
    notification_dispatcher,
)

router = APIRouter(prefix="/notifications", tags=["Enterprise Notifications"])


@router.post("/send")
async def send_notification(
    payload: NotificationPayload,
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Send enterprise alert across Email, Slack, Teams, Discord, or Webhooks."""
    return await notification_dispatcher.dispatch(payload)
