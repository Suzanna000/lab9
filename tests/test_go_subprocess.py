from python_app.go_subprocess import run_go_sum_squares


def test_sum_squares_via_binary(go_binaries):
    path = go_binaries["go_binary"]
    assert run_go_sum_squares([1, 2, 3, 4, 5], path) == 55
    assert run_go_sum_squares([], path) == 0
