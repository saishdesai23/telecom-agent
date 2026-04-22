"""Request/response logging middleware."""
import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from core.logging import get_logger

logger = get_logger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        duration = time.perf_counter() - start
        logger.info("%s %s %d %.3fs", request.method, request.url.path, response.status_code, duration)
        return response
