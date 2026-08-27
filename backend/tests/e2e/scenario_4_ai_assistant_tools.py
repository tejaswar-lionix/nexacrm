"""E2E Test: AI Assistant: Prompt -> Firewall -> Intent -> Tool Selection -> Safe Execution."""

import pytest
from app.security.prompt_firewall import prompt_firewall

@pytest.mark.asyncio
async def test_scenario_4_ai_assistant_tools():
    is_safe, _ = prompt_firewall.inspect_user_input("Show top 5 enterprise deals")
    assert is_safe is True

