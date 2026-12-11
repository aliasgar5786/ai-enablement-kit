# Weekly Support Ops Summary: Week of Nov 30 to Dec 6, 2026

## Headline
Ticket volume held steady, but **Mobile App tickets doubled** (30 to 61) and response times and SLA performance got noticeably worse. **SLA breaches doubled (7 to 14)** and the **open backlog grew 79% (33 to 59)**. Most of the backlog growth is Mobile App tickets. This looks like a mobile issue, not a general staffing or volume problem.

## Key metrics
| Metric | This week | Last week | Change |
|---|---|---|---|
| Tickets opened | 129 | 128 | +1 |
| Median first response | 5.0 h | 3.1 h | +1.9 h |
| 90th percentile first response | 17.3 h | 8.6 h | +8.7 h |
| SLA breaches (first response) | 14 | 7 | +7 (doubled) |
| Open backlog at week end | 59 | 33 | +26 (+79%) |

SLA targets for first response: P1 4h, P2 8h, P3/P4 24h.

## Tickets by category
| Category | This week | Last week | Change |
|---|---|---|---|
| Mobile App | 61 | 30 | **+31** |
| Integrations | 20 | 27 | -7 |
| Billing | 15 | 21 | -6 |
| Accounts & Access | 14 | 18 | -4 |
| Data & Reporting | 12 | 20 | -8 |

Mobile App went from about 23% of volume to **47%**. Every other category went down.

## What stands out
1. **Mobile App surge.** 61 tickets, spread evenly across the week (7 to 10 per day). That points to an ongoing issue, not a single bad day. Mobile App accounts for 5 of the 6 P1s and 12 P2s this week, and **28 of the 59 open backlog tickets**.
2. **P1 response is the biggest concern.** **5 of the 6 P1 tickets missed the 4-hour first-response target** (last week: 3 of 7). Four of those five were Mobile App tickets. Several waited many hours for a first response, the longest about 26 hours.
3. **Breaches are concentrated.** Of the 14 SLA breaches, 10 were P1/P2, and 7 were Mobile App (5 Integrations).
4. **Long tail on response times.** The 90th percentile doubled to 17.3h, so a meaningful share of tickets waited most of a day for a first reply.

## Still open (high priority, opened this week)
- P1: T1214 (Mobile App)
- P2: T1204, T1217, T1222 (Mobile App), T1245 (Data & Reporting)

## Recommended actions
1. **Find the root cause of the Mobile App spike.** Check for a recent app release or a common issue, and link related tickets to one engineering issue.
2. **Review P1 paging and handoff.** Five of six P1s missed first response. Check that P1s are paging on-call and that tickets created late in the day are covered.
3. **Work down the Mobile App backlog.** Consider a macro or help-center article if there's a common workaround, and temporarily add more people to the mobile queue.
4. **Close out the 5 open P1/P2 tickets above.**

## Data notes
- Source: ticket export `data/sample_tickets.csv` (257 tickets created Nov 23 to Dec 6). Backlog counts only tickets in this export, so tickets opened before Nov 23 aren't included.
- Two tickets have resolution dates after today (T1022: Dec 12; T1244: Dec 16), which looks like a data entry error. They count as open at week end either way, so the metrics are unaffected, but they're worth fixing at the source.
