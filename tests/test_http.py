from python_app.http_client import call_compute


def test_compute_via_http(http_server):
    assert call_compute(http_server, 5) == 55
    assert call_compute(http_server, 0) == 0
