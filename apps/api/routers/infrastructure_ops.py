from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.infrastructure.ops import infra_ops_service

router = APIRouter(prefix="/infrastructure", tags=["Infrastructure Ops & Kubernetes Telemetry"])


@router.get("/telemetry")
async def get_infrastructure_telemetry(
    current_user: User = Depends(require_permission("audit.read")),
) -> dict[str, Any]:
    """Get Kubernetes cluster health, Pod status, Helm releases, and GPU/CPU utilization metrics."""
    return await infra_ops_service.get_cluster_telemetry()
