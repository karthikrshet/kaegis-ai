import uuid
from contextvars import ContextVar

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

current_correlation_id: ContextVar[str | None] = ContextVar("current_correlation_id", default=None)
current_trace_id: ContextVar[str | None] = ContextVar("current_trace_id", default=None)


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        correlation_id = request.headers.get("X-Correlation-ID") or f"corr_{uuid.uuid4().hex[:12]}"
        trace_id = request.headers.get("X-Trace-ID") or f"trace_{uuid.uuid4().hex[:16]}"

        corr_token = current_correlation_id.set(correlation_id)
        trace_token = current_trace_id.set(trace_id)

        request.state.correlation_id = correlation_id
        request.state.trace_id = trace_id

        try:
            response = await call_next(request)
            response.headers["X-Correlation-ID"] = correlation_id
            response.headers["X-Trace-ID"] = trace_id
            return response
        finally:
            current_correlation_id.reset(corr_token)
            current_trace_id.reset(trace_token)
