"""
Event go / no-go — is this expo worth the money?

A hall full of the wrong people costs the same as a hall full of the right
ones, so the question is never "is this a big event". It is "what does a
meeting cost us here, and is that better than the other things we could do
with the same money".

The model returns the cost per meeting, a verdict against the benchmark, and
the one input that would have to change for the answer to flip.
"""


def expected_meetings(footfall, relevant_share, stop_rate, meeting_rate):
    """How many real meetings we should expect, not how many badges get scanned."""
    return footfall * relevant_share * stop_rate * meeting_rate


def total_cost(stall_inr, travel_inr, staff_days, day_rate_inr):
    return stall_inr + travel_inr + staff_days * day_rate_inr


def assess(event, benchmark_cost_per_meeting):
    """Return the numbers and the verdict for one event."""
    meetings = expected_meetings(event["footfall"], event["relevant_share"],
                                 event["stop_rate"], event["meeting_rate"])
    cost = total_cost(event["stall_inr"], event["travel_inr"],
                      event["staff_days"], event["day_rate_inr"])
    cpm = cost / meetings if meetings else float("inf")

    # the one number that would flip it: how many meetings we would need at
    # this cost to hit the benchmark, and what that implies about footfall
    meetings_needed = cost / benchmark_cost_per_meeting
    footfall_needed = (meetings_needed / (event["relevant_share"] * event["stop_rate"]
                                          * event["meeting_rate"])) if meetings else 0

    return {
        "event": event["name"],
        "cost_inr": cost,
        "expected_meetings": meetings,
        "cost_per_meeting_inr": cpm,
        "benchmark_inr": benchmark_cost_per_meeting,
        "verdict": "go" if cpm <= benchmark_cost_per_meeting else "no-go",
        "meetings_needed_to_justify": meetings_needed,
        "footfall_needed_to_justify": footfall_needed,
    }
