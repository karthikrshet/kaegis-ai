from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import get_current_user, require_permission
from apps.api.models.user import User
from services.api_gateway.limiter import rate_limiter
from services.api_gateway.webhooks import webhook_dispatcher

router = APIRouter(prefix="/gateway", tags=["API Management & Gateway"])


@router.post("/rate-limit/check")
async def check_rate_limit(
    api_key_hash: str,
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Check API rate limit status for current key."""
    return rate_limiter.is_allowed(api_key_hash)


@router.post("/webhooks/dispatch")
async def dispatch_webhook(
    target_url: str,
    event_name: str,
    payload: dict[str, Any],
    secret: str = "whsec_supersecretkey123",
    current_user: User = Depends(require_permission("integration.manage")),
) -> dict[str, Any]:
    """Manually test HMAC-SHA256 signed webhook delivery."""
    return await webhook_dispatcher.dispatch_event(target_url, event_name, payload, secret)
