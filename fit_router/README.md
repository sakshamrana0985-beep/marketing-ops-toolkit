# Fit router

**The problem.** We ranked target accounts by headcount, so the biggest
companies ended up on every rep's list. The lists came back rejected, and
fairly: a mining company does not want CAD however large it is.

**The decision.** What a company buys is an industry and workload question.
Size is a weak signal and it is scored like one — industry 60%, what the
company actually does 30%, headcount 10%. Size can break a tie. It can never
outrank the wrong industry, and there is a test that pins that down.

**How it works.** Every account is scored against every product line, using
the customer profile written for that line. The best fit decides the product;
the account's region decides the rep. A second product line is named
alongside the first when it also scores well — that is not an ambiguous lead,
it is an account we can sell twice.

**Where it stops.** An account whose best score is still weak goes to a review
pile for a person to look at, not to a rep. Being called about the wrong
product costs more goodwill than not being called.

```bash
python3 fit_router/router.py
python3 -m pytest tests/test_router.py -q
```
