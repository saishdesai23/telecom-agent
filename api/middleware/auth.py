"""JWT bearer token middleware."""
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path in ("/health",):
            return await call_next(request)
        token = request.headers.get("Authorization", "")
        if not token.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Missing or invalid token")
        # TODO: validate JWT
        return await call_next(request)
