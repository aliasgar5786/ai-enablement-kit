# SOP: P1 Incident Response (On-Call Engineer)

**Owner:** On-call engineer
**Applies to:** Every P1 ticket

## Timeline at a glance
| When | What |
|---|---|
| Page received | Support tool pages on-call automatically |
| Within **15 minutes** | Acknowledge the page |
| Right after acknowledging | Post in the incident channel |
| If **more than 1 customer** affected | Update the status page |
| Within **2 days** of the fix | Write a short postmortem |

## Procedure

### 1. Acknowledge
1. The support tool pages the on-call engineer when a P1 ticket is created.
2. **Acknowledge the page within 15 minutes.**

### 2. Communicate
3. **Post in the incident channel**: the ticket link, what's affected, and that you're investigating.
4. **Decide whether more than one customer is affected.**
   - **Yes:** update the status page, and keep it updated until the incident is resolved.
   - **No:** no status page update needed. Keep updates in the incident channel and the ticket.

### 3. Fix
5. Investigate and fix the issue. Keep posting progress in the incident channel.
6. When it's fixed, post the resolution in the incident channel, and resolve the status page entry if you opened one.

### 4. Postmortem
7. **Within 2 days of the fix, write a short postmortem** covering:
   - What happened and when (timeline)
   - Impact (customers affected, how long)
   - Root cause
   - How it was fixed
   - Follow-up actions, with owners

## Checklist
- [ ] Page acknowledged within 15 min
- [ ] Incident channel post made
- [ ] Status page updated (if more than 1 customer affected)
- [ ] Fix deployed and confirmed; channel and status page updated
- [ ] Postmortem written within 2 days

## Open items to confirm
- What happens if on-call doesn't acknowledge within 15 minutes (escalate to secondary or a manager)?
- Who updates the affected customer(s) on the ticket: support or the engineer?
- Where are postmortems stored, and who reviews them?
