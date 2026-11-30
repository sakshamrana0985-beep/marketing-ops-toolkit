# Content planner

**The problem.** Sixteen posts a month across eight product lines is sixteen
small decisions, and deciding what to post took longer than writing it.

**The decision.** The fix is not a generator. It is a rule about what leads:
the events we have already paid for should drive the calendar, because that
spend is committed and the posts around it are what make it work. Everything
else fills in evenly so no product line goes dark for a month.

**How it works.** Events next month get warm-up posts, events this month get
follow-ups, and the remaining slots go to whichever product line has had the
least cover so far. Formats rotate so the feed is not eight versions of the
same post.

**Where it stops.** It plans slots, not copy. Product, format, angle and week
— the writing is still a person's job, and the angle is a prompt for them
rather than a finished line.

```bash
python3 content_planner/planner.py
```
