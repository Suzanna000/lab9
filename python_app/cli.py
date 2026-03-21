"""Оркестратор: режимы subprocess | tcp | http | rust. Запуск из корня репозитория:
python -m python_app.cli --mode subprocess --binary path/to/sumsquares
"""

from __future__ import annotations

import fastops
import argparse
import os
import sys
from pathlib import Path


def main() -> None:
    p = argparse.ArgumentParser(description="Лаб.9 вариант 3 — демо вызовов")
    p.add_argument(
        "--mode",
        choices=("subprocess", "tcp", "http", "rust"),
        required=True,
    )
    p.add_argument("--binary", type=Path, help="Путь к sumsquares (режим subprocess)")
    p.add_argument("--tcp-host", default="127.0.0.1")
    p.add_argument("--tcp-port", type=int, default=int(os.environ.get("TCP_PORT", "9000")))
    p.add_argument("--http-url", default=os.environ.get("GO_HTTP_URL", "http://127.0.0.1:8080"))
    args = p.parse_args()

    if args.mode == "subprocess":
        if not args.binary:
            print("Нужен --binary", file=sys.stderr)
            sys.exit(2)
        from python_app.go_subprocess import run_go_sum_squares

        print(run_go_sum_squares([1, 2, 3, 4, 5], args.binary))
    elif args.mode == "tcp":
        from python_app.tcp_client import tcp_echo

        print(tcp_echo(args.tcp_host, args.tcp_port, "ping"))
    elif args.mode == "http":
        from python_app.http_client import call_compute

        print(call_compute(args.http_url, 100))
    else:
        print(fastops.sum_squares_py([1, 2, 3, 4, 5]))


if __name__ == "__main__":
    main()
