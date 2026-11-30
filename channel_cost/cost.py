"""
Channel cost view — put every channel on one number.

Seven channels were each measured in their own place: the expo team counted
badges, the webinar tool counted registrations, the newsletter counted opens.
None of it could be compared, so budget arguments were about opinions.

Cost per meeting is the number we can all argue with.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import load, rupees  # noqa: E402


def cost_per_meeting(rows):
    out = []
    for row in rows:
        spend, meetings = float(row["spend_inr"]), int(row["meetings_booked"])
        out.append({
            "channel": row["channel"],
            "spend_inr": spend,
            "meetings": meetings,
            "cost_per_meeting_inr": spend / meetings if meetings else float("inf"),
        })
    return sorted(out, key=lambda r: r["cost_per_meeting_inr"])


def where_the_money_should_move(ranked):
    """The cheapest and dearest channel, and what moving ten percent would buy."""
    best, worst = ranked[0], ranked[-1]
    moved = worst["spend_inr"] * 0.10
    gained = moved / best["cost_per_meeting_inr"]
    lost = moved / worst["cost_per_meeting_inr"]
    return best, worst, moved, gained - lost


if __name__ == "__main__":
    ranked = cost_per_meeting(load("channels"))
    print("%-22s %14s %9s %18s" % ("channel", "spend", "meetings", "cost/meeting"))
    for row in ranked:
        print("%-22s %14s %9d %18s"
              % (row["channel"], rupees(row["spend_inr"]), row["meetings"],
                 rupees(row["cost_per_meeting_inr"])))

    best, worst, moved, net = where_the_money_should_move(ranked)
    print("\nCheapest: %s. Dearest: %s." % (best["channel"], worst["channel"]))
    print("Moving %s (a tenth of %s) into %s would be worth about %.0f extra meetings."
          % (rupees(moved), worst["channel"], best["channel"], net))
    print("\nThis is a ranking, not an instruction. The dearest channel can still be")
    print("worth keeping if it reaches buyers nothing else reaches.")
