from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.billing.metering import UsageMeterRecord, usage_calculator
from services.billing.stripe_adapter import StripeWebhookEvent, billing_service

router = APIRouter(prefix="/billing", tags=["Enterprise Billing & Subscriptions"])


@router.post("/webhooks/stripe")
async def stripe_webhook(event: StripeWebhookEvent) -> dict[str, Any]:
    """Process incoming Stripe / Razorpay metered billing webhooks."""
    return await billing_service.process_stripe_event(event)


@router.post("/usage/calculate")
async def calculate_usage_cost(
    usage: UsageMeterRecord,
    current_user: User = Depends(require_permission("billing.read")),
) -> dict[str, Any]:
    """Calculate real-time token, GPU, seat, and storage expenditure with tax breakdowns."""
    return usage_calculator.calculate_cost(usage)


@router.get("/invoices")
async def list_enterprise_invoices(
    current_user: User = Depends(require_permission("billing.read")),
) -> dict[str, Any]:
    """List generated enterprise contracts, invoices, and spending limits."""
    return {
        "invoices": [
            {
                "invoice_id": "INV-2026-08-001",
                "amount": "$1,250.00",
                "status": "PAID",
                "date": "2026-08-01",
                "pdf_url": "https://aegis.ai/invoices/INV-2026-08-001.pdf",
            }
        ],
        "spending_limit_monthly_usd": 5000.0,
        "current_spend_usd": 1245.0,
    }
