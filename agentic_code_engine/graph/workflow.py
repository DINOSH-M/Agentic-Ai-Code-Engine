from __future__ import annotations

from langgraph.graph import END, StateGraph

from agentic_code_engine.agents.specialist import SpecialistAgent
from agentic_code_engine.agents.supervisor import SupervisorAgent
from agentic_code_engine.graph.state import ACEState


def _supervise(state: ACEState) -> ACEState:
    supervisor = SupervisorAgent()
    task = state.get("task", "")
    return {"task": task, "routed_to": supervisor.route(task)}


def _execute(state: ACEState) -> ACEState:
    worker = SpecialistAgent(name="worker")
    task = state.get("task", "")
    return {"result": worker.execute(task)}


def build_graph():
    """Build the minimal ACE LangGraph workflow."""

    graph = StateGraph(ACEState)
    graph.add_node("supervisor", _supervise)
    graph.add_node("worker", _execute)
    graph.set_entry_point("supervisor")
    graph.add_edge("supervisor", "worker")
    graph.add_edge("worker", END)
    return graph.compile()
