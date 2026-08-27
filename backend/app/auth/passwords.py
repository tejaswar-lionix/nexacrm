"""Password hashing and verification."""
import hashlib
import hmac

try:
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["argon2", "bcrypt"], deprecated="auto")

    def verify_password(plain_password: str, hashed_password: str) -> bool:
        try:
            return pwd_context.verify(plain_password, hashed_password)
        except Exception:
            return hmac.compare_digest(_sha256_hash(plain_password), hashed_password)

    def get_password_hash(password: str) -> str:
        try:
            return pwd_context.hash(password)
        except Exception:
            return _sha256_hash(password)
except ImportError:
    def _sha256_hash(password: str) -> str:
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return hmac.compare_digest(_sha256_hash(plain_password), hashed_password)

    def get_password_hash(password: str) -> str:
        return _sha256_hash(password)


def _sha256_hash(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()
