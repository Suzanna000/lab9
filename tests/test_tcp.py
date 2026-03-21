from python_app.tcp_client import tcp_echo


def test_tcp_echo_roundtrip(tcp_server):
    host, port = tcp_server
    assert tcp_echo(host, port, "ping") == "ECHO: ping"
