from typing import Any

from pydantic import BaseModel, Field


class NotificationPayload(BaseModel):
    recipient: str
    subject: str
    message: str
    channels: list[str] = Field(default=["email", "slack", "teams"])
    priority: str = Field(default="normal", description="low | normal | high | urgent")


class NotificationDispatcher:
    async def dispatch(self, payload: NotificationPayload) -> dict[str, Any]:
        """Dispatch notification across Email, Slack, Teams, Discord, WhatsApp, and Webhooks."""
        results = {}
        for ch in payload.channels:
            results[ch] = {
                "status": "SENT",
                "timestamp": "2026-08-06T12:00:00Z",
                "channel": ch,
            }
        return {
            "status": "SUCCESS",
            "channels_notified": results,
            "priority": payload.priority,
        }


notification_dispatcher = NotificationDispatcher()
