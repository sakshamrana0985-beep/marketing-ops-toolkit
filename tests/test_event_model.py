"""The event model decides real money, so the arithmetic is pinned down."""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "event_go_no_go"))
from model import expected_meetings, total_cost, assess  # noqa: E402

EVENT = {"name": "Test Expo", "stall_inr": 500000, "travel_inr": 100000,
         "staff_days": 10, "day_rate_inr": 5000,
         "footfall": 10000, "relevant_share": 0.10, "stop_rate": 0.10, "meeting_rate": 0.50}


def test_cost_adds_up_the_staff_time_not_just_the_stall():
    assert total_cost(500000, 100000, 10, 5000) == 650000


def test_meetings_are_the_product_of_every_drop_off():
    assert expected_meetings(10000, 0.10, 0.10, 0.50) == 50


def test_cost_per_meeting_and_verdict():
    r = assess(EVENT, benchmark_cost_per_meeting=20000)
    assert r["expected_meetings"] == 50
    assert r["cost_per_meeting_inr"] == 13000
    assert r["verdict"] == "go"


def test_the_same_event_fails_against_a_tighter_benchmark():
    assert assess(EVENT, benchmark_cost_per_meeting=10000)["verdict"] == "no-go"


def test_the_flip_number_is_the_one_that_would_change_the_answer():
    r = assess(EVENT, benchmark_cost_per_meeting=10000)
    # at 650,000 we would need 65 meetings to hit 10,000 each
    assert r["meetings_needed_to_justify"] == 65
    # the conversion rates multiply out to 0.005, which binary floats cannot
    # hold exactly, so compare within a person rather than to the last decimal
    assert abs(r["footfall_needed_to_justify"] - 13000) < 1
