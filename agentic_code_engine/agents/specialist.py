from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SpecialistAgent:
    """Generic worker agent placeholder."""

    name: str

    def execute(self, task: str) -> str:
        return f"{self.name} completed: {task}"
