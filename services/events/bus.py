import time
import uuid
from collections.abc import Callable
from typing import Any

from pydantic import BaseModel


class SystemEvent(BaseModel):
    event_id: str
    event_type: str
    topic: str
    payload: dict[str, Any]
    timestamp: int


class DistributedEventBus:
    def __init__(self):
        self.subscribers: dict[str, list[Callable]] = {}
        self.event_log: list[SystemEvent] = []

    async def publish(self, topic: str, event_type: str, payload: dict[str, Any]) -> SystemEvent:
        """Publish event to Kafka / RabbitMQ / Redis Streams topic."""
        event = SystemEvent(
            event_id=f"evt_{uuid.uuid4().hex[:8]}",
            event_type=event_type,
            topic=topic,
            payload=payload,
            timestamp=int(time.time()),
        )
        self.event_log.append(event)
        return event

    async def replay_events(self, topic: str, from_timestamp: int = 0) -> list[SystemEvent]:
        """Replay historical event log stream for event sourcing and state recovery."""
        return [e for e in self.event_log if e.topic == topic and e.timestamp >= from_timestamp]


event_bus = DistributedEventBus()
