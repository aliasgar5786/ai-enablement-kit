# Support Ticket

**Title:** Weekly fuel report SFTP export has been empty for 2 weeks

**Customer:** Coastal Freight
**Contact:** Priya
**Channel:** Chat
**Priority:** P2 / High (month-end close in 9 days)
**Category:** Integrations (SFTP)
**Status:** New

## Summary
The weekly fuel report that goes to Coastal Freight's accounting system through the SFTP integration has been **empty for the last 2 weeks**. They pull it every Monday. Their controller noticed the problem.

## Impact
- Daily work isn't blocked.
- **Month-end close is in 9 days**, and they need the fuel data for it.

## Details
- Integration: SFTP export to the customer's accounting system
- Report: weekly fuel report, pulled every Monday
- Symptom: the file arrives but has no data (as reported). Started about 2 weeks ago.

## Next steps
- [ ] Check the SFTP export job logs for the last 3 runs: did it run, how many rows, any errors.
- [ ] Check whether fuel data exists in the app for those weeks. That tells us whether the problem is the export or missing source data.
- [ ] Look for changes around 2 weeks ago, such as a release, a credentials change, or changed report filters.
- [ ] Once fixed, regenerate the missing weeks' files before month-end close.
- [ ] Update Priya with findings and a timeline.

## Open questions
- Is the file completely empty, or does it have headers but no rows?
- Did anything change on their side around then?
