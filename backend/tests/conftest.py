"""Pytest configuration and shared test fixtures."""
import pytest
import uuid
import sys
from pathlib import Path

# Add backend root to pythonpath
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir))

from app.auth.passwords import get_password_hash, verify_password
from app.auth.jwt import create_access_token, decode_token
from app.security.prompt_firewall import prompt_firewall
from app.security.pii_sanitizer import pii_sanitizer
from app.security.permissions import Permission
from app.security.rbac import has_permission, get_user_permissions
from app.core.constants import UserRole


@pytest.fixture
def mock_org_id():
    return uuid.uuid4()


@pytest.fixture
def mock_user_id():
    return uuid.uuid4()
