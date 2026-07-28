from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.events.bus import SystemEvent, event_bus

router = APIRouter(prefix="/events", tags=["Distributed Event Bus & Messaging"])


@router.post("/publish")
async def publish_event(
    topic: str,
    event_type: str,
    payload: dict[str, Any],
    current_user: User = Depends(require_permission("integration.manage")),
) -> SystemEvent:
    """Publish event to Kafka, RabbitMQ, or Redis Streams topic."""
    return await event_bus.publish(topic, event_type, payload)


@router.get("/replay/{topic}")
async def replay_topic_events(
    topic: str,
    from_timestamp: int = 0,
    current_user: User = Depends(require_permission("audit.read")),
) -> list[SystemEvent]:
    """Replay historical topic event stream for event sourcing and state reconstruction."""
    return await event_bus.replay_events(topic, from_timestamp)
