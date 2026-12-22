import pytest

from warmup import shift_pair

EXAMPLES = [
    (([45, 90, 30, 120], 150), (2, 3)),
    (([60, 60, 15], 120), (0, 1)),
]


@pytest.mark.parametrize("args, expected", EXAMPLES)
def test_warmup_examples(args, expected):
    """Fails until the warm-up is solved. That's expected until you solve it."""
    assert shift_pair(*args) == expected
