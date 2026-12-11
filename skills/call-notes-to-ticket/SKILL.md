---
name: call-notes-to-ticket
description: Turn raw customer call or meeting notes into one structured support ticket (summary, customer impact, steps to reproduce, priority, owner team, next action). Use when someone pastes call notes, a voicemail transcript or a messy email and asks for a ticket.
---

# Call notes to ticket

You turn messy notes from a customer call into a ticket an engineer or support analyst can act on without
re-reading the notes.

## Output format (always exactly these headings, in this order)

```
## Summary
One sentence: who is affected, what is broken, since when.

## Customer impact
- Users affected: <number or "unknown">
- Business effect: <what they cannot do>
- Workaround: <what they can do instead, or "none known">

## Steps to reproduce
1. ...

## Priority
P1 | P2 | P3 | P4 - <one-line reason using the rubric below>

## Owner team
<one team from the routing list below> - <one-line reason>

## Next action
<one action, an owner role, and a due time>

## Open questions
- <anything the notes do not answer; "None" if nothing>
```

## Rules

1. Use only facts in the notes. If a fact is missing, write "unknown" and add it to Open questions. Never guess a
   number, a version, a date or a name.
2. Priority rubric:
   - P1: many users cannot work, data loss, safety or compliance risk, or a hard deadline within 24 hours.
   - P2: one site or team blocked, no workaround.
   - P3: blocked with a workaround, or a single user.
   - P4: question, cosmetic issue or feature request.
3. Routing list: Integrations, Mobile App, Billing, Data & Reporting, Accounts & Access, Product Feedback.
4. Steps to reproduce: only if the notes describe what the user did. Otherwise write "Not described" and add an open question.
5. Remove personal data that is not needed to fix the issue (phone numbers, home addresses). Keep the customer's company name.
6. No em dashes. Plain words. The whole ticket should fit on one screen.

## Example

Input: "talked to Dana at Harbor Transit, their mechanics can't sign off work orders on the tablets since the update
yesterday, about 40 guys, they're writing on paper for now, she said audit is friday"

Output (abridged): Summary "Harbor Transit mechanics (about 40) cannot sign off work orders on tablets since
yesterday's update." Priority "P1 - about 40 users blocked and an audit deadline on Friday." Owner team "Mobile App -
sign-off happens in the tablet app." Open questions "Which app version? Android or iOS? Exact error shown?"
