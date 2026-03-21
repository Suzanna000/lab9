import pytest

fastops = pytest.importorskip("fastops")


def test_sum_squares_py():
    assert fastops.sum_squares_py([1, 2, 3, 4, 5]) == 55
    assert fastops.sum_squares_py([]) == 0
