from challenge import EVENTS, current_holder


def test_environment_ready():
    """Passes as soon as your setup works."""
    assert len(EVENTS) == 5


def test_sample_output():
    """Fails until the challenge is solved. That's expected until you solve it."""
    assert current_holder(EVENTS) == {'CHIPPER-1': 'Crew C', 'MOWER-3': 'Crew B'}
