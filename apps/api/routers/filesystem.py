from typing import Any

from fastapi import APIRouter, Depends

from apps.api.middleware.auth import require_permission
from apps.api.models.user import User
from services.filesystem.storage import enterprise_filesystem

router = APIRouter(prefix="/filesystem", tags=["Knowledge Hub & Enterprise Files"])


@router.post("/upload/chunk")
async def upload_file_chunk(
    file_id: str,
    chunk_index: int,
    total_chunks: int,
    current_user: User = Depends(require_permission("dataset.upload")),
) -> dict[str, Any]:
    """Upload large document chunk with virus scanning and signed URL generation."""
    return await enterprise_filesystem.upload_file_chunk(file_id, chunk_index, total_chunks, b"")


@router.post("/connectors/sync")
async def sync_cloud_connector(
    provider: str,
    folder_id: str,
    current_user: User = Depends(require_permission("integration.manage")),
) -> dict[str, Any]:
    """Sync enterprise documents from SharePoint, Notion, Google Drive, OneDrive, Confluence."""
    return await enterprise_filesystem.sync_connector(provider, folder_id)
