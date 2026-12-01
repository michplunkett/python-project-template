"""Serves as an example of how parametrized tests are written."""

import pytest


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        pytest.param(2, 2, 4, id="positive"),
        pytest.param(-2, 2, 0, id="negative-and-positive"),
        pytest.param(0, 0, 0, id="zeros"),
        pytest.param(0.1, 0.2, pytest.approx(0.3), id="floats"),
    ],
)
def test_addition(left, right, expected):
    """Serves the basis for how tests are written within this package."""
    assert left + right == expected


@pytest.mark.parametrize(
    ("left", "right"),
    [
        pytest.param(1, "1", id="int-plus-str"),
        pytest.param([1], 1, id="list-plus-int"),
    ],
)
def test_addition_rejects_mismatched_types(left, right):
    """Shows how to parametrize tests that expect an exception."""
    with pytest.raises(TypeError):
        _ = left + right
