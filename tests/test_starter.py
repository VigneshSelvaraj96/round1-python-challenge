from challenge import EVENTS, latest_stage


def test_environment_ready():
    """Passes as soon as your setup works."""
    assert len(EVENTS) == 5


def test_sample_output():
    """Fails until the challenge is solved. That's expected until you solve it."""
    assert latest_stage(EVENTS) == {'L-501': 'quoted', 'L-502': 'new'}
