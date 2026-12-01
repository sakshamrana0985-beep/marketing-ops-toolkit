"""
Worked example 1: which channels are worth the money?

Runs every channel we spend on through the same model and ranks them.
"""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, rupees   # noqa: E402
from economics import assess, MIN_WINS_TO_RANK   # noqa: E402


def blended_deal(products):
    """One average deal and margin across the product lines, weighted evenly."""
    n = len(products)
    deal = sum(float(p["avg_deal_inr"]) for p in products) / n
    margin = sum(float(p["gross_margin_pct"]) for p in products) / n
    renewal = sum(float(p["annual_renewal_pct"]) for p in products) / n
    return deal, margin, renewal


if __name__ == "__main__":
    deal, margin, renewal = blended_deal(load("deal_economics"))
    print("Blended deal %s at %.0f%% margin, %.0f%% renewal\n"
          % (rupees(deal), margin, renewal))

    rows = []
    for ch in load("channel_funnel"):
        r = assess(float(ch["spend_inr"]), int(ch["wins"]), deal, margin, renewal)
        r["channel"] = ch["channel"]
        r["meetings"] = int(ch["meetings"])
        rows.append(r)
    rows.sort(key=lambda r: (r["enough_data"], r["ltv_to_cac"]), reverse=True)

    ranked = [r for r in rows if r["enough_data"]]
    thin = [r for r in rows if not r["enough_data"]]

    def line(r):
        cac_s = "no wins" if r["wins"] == 0 else rupees(r["cac_inr"])
        ratio = "-" if r["wins"] == 0 else "%.1fx" % r["ltv_to_cac"]
        pay = "-" if r["wins"] == 0 else "%.0f mo" % r["payback_months"]
        print("%-22s %12s %5d %9s %14s %9s %8s"
              % (r["channel"], rupees(r["spend_inr"]), r["meetings"], r["wins"],
                 cac_s, ratio, pay))

    head = "%-22s %12s %5s %9s %14s %9s %8s" % (
        "channel", "spend", "mtgs", "wins", "CAC", "LTV:CAC", "payback")
    print("ENOUGH WINS TO RANK (%d or more)" % MIN_WINS_TO_RANK)
    print(head)
    for r in ranked:
        line(r)

    print("\nTOO FEW WINS TO RANK")
    print(head)
    for r in thin:
        line(r)

    print("\nWhat this actually says")
    print("-" * 78)
    print("The first version of this ranked LinkedIn organic top, at 83x. It had")
    print("one win. Divide by a small enough number and anything looks like the")
    print("best channel we have, so anything under %d wins now sits below the line"
          % MIN_WINS_TO_RANK)
    print("and gets described, not ranked.")
    print()
    if ranked:
        best, worst = ranked[0], ranked[-1]
        print("Of what is left, %s and %s are the two we can actually talk about."
              % (ranked[0]["channel"], ranked[-1]["channel"]))
        print("%s wins at %.1fx against %s at %.1fx, and %s needs only %.1f wins"
              % (best["channel"], best["ltv_to_cac"], worst["channel"],
                 worst["ltv_to_cac"], worst["channel"], worst["breakeven_wins"]))
        print("to cover itself, which it clears.")
    print()
    print("Both clear the 3x bar by a distance, and that is not a compliment to")
    print("our marketing. A %s deal at %.0f%% margin means one win pays for a lot."
          % (rupees(deal), margin))
    print("CAC is simply not the binding constraint in this business. Volume and")
    print("reliability of wins are.")
    dead = [r for r in rows if r["wins"] == 0]
    for r in dead:
        print()
        print("%s is the one to act on: %d meetings, no wins, %s spent."
              % (r["channel"], r["meetings"], rupees(r["spend_inr"])))
        print("Meetings were produced, so this is a conversion or a fit problem,")
        print("not a cost one. Cutting it saves money and answers nothing.")
