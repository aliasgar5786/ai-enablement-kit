# Weekly Support Ops Summary: Week of Nov 30 to Dec 6, 2026

> **Note: this export is missing the `first_response_at` column.** Without it I can't calculate **first-response times or SLA breaches**, so those are left out below. Everything else is included. If you can re-export with first-response timestamps, I'll add the response time and SLA sections.

## Headline
Ticket volume held steady (129 vs. 128), but **Mobile App tickets doubled (30 to 61)** and the **open backlog grew 79% (33 to 59)**. Most of that growth is Mobile App. Tickets are also taking longer to resolve.

## Key metrics
| Metric | This week | Last week | Change |
|---|---|---|---|
| Tickets opened | 129 | 128 | +1 |
| Tickets resolved during week | 103 | 95 | +8 |
| Median time to resolve (tickets opened and resolved in the week) | 27.4 h | 22.5 h | +4.9 h |
| Open backlog at week end | 59 | 33 | +26 (+79%) |
| First response time / SLA breaches | n/a | n/a | column missing |

## Tickets by category
| Category | This week | Last week | Change |
|---|---|---|---|
| Mobile App | 61 | 30 | **+31** |
| Integrations | 20 | 27 | -7 |
| Billing | 15 | 21 | -6 |
| Accounts & Access | 14 | 18 | -4 |
| Data & Reporting | 12 | 20 | -8 |

## By priority (opened)
| Priority | This week | Last week |
|---|---|---|
| P1 | 6 | 7 |
| P2 | 23 | 28 |
| P3 | 68 | 61 |
| P4 | 32 | 32 |

## What stands out
1. **Mobile App surge.** Mobile App went from about 23% of tickets to **47%**, with 7 to 10 new tickets every day. That looks like an ongoing issue, not a one-off. It includes 5 of the week's 6 P1s.
2. **Backlog is mostly mobile.** **28 of the 59** tickets open at week end are Mobile App (last week: 5 of 33).
3. **Resolution is slowing.** We resolved more tickets than last week, but not enough to keep up, and the median resolution time went up by about 5 hours.

## Still open (high priority, opened this week)
- P1: T1214 (Mobile App)
- P2: T1204, T1217, T1222 (Mobile App), T1245 (Data & Reporting)

## Recommended actions
1. Find the root cause of the Mobile App spike (recent release or a common issue) and link related tickets to one engineering issue.
2. Add capacity to the Mobile App queue and publish a workaround or macro if there is one.
3. Close out the open P1/P2 tickets above.
4. Fix the export so it includes `first_response_at`, so SLA performance can be reported next week.

## Data notes
- Source: `data/sample_tickets_missing_col.csv` (257 tickets created Nov 23 to Dec 6). Backlog counts only tickets in this export.
- Two tickets have resolution dates after today (T1022: Dec 12; T1244: Dec 16), probably a data entry error. They count as open at week end, so the figures are unaffected.
