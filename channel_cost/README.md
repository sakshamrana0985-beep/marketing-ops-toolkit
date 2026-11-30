# Channel cost view

**The problem.** Seven channels ran at once and each was measured in its own
place: the expo team counted badges, the webinar tool counted registrations,
the newsletter counted opens. None of it could be compared, so budget
meetings were decided by whoever argued hardest.

**The decision.** Pick one number everybody has to use. Cost per meeting is
the one that survives the argument, because a meeting is the thing every
channel is ultimately paid to produce.

**How it works.** Spend and meetings booked for every channel go in one place
and get divided. The output is ranked, with what moving a tenth of the
dearest channel's budget into the cheapest would be worth in meetings.

**Where it stops.** It prints a ranking, not an instruction. The dearest
channel can still be worth keeping if it reaches buyers nothing else reaches,
and the tool says so rather than pretending the number settles it.

```bash
python3 channel_cost/cost.py
```
