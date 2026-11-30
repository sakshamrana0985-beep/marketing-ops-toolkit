"""Run the event model over a worked example and print the case."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import rupees                                  # noqa: E402
from model import assess                                   # noqa: E402

BENCHMARK = 18000  # what a meeting costs us on our cheapest working channel

EVENTS = [
    {"name": "Aero India", "stall_inr": 850000, "travel_inr": 140000,
     "staff_days": 12, "day_rate_inr": 6000,
     "footfall": 42000, "relevant_share": 0.06, "stop_rate": 0.08, "meeting_rate": 0.35},
    {"name": "Regional machinery expo", "stall_inr": 310000, "travel_inr": 45000,
     "staff_days": 6, "day_rate_inr": 6000,
     "footfall": 9000, "relevant_share": 0.03, "stop_rate": 0.05, "meeting_rate": 0.25},
]

for event in EVENTS:
    r = assess(event, BENCHMARK)
    print("\n%s" % r["event"])
    print("  cost                 %s" % rupees(r["cost_inr"]))
    print("  expected meetings    %.0f" % r["expected_meetings"])
    print("  cost per meeting     %s   (benchmark %s)"
          % (rupees(r["cost_per_meeting_inr"]), rupees(r["benchmark_inr"])))
    print("  verdict              %s" % r["verdict"].upper())
    print("  to justify it we would need %.0f meetings, which needs about %.0f"
          " people through the door at the same conversion."
          % (r["meetings_needed_to_justify"], r["footfall_needed_to_justify"]))
