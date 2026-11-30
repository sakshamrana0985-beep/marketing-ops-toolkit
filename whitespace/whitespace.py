"""
White space — which existing customer to talk to about which other product.

Every customer already buys one thing and does not know about the other seven.
Nobody had a steady way of spotting that, so it only came up by accident.

Two outputs, because they are two different conversations:
  1. gaps     - a product this customer would plausibly buy and does not own
  2. stale    - an account nobody has spoken to in months, whatever they own
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import load, rupees  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fit_router"))
from router import score  # noqa: E402

STALE_DAYS = 180
GAP_THRESHOLD = 0.60   # only suggest a product we would actually back


def gaps(accounts, products, install_base):
    owned = {}
    for row in install_base:
        owned.setdefault(row["account_id"], set()).add(row["product_id"])

    out = []
    for account in accounts:
        has = owned.get(account["account_id"], set())
        if not has:
            continue                     # not a customer yet, that is the router's job
        for product in products:
            if product["product_id"] in has:
                continue
            fit = score(account, product)
            if fit >= GAP_THRESHOLD:
                out.append({
                    "company": account["company"],
                    "region": account["region"],
                    "already_owns": len(has),
                    "suggest": product["product_line"],
                    "fit": round(fit, 2),
                    "account_value_inr": float(account["annual_value_inr"]),
                })
    # worth most first: a strong fit at a big account beats a perfect fit at a small one
    out.sort(key=lambda r: r["fit"] * r["account_value_inr"], reverse=True)
    return out


def stale(accounts, install_base, days=STALE_DAYS):
    by_id = {a["account_id"]: a for a in accounts}
    seen = {}
    for row in install_base:
        last = int(row["last_touch_days"])
        if last >= days:
            current = seen.get(row["account_id"])
            if current is None or last > current:
                seen[row["account_id"]] = last
    return sorted(
        ({"company": by_id[aid]["company"], "region": by_id[aid]["region"],
          "days_since_touch": d} for aid, d in seen.items()),
        key=lambda r: r["days_since_touch"], reverse=True)


if __name__ == "__main__":
    accounts, products, base = load("accounts"), load("products"), load("install_base")

    print("== Cross sell, best first ==")
    print("%-32s %-8s %-22s %5s %14s" % ("company", "region", "suggest", "fit", "acct value"))
    for row in gaps(accounts, products, base)[:12]:
        print("%-32s %-8s %-22s %5.2f %14s"
              % (row["company"], row["region"], row["suggest"], row["fit"],
                 rupees(row["account_value_inr"])))

    print("\n== Not spoken to in %d days ==" % STALE_DAYS)
    for row in stale(accounts, base):
        print("%-32s %-8s %d days" % (row["company"], row["region"], row["days_since_touch"]))
