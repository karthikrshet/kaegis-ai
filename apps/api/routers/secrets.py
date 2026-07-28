from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.secrets.manager import secrets_manager

router = APIRouter(prefix="/secrets", tags=["Enterprise Secrets Management"])


@router.post("/rotate")
async def rotate_enterprise_secret(
    secret_key: str,
    new_value: str,
    current_user: User = Depends(require_permission("security.manage")),
) -> dict[str, Any]:
    """Rotate secret in HashiCorp Vault / Azure Key Vault / AWS Secrets Manager."""
    return await secrets_manager.rotate_secret(secret_key, new_value)
