from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SupervisorAgent:
    """Coordinates task routing across specialist agents."""

    name: str = "supervisor"

    def route(self, task: str) -> str:
        return f"Supervisor routing task: {task}"
