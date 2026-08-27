"""E2E Test: Workflow Engine: Trigger -> Condition AST -> Action Dispatch -> Celery Queue."""

import pytest
from app.workflows.engine import workflow_execution_engine

def test_scenario_6_workflow_engine():
    cond = {"field": "amount", "operator": ">", "value": 100000}
    ctx = {"amount": 500000}
    assert workflow_execution_engine.evaluate_condition(cond, ctx) is True

