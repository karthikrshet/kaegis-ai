from typing import Any

from pydantic import BaseModel


class UsageMeterRecord(BaseModel):
    organization_id: str
    workspace_id: str
    tokens_used: int = 0
    gpu_seconds: float = 0.0
    storage_mb: float = 0.0
    seats_allocated: int = 10


class UsageCalculator:
    def calculate_cost(self, usage: UsageMeterRecord) -> dict[str, Any]:
        """Calculate token, GPU, seat, and storage costs with GST/VAT support."""
        token_cost = (usage.tokens_used / 1000) * 0.002  # $0.002 / 1k tokens
        gpu_cost = (usage.gpu_seconds / 3600) * 2.50  # $2.50 / GPU hour
        storage_cost = (usage.storage_mb / 1024) * 0.10  # $0.10 / GB
        seat_cost = usage.seats_allocated * 25.0  # $25 / seat

        subtotal = round(token_cost + gpu_cost + storage_cost + seat_cost, 2)
        tax_gst_18 = round(subtotal * 0.18, 2)
        total_due = round(subtotal + tax_gst_18, 2)

        return {
            "organization_id": usage.organization_id,
            "tokens_cost_usd": round(token_cost, 2),
            "gpu_cost_usd": round(gpu_cost, 2),
            "storage_cost_usd": round(storage_cost, 2),
            "seat_cost_usd": round(seat_cost, 2),
            "subtotal_usd": subtotal,
            "tax_gst_vat": tax_gst_18,
            "total_due_usd": total_due,
            "is_budget_exceeded": total_due > 1000.0,
        }


usage_calculator = UsageCalculator()
