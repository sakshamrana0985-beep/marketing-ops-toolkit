# Event go / no-go

**The problem.** Most of our event calendar was inherited from last year and
repeated because it was there. An expo costs the same whether the right
engineers walk past the stall or not.

**The decision.** The question is never "is this a big event". It is "what
does a meeting cost us here, and is that better than what the same money buys
elsewhere". That makes it comparable to every other channel we run.

**How it works.** Expected meetings are the product of every drop-off in turn:
footfall, the share of that footfall who are relevant to us, the share who
stop at a stand, and the share of those conversations that become a meeting.
Cost includes staff days, not just the stall. Dividing one by the other gives
a number that can be argued with.

It also returns **the one number that would flip the answer** — how many
meetings would be needed to justify the spend, and the footfall that implies.
That is the part a management sign-off actually turns on.

**Where it stops.** It does not book anything. It produces a written case with
the assumptions visible, so the person disagreeing can point at the
assumption they disagree with instead of at the conclusion.

```bash
python3 event_go_no_go/cli.py
python3 -m pytest tests/test_event_model.py -q
```
