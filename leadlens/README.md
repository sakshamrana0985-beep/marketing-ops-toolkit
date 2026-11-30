# LeadLens

**The problem.** Our customer information sat across dozens of spreadsheets.
Building the contact list for an event meant opening all of them and
searching each one by hand. It took most of a day, so most of the time nobody
did it and we walked into events without a list.

**The hard part was not search.** It was that the same company is written
several ways across those sheets: `Kaveri Motors Ltd`, `KAVERI MOTORS`,
`Nirvana Aerospace Sys.`. An exact match finds a third of a customer's
contacts and lets the rep believe that is all of them.

**How it works.** `match.py` compares names word by word rather than as whole
strings, because the common case is a name that was shortened. A word counts
as a match for a longer word it starts, so `Sys.` resolves to `Systems` and
`Meghna Infra` resolves to `Meghna Infra Projects`. `search.py` uses that to
join contacts to accounts, then filters by event, city or region. `app.py` is
a Streamlit form over the top and contains no logic of its own.

**Where it stops.** If two accounts are equally good candidates for a written
name, it returns no match and shows the row separately. A wrong merge hides
one customer's contacts inside another's, which is worse than a row someone
has to place by hand.

```bash
python3 leadlens/search.py "Aero India"
python3 leadlens/search.py "Pune"
streamlit run leadlens/app.py
```
