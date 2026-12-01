# Marketing ops toolkit

Seven small tools I built because a piece of marketing work was costing us
time or money and waiting a quarter for budget was not going to fix it, plus
one that came later.

The eighth, `spend_decision`, is newer than the rest and did not run at work
in this form. The arithmetic behind it already sat inside the event go/no-go
and channel cost tools; this pulls it out, generalises it and puts the
standard vocabulary on it. It is here because the reasoning is the same and
the write-up is worth more than the two copies were.

I run marketing for a company selling engineering software in India: eight
product lines, eleven offices, four regions, sales and technical teams in
each. I am not a software engineer. I take a process I understand well and
build the thing that fixes it, which means the code here is deliberately
plain — I have to be able to explain and maintain all of it myself.

## Honest note on what this repository is

These are **public, self-contained versions** of tools that run internally at
my employer. The production versions read our own customer data, sit behind
our login, and in two cases are built on a different stack.

This repository ships **synthetic data** in `data/` — invented companies,
invented contacts, invented numbers. None of my employer's data, customer
information or credentials are in here, and nothing in here calls an external
service. The decisions, the logic and the trade-offs are the same ones that
run at work; the data is not.

## The tools

| Tool | The decision behind it |
|---|---|
| [leadlens](leadlens/) | A rep needs the contact list for an event today, not after a day of searching spreadsheets. |
| [fit_router](fit_router/) | What a company buys is an industry question, not a headcount question. |
| [event_go_no_go](event_go_no_go/) | A hall full of the wrong people costs the same as a hall full of the right ones. |
| [channel_cost](channel_cost/) | Seven channels measured seven ways cannot be compared, so budget is argued on opinion. |
| [signal_digest](signal_digest/) | A list of account names is not a reason to call. |
| [content_planner](content_planner/) | Sixteen posts a month is sixteen decisions, and deciding takes longer than writing. |
| [whitespace](whitespace/) | Every customer already buys one thing and does not know about the other seven. |
| [spend_decision](spend_decision/) | Budget goes to whoever argues hardest unless someone puts the numbers on the table. |

An eighth tool, booth2lead, turns a business card photographed at a stall
into a routed lead with the first email drafted. It started as a fix for our
own stall, and I am now building it out as a product. It is a Next.js and
Supabase app rather than Python, so it is not in this repository.

## Running it

Everything but the LeadLens interface runs on the standard library.

```bash
git clone https://github.com/sakshamrana0985-beep/marketing-ops-toolkit
cd marketing-ops-toolkit

python3 fit_router/router.py          # route every account by product fit
python3 event_go_no_go/cli.py         # two worked event decisions
python3 channel_cost/cost.py          # cost per meeting across channels
python3 signal_digest/digest.py       # Monday digest per rep
python3 content_planner/planner.py    # a month of posts
python3 whitespace/whitespace.py      # cross sell and stale accounts
python3 spend_decision/channel.py     # CAC, payback and breakeven by channel
python3 leadlens/search.py "Aero India"

pip install -r requirements.txt       # only needed for the next one
streamlit run leadlens/app.py
```

## Tests

```bash
python3 -m pytest tests -q
```

The tests cover the places where being wrong costs something real: the
company name matcher must not merge two customers by accident, the router
must not let company size override industry, and the event and spend models'
arithmetic has to hold — including that a thin margin can sink a deal that
looks big, and that one win is never enough to rank a channel on.

## What these tools deliberately do not do

Each one hands a decision back to a person at the point where a machine
should not be trusted with it. The router sends anything it is unsure about
to a review pile instead of a rep. The matcher leaves a row unmatched rather
than guess between two similar accounts. The channel view ranks channels but
does not move budget, because the dearest channel can still be the only one
that reaches a particular buyer.

That is the part I would want to talk about.

---

Saksham Rana · [saksham-rana.vercel.app](https://saksham-rana.vercel.app/) ·
[linkedin.com/in/saksham-rana-india](https://www.linkedin.com/in/saksham-rana-india/)
