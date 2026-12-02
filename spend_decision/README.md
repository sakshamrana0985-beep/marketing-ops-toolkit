# Spend decision

**The problem.** Every argument about money I have sat in turned on three
numbers, and usually none of the three were on the table: what one customer
costs us through this route, how long until we earn that back, and what the
customer is worth while they stay. Without them, budget goes to whoever
argues hardest.

**The decision.** Use gross profit, never deal value. We resell other
companies' software, so a 42 lakh deal is not 42 lakh of ours — margin is
roughly a quarter to a third. Deal value flatters every calculation and
decides nothing. Everything in `economics.py` works on what we keep.

**How it works.** `economics.py` holds the arithmetic: CAC, payback, lifetime
value, breakeven. `channel.py` runs every channel we spend on through it and
ranks them.

## Three judgement calls worth more than the formulas

**Lifetime value is capped at five years.** An 88% renewal rate implies an
eight year customer. I cannot defend an eight year forecast, so the cap makes
the number smaller and the argument stronger.

**A channel with fewer than three wins is not ranked.** The first version of
this put LinkedIn organic top at 83x. It had one win. Divide by a small enough
number and anything looks like the best channel we have. Thin channels now sit
below the line and get described rather than ranked.

**CAC turned out to be the wrong thing to argue about.** At a 31 lakh average
deal, one win covers a lot of spend, so almost everything clears the 3x bar.
That is arithmetic, not good marketing. The binding constraint in this
business is whether a channel produces wins at all, and how reliably. The
model's main use was telling me which question to stop asking.

**Where it stops.** It ranks and it explains, it does not decide. A channel
that looks poor on these numbers can still be the only way to reach a
particular buyer, and the model has no way of knowing that. The numbers are
there to make the argument better, not to end it.

```bash
python3 spend_decision/channel.py
python3 -m pytest tests/test_spend_model.py -q
```
