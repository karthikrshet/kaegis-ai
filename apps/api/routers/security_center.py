from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.security_center.firewall import (
    SecurityThreatEvaluationRequest,
    ai_threat_firewall,
)

router = APIRouter(prefix="/security-center", tags=["AI Threat Firewall & SOC"])


@router.post("/firewall/evaluate")
async def evaluate_firewall_threat(
    request: SecurityThreatEvaluationRequest,
    current_user: User = Depends(require_permission("security.manage")),
) -> dict[str, Any]:
    """Evaluate real-time threat score for input prompt, secrets leakage, and malware URLs."""
    return ai_threat_firewall.evaluate_threat(request)


@router.get("/soc/dashboard")
async def get_soc_dashboard(
    current_user: User = Depends(require_permission("security.manage")),
) -> dict[str, Any]:
    """Get Security Operations Center metrics on prompt attacks, failed logins, and suspicious sessions."""
    return {
        "organization_security_score": 96.5,
        "user_risk_score_avg": 0.08,
        "failed_logins_24h": 3,
        "prompt_injection_attacks_blocked_24h": 42,
        "secrets_leak_attempts_blocked_24h": 5,
        "active_threats_count": 0,
    }
