"""Test configuration for Accounts Receivable Agent."""

import pytest


@pytest.fixture
def agent_config():
    return {"name": "accounts-receivable-agent", "category": "Finance"}
