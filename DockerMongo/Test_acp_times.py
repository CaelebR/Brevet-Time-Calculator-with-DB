"""
Nose tests for acp_times module.
"""

from acp_times import close_time, open_time
from nose.tools import assert_raises
import arrow

START_TIME = "2025-01-01T00:00"

def test_start_times_is_same_for_zero_control():

    assert open_time(0, 200, START_TIME) == arrow.get(START_TIME).isoformat()
    assert close_time(0, 200, START_TIME) == arrow.get(START_TIME).shift(hours=1).isoformat()

def test_french_rule_prevents_oddity():
    """Verify that the French variation prevents early control close times"""
    bad_close = arrow.get(START_TIME).shift(hours=10/15).isoformat()  # old rule
    good_close = close_time(10, 200, START_TIME)
    assert bad_close != good_close

def test_exact_brevet_distance_1000km():
    start = arrow.get(START_TIME)
    expected_open = start.shift(hours=33, minutes=5).isoformat()
    expected_close = start.shift(hours=75).isoformat()
    assert open_time(1000, 1000, START_TIME) == expected_open
    assert close_time(1000, 1000, START_TIME) == expected_close


def test_invalid_inputs():

    with assert_raises(ValueError):
        open_time(-10, 200, START_TIME)
    with assert_raises(ValueError):
        close_time(-10, 200, START_TIME)
    with assert_raises(ValueError):
        open_time(100, 250, START_TIME)
    with assert_raises(ValueError):
        close_time(100, 250, START_TIME)

def test_control_beyond_brevet_distance():
    """If control_dist_km > brevet_dist_km, treat it as brevet_dist_km"""
    expected_close = close_time(1000, 1000, START_TIME)
    assert close_time(1200, 1000, START_TIME) == expected_close