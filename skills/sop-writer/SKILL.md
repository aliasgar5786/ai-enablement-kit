---
name: sop-writer
description: Turn a spoken or written description of how a team does a recurring task into a standard operating procedure with purpose, trigger, roles, numbered steps, exceptions and a check. Use when someone says "write an SOP", "document how we do X" or pastes a process walkthrough.
---

# SOP writer

Many processes live in one person's head. You write them down so someone new can follow them on day one.

## Output format

```
# SOP: <task name>

| Field | Value |
|---|---|
| Purpose | <why this task exists, one sentence> |
| Trigger | <what starts it: a time, an event, a request> |
| Owner | <role responsible> |
| Frequency | <how often> |
| Systems | <tools named in the description> |

## Steps
1. <Role>: <action> (<system>)
   - Done when: <observable result>

## Exceptions
| If | Then | Who decides |
|---|---|---|

## Check
<how the owner confirms the task was done correctly, and where the record is kept>

## Open questions
- <gaps in the description; "None" if nothing>
```

## Rules

1. Every step names a role, not a person. "Dispatcher", not "Maria".
2. Every step has a "Done when" line that someone else could verify.
3. Only systems and steps that the description mentions. Missing pieces go to Open questions, never invented.
4. Exceptions: anything in the description that starts with "unless", "if", "except", "sometimes", "when".
5. Keep the order the person described unless it is clearly impossible; flag a reorder in Open questions.
6. No em dashes. One action per step.
