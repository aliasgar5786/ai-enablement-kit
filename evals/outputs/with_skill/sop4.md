# SOP: P1 ticket on-call response

| Field | Value |
|---|---|
| Purpose | Make sure P1 tickets get a fast, visible response and a written follow-up. |
| Trigger | A P1 ticket pages the on-call engineer |
| Owner | On-call engineer |
| Frequency | Each P1 ticket |
| Systems | Support tool, incident channel, status page |

## Steps
1. Support tool: Page the on-call engineer for the P1 ticket (support tool)
   - Done when: The page is sent to the on-call engineer.
2. On-call engineer: Acknowledge the page within 15 minutes (support tool)
   - Done when: The page shows as acknowledged within 15 minutes of being sent.
3. On-call engineer: Post in the incident channel (incident channel)
   - Done when: A post about the incident is in the incident channel.
4. On-call engineer: Update the status page if more than one customer is affected (status page)
   - Done when: The status page shows the incident.
5. On-call engineer: Write a short postmortem within 2 days after the fix
   - Done when: A postmortem exists, dated within 2 days of the fix.

## Exceptions
| If | Then | Who decides |
|---|---|---|
| More than one customer is affected | Update the status page | On-call engineer |

## Check
The on-call engineer confirms the page was acknowledged within 15 minutes, the incident channel post exists, the status page was updated when more than one customer was affected, and the postmortem was written within 2 days. Where the postmortem is stored is not stated (see Open questions).

## Open questions
- What happens if the on-call engineer does not acknowledge within 15 minutes (escalation)?
- What should the incident channel post contain?
- Where is the postmortem stored and who reviews it?
- Are the 2 days calendar days or business days?
- Who updates the status page when the incident is resolved?
