from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import get_current_user
from apps.api.models.user import User
from services.marketplace.registry import MarketplacePublishItem, marketplace_registry

router = APIRouter(prefix="/marketplace", tags=["Agent, Workflow & Plugin Marketplaces"])


@router.get("/items")
async def list_marketplace_items(
    item_type: str = "",
    current_user: User = Depends(get_current_user),
) -> list[dict[str, Any]]:
    """List published agents, workflows, and custom tool plugins in the community marketplace."""
    return await marketplace_registry.list_items(item_type)


@router.post("/publish")
async def publish_marketplace_item(
    payload: MarketplacePublishItem,
    current_user: User = Depends(get_current_user),
) -> dict[str, Any]:
    """Publish custom AI Agent, Workflow template, or Plugin connector to marketplace."""
    return await marketplace_registry.publish(payload)
