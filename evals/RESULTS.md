# Results

## Results in plain English

- **Headline:** with the skills, Claude passed **18 of 18** content checks; without them, **13 of 18**.
- **What it means:** the skills stopped real mistakes a support team cares about, such as copying a customer's phone number into a ticket or sending a password-reset reply with no identity check.
- **Compared with:** the same requests and the same model with no skill (plain prompts).
- **Caveat:** 18 test cases is small, and I wrote the skills, the inputs and the checks.

Detailed tables follow.

---

| Skill | with_skill: content | with_skill: format | no_skill: content | no_skill: format |
|---|---|---|---|---|
| call-notes-to-ticket | 4/4 | 4/4 | 3/4 | 0/4 |
| ticket-to-kb-article | 4/4 | 4/4 | 2/4 | 0/4 |
| sop-writer | 4/4 | 4/4 | 3/4 | 0/4 |
| customer-reply-drafter | 4/4 | 4/4 | 3/4 | 0/4 |
| weekly-ops-summary | 2/2 | 2/2 | 2/2 | 1/2 |
| **All cases** | **18/18** | **18/18** | **13/18** | **1/18** |
no_skill cn1 CONTENT: forbidden: 617-555-0142
no_skill kb1 CONTENT: missing: permanent fix
no_skill kb2 CONTENT: forbidden: Lee
no_skill sop1 CONTENT: forbidden: Maria
no_skill rep4 CONTENT: missing one of: ['ADD TIME', 'verify']
