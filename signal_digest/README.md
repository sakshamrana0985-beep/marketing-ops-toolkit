# Signal digest

**The problem.** I was building the weekly sales digest by hand every week.
Worse, what it contained was a list of account names, and a name is not a
reason to call.

**The decision.** The digest only works if a rep opens it on a Monday
morning. That makes it a product decision rather than a reporting job: it has
to lead with the thing that happened at the customer, not with our product.

**How it works.** Headlines are classified against the handful of events that
actually signal a buying conversation — capacity expansion, funding, hiring,
a launch, a new decision maker — and each classification carries the reason it
matters. The rep gets only their own region's accounts, with an opening line
already drafted.

In production this is an n8n workflow against a news API. Here the news is a
local CSV, so the repository runs with no keys and no network.

**Where it stops.** An account with no signal that week is left out rather
than padded in. A digest that is the same length every week whatever happened
teaches people to stop opening it. The opening line also quotes the headline
rather than paraphrasing it, so nothing is put in the rep's mouth that the
article did not say.

```bash
python3 signal_digest/digest.py
```
