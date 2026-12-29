import pytest

from warmup import first_repeat

EXAMPLES = [
    ((['C3', 'C1', 'C4', 'C1', 'C3'],), 'C1'),
    ((['C1', 'C2'],), None),
]


@pytest.mark.parametrize("args, expected", EXAMPLES)
def test_warmup_examples(args, expected):
    """Fails until the warm-up is solved. That's expected until you solve it."""
    assert first_repeat(*args) == expected
