from __future__ import annotations

import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class SandboxResult:
    stdout: str
    stderr: str
    returncode: int


def run_subprocess(command: list[str], timeout: int | None = 30) -> SandboxResult:
    """Run a command in a controlled subprocess sandbox."""

    completed = subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return SandboxResult(
        stdout=completed.stdout,
        stderr=completed.stderr,
        returncode=completed.returncode,
    )
