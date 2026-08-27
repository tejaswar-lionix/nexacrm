"""Authentication service with business logic."""
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.auth.jwt import create_access_token, create_refresh_token, decode_token
from app.auth.passwords import get_password_hash, verify_password
from app.auth.schemas import LoginRequest, RegisterRequest, TokenResponse
from app.core.config import settings
from app.core.exceptions import AuthenticationError, ConflictError, NotFoundError, ValidationError
from app.core.logging import get_logger
from app.users.models import User
from app.organizations.models import Organization, OrganizationMember

logger = get_logger("auth")


class AuthService:
    """Handles authentication operations."""

    async def register(self, db: AsyncSession, data: RegisterRequest) -> Dict[str, Any]:
        """Register a new user and create their organization."""
        # Check if email already exists
        existing = await db.execute(select(User).where(User.email == data.email))
        if existing.scalar_one_or_none():
            raise ConflictError(f"User with email '{data.email}' already exists")

        # Create organization
        org_id = uuid4()
        org = Organization(
            id=org_id,
            name=data.organization_name,
            slug=data.organization_name.lower().replace(" ", "-")[:50],
            is_active=True,
        )
        db.add(org)

        # Create user
        user_id = uuid4()
        user = User(
            id=user_id,
            email=data.email,
            password_hash=get_password_hash(data.password),
            full_name=data.full_name,
            role="org_admin",
            is_active=True,
            organization_id=org_id,
        )
        db.add(user)

        # Create organization membership
        member = OrganizationMember(
            id=uuid4(),
            organization_id=org_id,
            user_id=user_id,
            role="org_admin",
            is_active=True,
        )
        db.add(member)

        await db.flush()

        # Generate tokens
        claims = {"org_id": str(org_id), "role": "org_admin", "name": data.full_name}
        access_token = create_access_token(str(user_id), claims)
        refresh_token = create_refresh_token(str(user_id))

        logger.info("User registered: %s (org: %s)", data.email, data.organization_name)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            "user": {
                "id": str(user_id),
                "email": data.email,
                "full_name": data.full_name,
                "role": "org_admin",
                "organization_id": str(org_id),
                "organization_name": data.organization_name,
            },
        }

    async def login(self, db: AsyncSession, data: LoginRequest) -> Dict[str, Any]:
        """Authenticate user and return tokens."""
        result = await db.execute(select(User).where(User.email == data.email))
        user = result.scalar_one_or_none()

        if user is None or not verify_password(data.password, user.password_hash):
            raise AuthenticationError("Invalid email or password")

        if not user.is_active:
            raise AuthenticationError("User account is deactivated")

        # Update last login
        user.last_login_at = datetime.now(timezone.utc)
        await db.flush()

        claims = {"org_id": str(user.organization_id), "role": user.role, "name": user.full_name}
        access_token = create_access_token(str(user.id), claims)
        refresh_token = create_refresh_token(str(user.id))

        logger.info("User logged in: %s", data.email)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            "user": {
                "id": str(user.id),
                "email": user.email,
                "full_name": user.full_name,
                "role": user.role,
                "organization_id": str(user.organization_id),
            },
        }

    async def refresh(self, db: AsyncSession, refresh_token: str) -> Dict[str, Any]:
        """Refresh access token using a valid refresh token."""
        payload = decode_token(refresh_token)

        if payload.get("type") != "refresh":
            raise AuthenticationError("Invalid refresh token")

        user_id = payload.get("sub")
        result = await db.execute(select(User).where(User.id == UUID(user_id), User.is_active == True))
        user = result.scalar_one_or_none()

        if user is None:
            raise AuthenticationError("User not found")

        claims = {"org_id": str(user.organization_id), "role": user.role, "name": user.full_name}
        new_access_token = create_access_token(str(user.id), claims)
        new_refresh_token = create_refresh_token(str(user.id))

        return {
            "access_token": new_access_token,
            "refresh_token": new_refresh_token,
            "token_type": "bearer",
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        }

    async def change_password(self, db: AsyncSession, user: User, current_password: str, new_password: str) -> None:
        """Change user password after verifying current password."""
        if not verify_password(current_password, user.password_hash):
            raise ValidationError("Current password is incorrect")

        user.password_hash = get_password_hash(new_password)
        user.updated_at = datetime.now(timezone.utc)
        await db.flush()
        logger.info("Password changed for user: %s", user.email)

    async def get_profile(self, user: User) -> Dict[str, Any]:
        """Get current user profile."""
        return {
            "id": str(user.id),
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role,
            "organization_id": str(user.organization_id),
            "is_active": user.is_active,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "last_login_at": user.last_login_at.isoformat() if user.last_login_at else None,
        }


auth_service = AuthService()
