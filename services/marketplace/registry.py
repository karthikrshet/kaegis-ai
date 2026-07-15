import uuid
from typing import Any

from pydantic import BaseModel, Field


class MarketplacePublishItem(BaseModel):
    item_type: str = Field(description="agent | workflow | plugin")
    title: str
    description: str
    author: str
    price_usd: float = 0.0
    version: str = "1.0.0"


class MarketplaceRegistry:
    def __init__(self):
        self.items = [
            {
                "id": "item_sql_agent",
                "item_type": "agent",
                "title": "Enterprise SQL Data Analyst Agent",
                "description": "SQL Agent with indexing hints, query optimization, and presidio PII masking.",
                "author": "Aegis AI Team",
                "rating": 4.9,
                "downloads": 1250,
                "price_usd": 0.0,
            },
            {
                "id": "item_sec_workflow",
                "item_type": "workflow",
                "title": "Automated Security Audit & Compliance Workflow",
                "description": "Cron Trigger -> SQL Security Scan -> PII Masking -> Slack Alert",
                "author": "Mastercard Security Community",
                "rating": 5.0,
                "downloads": 890,
                "price_usd": 0.0,
            },
            {
                "id": "item_vector_plugin",
                "item_type": "plugin",
                "title": "Chroma & Milvus Hybrid Search Connector",
                "description": "Extensible custom vector store plugin for ChromaDB and Milvus 2.4.",
                "author": "Open Source Community",
                "rating": 4.7,
                "downloads": 430,
                "price_usd": 0.0,
            },
        ]

    async def list_items(self, item_type: str = "") -> list[dict[str, Any]]:
        if item_type:
            return [i for i in self.items if i["item_type"] == item_type]
        return self.items

    async def publish(self, payload: MarketplacePublishItem) -> dict[str, Any]:
        new_item = {
            "id": f"item_{uuid.uuid4().hex[:8]}",
            "item_type": payload.item_type,
            "title": payload.title,
            "description": payload.description,
            "author": payload.author,
            "rating": 5.0,
            "downloads": 1,
            "price_usd": payload.price_usd,
        }
        self.items.append(new_item)
        return {"status": "PUBLISHED", "item": new_item}


marketplace_registry = MarketplaceRegistry()
