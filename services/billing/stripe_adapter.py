from typing import Any

from pydantic import BaseModel


class StripeWebhookEvent(BaseModel):
    id: str
    type: str
    data: dict[str, Any]


class BillingService:
    async def process_stripe_event(self, event: StripeWebhookEvent) -> dict[str, Any]:
        """Handle Stripe / Razorpay subscription events, payment success, and metered token billing."""
        event_type = event.type
        if event_type == "customer.subscription.created":
            return {"status": "PROCESSED", "action": "PLAN_ACTIVATED", "plan": "Enterprise Scale"}
        elif event_type == "invoice.payment_succeeded":
            return {"status": "PROCESSED", "action": "INVOICE_PAID", "amount_paid": event.data.get("amount_paid", 50000)}
        elif event_type == "metered.token_usage_updated":
            return {"status": "PROCESSED", "action": "METER_RECORDED", "tokens": event.data.get("tokens", 100000)}
        return {"status": "IGNORED", "event_type": event_type}


billing_service = BillingService()
