"""
Fit router — decide which product line a company is a lead for.

The decision this replaces: we used to rank accounts by headcount, so the
biggest companies went to every rep. The lists came back rejected, because a
mining company does not want CAD however large it is.

What a company buys is an industry and workload question, not a size question.
Size is kept as a weak signal only, worth a fraction of the score.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import load, split  # noqa: E402

INDUSTRY_WEIGHT = 0.60   # does this industry buy this product at all
KEYWORD_WEIGHT = 0.30    # does what they actually do match the workload
SIZE_WEIGHT = 0.10       # size only breaks ties
REVIEW_BELOW = 0.45      # under this, a person looks at it instead of a rep


def score(account, product):
    """Return 0..1 for how well one account fits one product line."""
    industry_hit = account["industry"] in split(product["buys_industries"])

    text = (account["description"] + " " + account["industry"]).lower()
    words = split(product["keywords"])
    keyword_hits = sum(1 for word in words if word.lower() in text)
    keyword_part = keyword_hits / len(words) if words else 0.0

    employees = int(account["employees"])
    low, high = int(product["size_min"]), int(product["size_max"])
    size_part = 1.0 if low <= employees <= high else 0.0

    return (INDUSTRY_WEIGHT * (1.0 if industry_hit else 0.0)
            + KEYWORD_WEIGHT * keyword_part
            + SIZE_WEIGHT * size_part)


def best_fit(account, products):
    """Pick the product line this account fits best, and say how sure we are."""
    ranked = sorted(products, key=lambda p: score(account, p), reverse=True)
    top, second = ranked[0], ranked[1]
    top_score, second_score = score(account, top), score(account, second)

    # A company that scores well on two product lines is not an ambiguous
    # lead. It is an account we can sell twice, so it goes to the rep with
    # both named. Only a weak best score means nobody should be called yet.
    return {
        "account_id": account["account_id"],
        "company": account["company"],
        "region": account["region"],
        "product_line": top["product_line"],
        "score": round(top_score, 3),
        "also_fits": second["product_line"] if second_score >= REVIEW_BELOW else None,
        "needs_review": top_score < REVIEW_BELOW,
    }


def route(accounts, products):
    """Split every account into per region lists, plus one review pile."""
    regions, review = {}, []
    for account in accounts:
        row = best_fit(account, products)
        if row["needs_review"]:
            review.append(row)
        else:
            regions.setdefault(row["region"], []).append(row)
    for rows in regions.values():
        rows.sort(key=lambda r: r["score"], reverse=True)
    return regions, review


if __name__ == "__main__":
    accounts, products = load("accounts"), load("products")
    regions, review = route(accounts, products)
    for region in sorted(regions):
        print("\n== " + region + " ==")
        for row in regions[region]:
            extra = ("  + " + row["also_fits"]) if row["also_fits"] else ""
            print("  %-32s %-22s %.2f%s"
                  % (row["company"], row["product_line"], row["score"], extra))
    print("\n== needs a person to look (%d) ==" % len(review))
    for row in review:
        print("  %-32s best guess %-22s %.2f" % (row["company"], row["product_line"], row["score"]))
