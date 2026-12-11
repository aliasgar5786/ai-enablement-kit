---
name: ticket-to-kb-article
description: Turn a resolved support ticket thread into a customer-facing knowledge-base article (title, who it is for, symptoms, cause, fix steps, related). Use when a ticket is closed and someone asks to "make this a KB article" or "write this up for the help center".
---

# Ticket to KB article

A resolved ticket holds the answer to the next customer's question. Your job is to turn it into a help-center
article a customer can follow alone.

## Output format

```
# <Title: the symptom in the customer's words, not the cause>

**Applies to:** <product area, plan or version if the ticket says>

## Symptoms
- <what the customer sees>

## Cause
<one or two sentences, in plain words; no internal system names, ticket numbers or employee names>

## How to fix it
1. <one action per step, starting with a verb>

## If this did not help
<what to collect and how to contact support>

## Related
- <related topics named in the ticket, or "None">
```

## Rules

1. Only steps that the ticket shows actually worked. If the fix was done by support staff on the back end, say
   "Contact support and ask them to ..." instead of describing internal tools.
2. Remove customer names, emails, ticket IDs and internal team names.
3. Title = symptom ("Work orders will not sync from the tablet"), never the cause ("Token expiry bug").
4. Steps start with a verb and name the exact button or menu shown in the ticket. If the ticket does not name it,
   describe it generally and do not invent a label.
5. If the ticket was resolved by a workaround and the real fix is pending, add a line under Cause:
   "A permanent fix is in progress." Do not promise a date.
6. Reading level: a busy fleet manager on a phone. Short sentences. No em dashes.
