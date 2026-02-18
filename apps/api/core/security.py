import base64
import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from typing import Any

import jwt
from cryptography.fernet import Fernet
from passlib.context import CryptContext

from apps.api.core.config import settings

# Password context supporting Argon2id & bcrypt
pwd_context = CryptContext(
    schemes=["argon2", "bcrypt"],
    default="argon2",
    deprecated="auto",
)


def hash_password(password: str) -> str:
    """Hash a raw password using Argon2id."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a raw password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(
    subject: str,
    org_id: str,
    workspace_id: str,
    roles: list[str],
    expires_delta: timedelta | None = None,
) -> str:
    """Generate a signed JWT Access Token with tenant context & roles."""
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode: dict[str, Any] = {
        "sub": subject,
        "org_id": org_id,
        "workspace_id": workspace_id,
        "roles": roles,
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "access",
    }
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_token(token: str) -> dict[str, Any]:
    """Decode and validate a JWT Token."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except jwt.PyJWTError as e:
        raise ValueError(f"Invalid or expired token: {e!s}")


def generate_api_key(prefix: str = "aegis_live_") -> tuple[str, str]:
    """Generate a raw API key and its SHA-256 hash for database storage."""
    raw_secret = secrets.token_urlsafe(32)
    api_key = f"{prefix}{raw_secret}"
    hashed_key = hashlib.sha256(api_key.encode("utf-8")).hexdigest()
    return api_key, hashed_key


def hash_api_key(api_key: str) -> str:
    """Hash an API key with SHA-256."""
    return hashlib.sha256(api_key.encode("utf-8")).hexdigest()


def encrypt_secret(secret_text: str) -> str:
    """Encrypt sensitive string (e.g. integrations API keys) using AES-256 (Fernet)."""
    key = base64.urlsafe_b64encode(settings.SECRET_KEY[:32].encode("utf-8").ljust(32, b"="))
    f = Fernet(key)
    return f.encrypt(secret_text.encode("utf-8")).decode("utf-8")


def decrypt_secret(encrypted_text: str) -> str:
    """Decrypt sensitive string using AES-256 (Fernet)."""
    key = base64.urlsafe_b64encode(settings.SECRET_KEY[:32].encode("utf-8").ljust(32, b"="))
    f = Fernet(key)
    return f.decrypt(encrypted_text.encode("utf-8")).decode("utf-8")
