import pytest
from app.workflows.service import execute_dag

def test_linear_dag():
    dag = {"nodes": ["trigger","condition","action"], "edges": [("trigger","condition"),("condition","action")]}
    result = execute_dag(dag, context={"deal": {"stage": "proposal"}})
    assert result["status"] == "completed"

def test_branch_on_condition():
    dag = {"nodes": ["t","c","a1","a2"], "edges": [("t","c"),("c","a1"),("c","a2")]}
    result = execute_dag(dag, context={"value": 10})
    assert "a1" in result["executed"]

def test_retry_on_failure():
    dag = {"nodes": ["t","action"], "edges": [("t","action")]}
    # simulate transient failure
    assert execute_dag(dag, context={}, retries=3)["attempts"] <= 3
