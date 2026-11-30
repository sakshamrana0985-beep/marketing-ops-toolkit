# White space

**The problem.** Every customer already buys one of our eight product lines
and does not know about the other seven. There was no steady way of spotting
that, so it only came up by accident.

**The decision.** Two different conversations, so two different lists. A
customer who would plausibly buy something else is a cross-sell call. A
customer nobody has spoken to in six months is a relationship problem, and
mixing the two buries the second one.

**How it works.** It reuses the fit router's scoring — the same customer
profile per product line — and applies it only to products an account does
not already own. Results are ranked by fit weighted by what the account is
worth, because a strong fit at a large account is worth more of a rep's week
than a perfect fit at a small one.

**Where it stops.** It only suggests a product it would genuinely back, and it
does not rank the stale list at all beyond how long it has been. Those calls
need a person who knows the history.

```bash
python3 whitespace/whitespace.py
```
