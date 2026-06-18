from __future__ import annotations

import typer

from agentic_code_engine.graph.workflow import build_graph


app = typer.Typer(add_completion=False)


@app.command()
def run(task: str = "optimize the ACE scaffold") -> None:
    compiled = build_graph()
    print("ACE graph compiled successfully.")
    print(f"Task: {task}")
    print(f"Graph: {compiled}")


if __name__ == "__main__":
    app()
