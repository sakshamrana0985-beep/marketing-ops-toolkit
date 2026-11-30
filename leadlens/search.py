"""
LeadLens — the search itself, with no interface attached.

Keeping the search in its own module means the Streamlit app is only a form,
and this part can be tested and reused.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load            # noqa: E402
from match import resolve          # noqa: E402


def build_index():
    """Join contacts to accounts, resolving however the company was written."""
    accounts = load("accounts")
    canonical = [a["company"] for a in accounts]
    by_name = {a["company"]: a for a in accounts}

    rows, unmatched = [], []
    for contact in load("contacts"):
        name, confidence = resolve(contact["company_as_written"], canonical)
        if name is None:
            unmatched.append({**contact, "best_score": confidence})
            continue
        account = by_name[name]
        rows.append({
            "name": contact["name"],
            "title": contact["title"],
            "phone": contact["phone"],
            "email": contact["email"],
            "company": account["company"],
            "written_as": contact["company_as_written"],
            "industry": account["industry"],
            "city": account["city"],
            "region": account["region"],
            "last_event": contact["last_event"],
            "match_confidence": confidence,
        })
    return rows, unmatched


def search(rows, event=None, city=None, region=None):
    """Filter the index. Every argument is optional and they stack."""
    out = rows
    if event:
        out = [r for r in out if event.lower() in r["last_event"].lower()]
    if city:
        out = [r for r in out if city.lower() in r["city"].lower()]
    if region:
        out = [r for r in out if region.lower() == r["region"].lower()]
    return out


if __name__ == "__main__":
    rows, unmatched = build_index()
    query = sys.argv[1] if len(sys.argv) > 1 else "Aero India"
    hits = search(rows, event=query) or search(rows, city=query)
    print('%d contacts for "%s"\n' % (len(hits), query))
    for r in hits:
        print("  %-18s %-28s %-17s %s" % (r["name"], r["title"], r["phone"], r["company"]))
    if unmatched:
        print("\n%d rows did not match a known account and were left out:" % len(unmatched))
        for r in unmatched:
            print("  %-30s best score %.2f" % (r["company_as_written"], r["best_score"]))
