from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.data_governance.catalog import data_catalog

router = APIRouter(prefix="/governance/data", tags=["Data Governance & Lineage"])


@router.get("/lineage/{dataset_id}")
async def get_data_lineage(
    dataset_id: str,
    current_user: User = Depends(require_permission("audit.read")),
) -> dict[str, Any]:
    """Get automated data lineage DAG for dataset transformation and compliance auditing."""
    return await data_catalog.get_lineage_graph(dataset_id)
