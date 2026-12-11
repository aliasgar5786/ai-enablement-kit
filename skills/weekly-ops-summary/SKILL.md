---
name: weekly-ops-summary
description: Write a weekly support-operations summary for leadership from a ticket export (CSV). Runs a script to compute every number, then writes the narrative from those numbers only. Use when someone uploads a ticket export and asks for the weekly update, KPI summary or ops report.
---

# Weekly ops summary

Leaders want three things on Monday: how we did, what changed, what needs a decision. Numbers must be right, so a
script computes them and you only write the words around them.

## Steps

1. Run the script on the CSV the user gave you:
   `python scripts/summarize.py <tickets.csv> --week-start YYYY-MM-DD`
   It prints JSON: volume, median and p90 first-response hours, SLA breaches, backlog, top categories, and the same
   numbers for the previous week.
2. Write the summary in the format below **using only numbers from the JSON**. Never compute a number yourself and
   never round differently from the script.
3. If the CSV is missing a column the script needs, stop and say which column.

## Output format

```
# Support ops: week of <week_start>

**Headline:** <one sentence: the most important change and its number>

| Metric | This week | Last week | Change |
|---|---|---|---|
| Tickets opened | | | |
| Median first response (hours) | | | |
| p90 first response (hours) | | | |
| SLA breaches | | | |
| Open backlog at week end | | | |

## What changed
- <2-3 bullets, each with a number from the JSON and the category it came from>

## Needs a decision
- <0-2 items; only if a number crossed a threshold in the JSON's "flags"; otherwise "Nothing this week.">
```

## Rules

- Change column: the script's `delta` values, with a + or - sign.
- "What changed" names the category behind each change (from `top_categories`).
- No em dashes. Under 200 words outside the table.
