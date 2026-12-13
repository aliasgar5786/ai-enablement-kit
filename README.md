# AI Enablement Starter Kit

## Results in plain English

- **Headline:** with the skills, Claude passed **18 of 18** content checks; without them, **13 of 18**.
- **What it means:** the skills stopped real mistakes a support team cares about, such as copying a customer's phone number into a ticket or sending a password-reset reply with no identity check.
- **Compared with:** the same requests and the same model with no skill (plain prompts).
- **Caveat:** 18 test cases is small, and I wrote the skills, the inputs and the checks.

**Five Claude Agent Skills for a support and operations team, with a test suite, and everything needed to roll them
out: one-page guides, a 20-minute training, a use-case intake, a tool-approval rubric, a champions playbook and an
adoption tracker.**

Built for a fictional fleet-maintenance software company, *Tidewater Fleet*. All inputs are synthetic.

## Result

Each skill was run on 18 test inputs by a fresh Claude session that had only the skill file, and again by a fresh
session with no skill (same inputs, plain request). Outputs were scored by deterministic checks in
[`evals/check.py`](evals/check.py).

| Skill | Content checks, with skill | Content checks, no skill | Follows team template, with / without |
|---|---|---|---|
| call-notes-to-ticket | 4/4 | 3/4 | 4/4 vs 0/4 |
| ticket-to-kb-article | 4/4 | 2/4 | 4/4 vs 0/4 |
| sop-writer | 4/4 | 3/4 | 4/4 vs 0/4 |
| customer-reply-drafter | 4/4 | 3/4 | 4/4 vs 0/4 |
| weekly-ops-summary | 2/2 | 2/2 | 2/2 vs 1/2 |
| **All** | **18/18** | **13/18** | **18/18 vs 1/18** |

**What the skills fixed** (the 5 content failures without a skill): a customer's phone number copied into a
ticket; an agent's name and a dispatcher's name left in a KB article and an SOP; a KB article that dropped "a
permanent fix is in progress"; and a password-reset reply with no identity check and no follow-up time.

**Read with care:** 18 cases is small, I wrote the skills, the inputs and the checks, and two checks were loosened
after the first run because they failed correct answers (noted inside `evals/cases/cases.json`; the change applied
to both runs). The template-format column favours the skill by design: it measures consistency, not quality. The
fair comparison is the content column.

## What is in the kit

| Folder | Contents |
|---|---|
| [`skills/`](skills) | 5 skills in Agent Skills format (`SKILL.md` + scripts). `weekly-ops-summary` computes every number in Python so the model never does arithmetic |
| [`enablement/`](enablement) | One-page guides, 20-minute training plan, use-case intake and scoring, tool-approval rubric, champions playbook, adoption and spend metrics |
| [`tracker/`](tracker) | `adoption.py` weekly adoption report. The CSVs are made-up sample rows to show the report's shape, not results |
| [`evals/`](evals) | Test inputs, checks, both runs' raw outputs, `RESULTS.md` |

## Use the skills

Copy a folder from `skills/` into your Claude skills directory (Claude Code: `~/.claude/skills/`; claude.ai:
Settings, Capabilities, upload a zip of the folder). Then ask naturally: "make a ticket from these notes".

```bash
python skills/weekly-ops-summary/scripts/summarize.py data/sample_tickets.csv --week-start 2026-11-30
python -m evals.check with_skill no_skill        # re-score the saved outputs
python tracker/adoption.py tracker/usage_log.csv --roster tracker/roster.csv
pytest -q
```

## Rolling it out (the part most AI pilots skip)

1. **Baseline first.** Time five runs of each task by hand before launch ([metrics](enablement/06_adoption_and_spend.md)).
2. **Approve the tool** with IT and Security using the [rubric](enablement/04_tool_approval_rubric.md).
3. **Train in 20 minutes** with the team's own examples ([plan](enablement/02_training_session.md)), then pin the [guides](enablement/01_one_page_guides.md).
4. **Name champions** ([playbook](enablement/05_champions_playbook.md)) and open the [intake](enablement/03_use_case_intake.md) for new ideas.
5. **Report weekly:** active users, acceptance rate, estimated hours saved, and spend beside it.
