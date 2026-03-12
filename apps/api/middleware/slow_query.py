import logging
import time

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

logger = logging.getLogger("aegis.slow_query")


class SlowQueryDetectionMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, slow_query_threshold_ms: float = 500.0):
        super().__init__(app)
        self.threshold = slow_query_threshold_ms

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        start_time = time.time()
        response = await call_next(request)
        elapsed_ms = (time.time() - start_time) * 1000

        if elapsed_ms > self.threshold:
            logger.warning(f"[SLOW QUERY / REQUEST DETECTED]: Path '{request.url.path}' took {round(elapsed_ms, 2)} ms (Threshold: {self.threshold} ms)")
            response.headers["X-Slow-Query-Warning"] = f"Request exceeded {self.threshold}ms"

        return response
