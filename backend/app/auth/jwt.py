"""JWT token creation and verification."""
import json
import base64
import hmac
import hashlib
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Optional
from app.core.config import settings
from app.core.exceptions import AuthenticationError

try:
    import jwt as pyjwt

    def create_access_token(subject: str, claims: Optional[Dict[str, Any]] = None, expires_delta: Optional[timedelta] = None) -> str:
        expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
        payload = {"sub": str(subject), "exp": expire, "type": "access", "iat": datetime.now(timezone.utc)}
        if claims:
            payload.update(claims)
        return pyjwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    def create_refresh_token(subject: str) -> str:
        expire = datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
        payload = {"sub": str(subject), "exp": expire, "type": "refresh", "iat": datetime.now(timezone.utc)}
        return pyjwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    def decode_token(token: str) -> Dict[str, Any]:
        try:
            payload = pyjwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
            return payload
        except pyjwt.ExpiredSignatureError:
            raise AuthenticationError("Token has expired")
        except pyjwt.InvalidTokenError as e:
            raise AuthenticationError(f"Invalid token: {str(e)}")

except ImportError:
    def _b64e(data: bytes) -> str:
        return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")

    def create_access_token(subject: str, claims: Optional[Dict[str, Any]] = None, expires_delta: Optional[timedelta] = None) -> str:
        header = {"alg": "HS256", "typ": "JWT"}
        expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
        payload = {"sub": str(subject), "exp": int(expire.timestamp()), "type": "access", "iat": int(datetime.now(timezone.utc).timestamp())}
        if claims:
            payload.update(claims)
        seg1 = _b64e(json.dumps(header).encode())
        seg2 = _b64e(json.dumps(payload, default=str).encode())
        sig = _b64e(hmac.new(settings.SECRET_KEY.encode(), f"{seg1}.{seg2}".encode(), hashlib.sha256).digest())
        return f"{seg1}.{seg2}.{sig}"

    def create_refresh_token(subject: str) -> str:
        return create_access_token(subject, {"type": "refresh"}, timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS))

    def decode_token(token: str) -> Dict[str, Any]:
        parts = token.split(".")
        if len(parts) != 3:
            raise AuthenticationError("Malformed token")
        payload_bytes = base64.urlsafe_b64decode(parts[1] + "==")
        payload = json.loads(payload_bytes)
        if "exp" in payload and payload["exp"] < datetime.now(timezone.utc).timestamp():
            raise AuthenticationError("Token has expired")
        return payload
