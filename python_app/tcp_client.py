"""TCP-клиент к Go-серверу (лаб. п.5)."""

from __future__ import annotations


def tcp_echo(host: str, port: int, message: str, *, timeout: float = 5.0) -> str:
    """Отправить одну строку (с \\n), прочитать ответ до \\n, вернуть без завершающего \\n."""
    import socket

    payload = (message.rstrip("\r\n") + "\n").encode()
    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.sendall(payload)
        buf = bytearray()
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            buf.extend(chunk)
            if b"\n" in buf:
                break
    line = bytes(buf).split(b"\n", 1)[0].decode()
    return line.strip()
