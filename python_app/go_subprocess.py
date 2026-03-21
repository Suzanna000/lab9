"""Вызов Go-бинаря с JSON по stdin/stdout (лаб. п.3–4)."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path


def run_go_sum_squares(numbers: list[int], binary_path: Path, *, timeout: float = 30.0) -> int:
    """Передать `numbers` в бинарь `go_binary`, вернуть поле `sum` из JSON-ответа."""
    payload = json.dumps({"numbers": numbers})
    proc = subprocess.run(
        [str(binary_path)],
        input=payload,
        text=True,
        capture_output=True,
        timeout=timeout,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"go binary exit {proc.returncode}: {proc.stderr.strip()}")
    data = json.loads(proc.stdout)
    return int(data["sum"])
