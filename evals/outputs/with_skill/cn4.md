## Summary
Coastal Freight's weekly fuel report export to their accounting system over the SFTP integration has been empty for 2 weeks.

## Customer impact
- Users affected: unknown (their controller noticed)
- Business effect: Their accounting system is not receiving weekly fuel data, and month-end close is in 9 days. Daily work is not blocked.
- Workaround: none known

## Steps to reproduce
1. Customer pulls the weekly fuel report export over the SFTP integration on Monday.
2. The exported file is empty (seen for the last 2 weeks).

## Priority
P2 - the customer's accounting team gets no fuel data with no workaround known, and month-end close is in 9 days.

## Owner team
Integrations - the export is delivered through the SFTP integration.

## Next action
Integrations engineer to check the SFTP fuel report export job logs for the last 2 Mondays and report findings to support within 1 business day.

## Open questions
- Exact date the first empty file appeared?
- Is the file completely empty or headers only?
- Does the fuel report contain data when run in the web app?
- Were any changes made to the SFTP setup or report settings around 2 weeks ago?
