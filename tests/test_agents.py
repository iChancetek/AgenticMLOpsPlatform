import pytest
from agents.sdk import Agent, Runner
from orchestrator.master import orchestrator

def test_agent_initialization():
    demo_agent = Agent("TestAgent", "Do nothing.", "gpt-4o-mini")
    assert demo_agent.name == "TestAgent"
    assert demo_agent.model == "gpt-4o-mini"

def test_orchestrator():
    assert orchestrator.name == "Master Orchestrator"
    assert len(orchestrator.tools) == 3

def test_runner():
    demo_agent = Agent("TestAgent", "Do nothing.")
    result = Runner.run(demo_agent, "Hello")
    assert result.output is not None
    assert len(result.steps) > 0
    assert result.steps[0]["progress"] == 20
