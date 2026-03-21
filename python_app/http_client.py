"""HTTP-клиент к Go-микросервису /compute (лаб. п.1 повыш.)."""

from __future__ import annotations

import time

import httpx


def call_compute(base_url: str, n: int, *, retries: int = 3, delay: float = 0.15) -> int:
    """POST {base_url}/compute с телом {{"n": n}}, с несколькими попытками при сетевых сбоях."""
    url = base_url.rstrip("/") + "/compute"
    last: Exception | None = None
    for _ in range(retries):
        try:
            r = httpx.post(url, json={"n": n}, timeout=15.0)
            r.raise_for_status()
            return int(r.json()["result"])
        except Exception as exc:
            last = exc
            time.sleep(delay)
    assert last is not None
    raise last
