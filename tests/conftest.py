"""Фикстуры: сборка Go-бинарей, поднятие TCP/HTTP серверов."""

from __future__ import annotations

import os
import platform
import shutil
import socket
import subprocess
import time
from collections.abc import Generator
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _exe_suffix() -> str:
    return ".exe" if platform.system() == "Windows" else ""


@pytest.fixture(scope="session")
def go_binaries(tmp_path_factory: pytest.TempPathFactory) -> dict[str, Path]:
    if shutil.which("go") is None:
        pytest.skip("Go SDK не найден в PATH — установите Go для интеграционных тестов")
    tmp = tmp_path_factory.mktemp("go_bin")
    suf = _exe_suffix()
    targets = [
        ("go_binary", "sumsquares"),
        ("go_tcp", "tcpserver"),
        ("go_service", "httpservice"),
    ]
    out: dict[str, Path] = {}
    for subdir, name in targets:
        path = tmp / f"{name}{suf}"
        r = subprocess.run(
            ["go", "build", "-o", str(path), "."],
            cwd=ROOT / subdir,
            capture_output=True,
            text=True,
        )
        if r.returncode != 0:
            pytest.skip(f"go build {subdir} failed: {r.stderr or r.stdout}")
        out[subdir] = path
    return out


def _wait_tcp(host: str, port: int, timeout: float = 8.0) -> None:
    deadline = time.time() + timeout
    last: OSError | None = None
    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=0.4):
                return
        except OSError as e:
            last = e
            time.sleep(0.05)
    raise RuntimeError(f"tcp {host}:{port} not ready: {last}")


def _wait_http(url: str, timeout: float = 10.0) -> None:
    import httpx

    deadline = time.time() + timeout
    last: Exception | None = None
    while time.time() < deadline:
        try:
            r = httpx.get(url, timeout=1.0)
            if r.status_code == 200:
                return
        except Exception as e:
            last = e
            time.sleep(0.08)
    raise RuntimeError(f"http {url} not ready: {last}")


@pytest.fixture
def tcp_server(go_binaries: dict[str, Path]) -> Generator[tuple[str, int], None, None]:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    env = os.environ.copy()
    env["TCP_PORT"] = str(port)
    env["TCP_HOST"] = "127.0.0.1"
    proc = subprocess.Popen(
        [str(go_binaries["go_tcp"])],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        _wait_tcp("127.0.0.1", port)
        yield "127.0.0.1", port
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


@pytest.fixture
def http_server(go_binaries: dict[str, Path]) -> Generator[str, None, None]:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    env = os.environ.copy()
    env["HTTP_PORT"] = str(port)
    proc = subprocess.Popen(
        [str(go_binaries["go_service"])],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    base = f"http://127.0.0.1:{port}"
    try:
        _wait_http(base + "/health")
        yield base
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
