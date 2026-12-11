# Measuring adoption, time saved and spend

Set the baseline before rollout. Without it, nobody can tell whether the skills helped.

| Metric | Definition | Source |
|---|---|---|
| Weekly active users | People who ran at least one skill that week | Usage log (`usage_log.csv`) |
| Adoption rate | Weekly active users / trained users | Usage log + training roster |
| Runs per skill | Count per skill per week | Usage log |
| Time saved (estimated) | Runs x minutes saved per run, from a time study of 5 runs per skill | Usage log + time study |
| Acceptance rate | Share of outputs used with no or minor edits | One-click rating in the log |
| Spend | Seats + usage cost per month | Admin console / invoice |
| Cost per hour saved | Spend / hours saved | Derived |

`python tracker/adoption.py tracker/usage_log.csv --roster tracker/roster.csv` prints these per week. The CSVs in
`tracker/` hold **made-up sample rows** so you can see the report's shape; they are not results. Replace them with
the team's real log.

**Rule for leadership updates:** report active users and acceptance rate first, time saved second (it is an
estimate), and always show spend next to it.
