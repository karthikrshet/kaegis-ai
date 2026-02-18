from typing import Any

from fastapi import HTTPException, status


class AegisBaseException(HTTPException):
    def __init__(
        self,
        status_code: int,
        code: str,
        message: str,
        details: dict[str, Any] | None = None,
    ):
        super().__init__(
            status_code=status_code,
            detail={
                "code": code,
                "message": message,
                "details": details or {},
            },
        )


class AuthenticationError(AegisBaseException):
    def __init__(self, message: str = "Invalid credentials or token expired"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            code="UNAUTHENTICATED",
            message=message,
        )


class PermissionDeniedError(AegisBaseException):
    def __init__(self, message: str = "You do not have permission to execute this action"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            code="PERMISSION_DENIED",
            message=message,
        )


class TenantMismatchError(AegisBaseException):
    def __init__(self, message: str = "Resource does not belong to the active workspace or organization"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            code="TENANT_MISMATCH",
            message=message,
        )


class ResourceNotFoundError(AegisBaseException):
    def __init__(self, resource_type: str, resource_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            code="NOT_FOUND",
            message=f"{resource_type} with ID '{resource_id}' was not found",
        )


class RateLimitExceededError(AegisBaseException):
    def __init__(self, message: str = "Rate limit exceeded. Please slow down."):
        super().__init__(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            code="RATE_LIMIT_EXCEEDED",
            message=message,
        )


class LLMProviderError(AegisBaseException):
    def __init__(self, provider: str, details: str):
        super().__init__(
            status_code=status.HTTP_502_BAD_GATEWAY,
            code="LLM_PROVIDER_ERROR",
            message=f"LLM Provider '{provider}' error: {details}",
        )
