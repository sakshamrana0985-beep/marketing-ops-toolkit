"""
Content planner — plan a month of posts in one sitting.

Sixteen posts a month across eight product lines is sixteen small decisions,
and deciding what to post takes longer than writing it. The fix is not a
generator. It is a rule: the events we have already paid for should lead the
calendar, and everything else fills in evenly so no product line goes dark.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import load, split  # noqa: E402

# Rotating so the feed does not become eight versions of the same post.
FORMATS = ["Customer problem", "How it works", "Short demo clip", "Result from a project"]

ANGLE_BEFORE_EVENT = "Warm up %s: what we will show on the stand."
ANGLE_AFTER_EVENT = "Follow up from %s: the question we were asked most."
ANGLE_EVERGREEN = "%s: the problem it solves, in one post."


def plan_month(month, products, events, posts_per_week=4):
    """Return a list of slots for one month. Events first, then even cover."""
    slots_total = posts_per_week * 4
    this_month = [e for e in events if int(e["month"]) == month]
    next_month = [e for e in events if int(e["month"]) == (month % 12) + 1]
    by_id = {p["product_id"]: p["product_line"] for p in products}

    plan = []

    # 1. anything we are exhibiting at next month gets warmed up now
    for event in next_month:
        for pid in split(event["relevant_products"])[:2]:
            plan.append({"product_line": by_id[pid], "driver": "event",
                         "angle": ANGLE_BEFORE_EVENT % event["event"]})

    # 2. anything we exhibited at this month gets followed up
    for event in this_month:
        for pid in split(event["relevant_products"])[:1]:
            plan.append({"product_line": by_id[pid], "driver": "event",
                         "angle": ANGLE_AFTER_EVENT % event["event"]})

    # 3. fill the rest with the product lines that got the least cover above,
    #    so nothing goes a whole month without a post
    counts = {line: 0 for line in by_id.values()}
    for slot in plan:
        counts[slot["product_line"]] += 1
    while len(plan) < slots_total:
        quietest = min(counts, key=lambda line: counts[line])
        plan.append({"product_line": quietest, "driver": "even cover",
                     "angle": ANGLE_EVERGREEN % quietest})
        counts[quietest] += 1

    plan = plan[:slots_total]
    for index, slot in enumerate(plan):
        slot["week"] = index // posts_per_week + 1
        slot["format"] = FORMATS[index % len(FORMATS)]
    return plan


if __name__ == "__main__":
    MONTH = 1
    plan = plan_month(MONTH, load("products"), load("events"))
    print("Month %d plan, %d posts\n" % (MONTH, len(plan)))
    print("%-5s %-22s %-22s %-11s %s" % ("week", "product line", "format", "driver", "angle"))
    for slot in plan:
        print("%-5d %-22s %-22s %-11s %s"
              % (slot["week"], slot["product_line"], slot["format"],
                 slot["driver"], slot["angle"]))
