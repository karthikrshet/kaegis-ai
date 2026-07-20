from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.compliance.auditor import compliance_auditor

router = APIRouter(prefix="/compliance", tags=["Compliance & Automated Evidence Center"])


@router.get("/scorecard")
async def get_compliance_scorecard(
    current_user: User = Depends(require_permission("audit.read")),
) -> dict[str, Any]:
    """Get automated compliance scorecard for SOC2, GDPR, HIPAA, PCI-DSS, ISO27001, and EU AI Act."""
    return await compliance_auditor.generate_readiness_scorecard()
