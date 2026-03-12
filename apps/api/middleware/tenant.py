from contextvars import ContextVar

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

# Context variables for thread/async safe tenant isolation access
current_org_id: ContextVar[str | None] = ContextVar("current_org_id", default=None)
current_workspace_id: ContextVar[str | None] = ContextVar("current_workspace_id", default=None)


class TenantMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # Extract headers or fallback
        org_id = request.headers.get("X-Organization-ID") or request.headers.get("x-organization-id")
        workspace_id = request.headers.get("X-Workspace-ID") or request.headers.get("x-workspace-id")

        token_org_id = getattr(request.state, "token_org_id", None)
        token_workspace_id = getattr(request.state, "token_workspace_id", None)

        effective_org_id = org_id or token_org_id or "default-org"
        effective_workspace_id = workspace_id or token_workspace_id or "default-workspace"

        org_token = current_org_id.set(effective_org_id)
        ws_token = current_workspace_id.set(effective_workspace_id)

        request.state.org_id = effective_org_id
        request.state.workspace_id = effective_workspace_id

        try:
            response = await call_next(request)
            return response
        finally:
            current_org_id.reset(org_token)
            current_workspace_id.reset(ws_token)
