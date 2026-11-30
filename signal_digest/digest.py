"""
Signal digest — give each rep a reason to call on Monday morning.

A list of account names is not a reason to call. The digest only works if a
rep opens it, so it has to lead with the thing that happened, not with our
product. That makes it a product decision, not a reporting job.

In production this is an n8n workflow against a news API. Here the news is a
local CSV so the repo runs with no keys and no network.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import load  # noqa: E402

# Which headlines are worth a call, and the angle each one gives you.
# Ordered: the first match wins, so put the strongest buying signals first.
SIGNALS = [
    ("expansion", ("new plant", "expansion", "new facility", "capacity"),
     "They are adding capacity, which means new design and validation work."),
    ("funding", ("raises", "funding", "investment", "ipo"),
     "Fresh money usually means budget conversations are open."),
    ("hiring", ("hiring", "recruit", "headcount", "new team"),
     "A growing engineering team is a seat count conversation."),
    ("product", ("launches", "unveils", "new product", "prototype"),
     "A launch means the design cycle just finished and the next one starts."),
    ("leadership", ("appoints", "new cto", "new head", "promoted"),
     "A new decision maker has not inherited anyone's preferences yet."),
]

REGION_OWNER = {"North": "Arnim", "East": "Arnim", "West": "Aniket", "South": "Abhay"}


def classify(headline):
    """Return the signal type and why it is worth a call, or None."""
    low = headline.lower()
    for name, triggers, why in SIGNALS:
        if any(trigger in low for trigger in triggers):
            return name, why
    return None


def opening_line(headline, why):
    """A first line the rep can send with at most a tweak.

    Quoting the headline rather than rewriting it round the company name
    keeps this honest: the rep can see exactly what we are referring to,
    and nothing is paraphrased into something the article did not say.
    """
    return 'Saw this: "%s". %s Worth a short call this week?' % (headline.rstrip("."), why)


def build(news, accounts):
    """Group the worth-calling items by the rep who owns that region."""
    by_account = {a["account_id"]: a for a in accounts}
    digests = {}
    for item in news:
        account = by_account.get(item["account_id"])
        if not account:
            continue
        hit = classify(item["headline"])
        if not hit:
            continue                      # no signal is not a filler item
        signal, why = hit
        rep = REGION_OWNER.get(account["region"], "unassigned")
        digests.setdefault(rep, []).append({
            "company": account["company"],
            "region": account["region"],
            "signal": signal,
            "headline": item["headline"],
            "why": why,
            "opening_line": opening_line(item["headline"], why),
        })
    return digests


if __name__ == "__main__":
    digests = build(load("news"), load("accounts"))
    for rep in sorted(digests):
        print("\n######## Monday digest for %s ########" % rep)
        for row in digests[rep]:
            print("\n  %s  [%s]" % (row["company"], row["signal"]))
            print("  %s" % row["headline"])
            print("  Why it matters: %s" % row["why"])
            print("  Opening line:   %s" % row["opening_line"])
