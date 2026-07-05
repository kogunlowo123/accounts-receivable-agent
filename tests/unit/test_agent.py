"""Accounts Receivable Agent - Unit Tests."""

import pytest
from src.agent.tools import AgentTools


@pytest.mark.asyncio
async def test_track_receivables():
    """Test Track outstanding customer receivables and aging."""
    tools = AgentTools()
    result = await tools.track_receivables(customer_id="test", period="test")
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_automate_collections():
    """Test Trigger automated collection workflow for overdue invoices."""
    tools = AgentTools()
    result = await tools.automate_collections(invoice_id="test", days_overdue=1)
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_predict_payment_delay():
    """Test Predict likelihood and duration of payment delay."""
    tools = AgentTools()
    result = await tools.predict_payment_delay(invoice_id="test", customer_history="test")
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_send_dunning():
    """Test Send dunning notice at appropriate escalation level."""
    tools = AgentTools()
    result = await tools.send_dunning(customer_id="test", escalation_level=1)
    assert result is not None
    assert "status" in result or "tool" in result


@pytest.mark.asyncio
async def test_agent_initialization():
    """Test that the agent initializes correctly."""
    from src.agent.accounts_receivable_agent_agent import AccountsReceivableAgentAgent
    agent = AccountsReceivableAgentAgent()
    assert agent.agent_id is not None
    assert agent._system_prompt is not None
    assert len(agent._tool_dispatch) > 0
