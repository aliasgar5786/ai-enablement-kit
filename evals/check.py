"""Score skill outputs against each case's checks.

Each case in evals/cases/cases.json lists deterministic checks:
  headings  - these section headings must all appear, in this order (as markdown headings or bold labels)
  must      - strings that must appear (case-insensitive)
  must_not  - strings that must not appear (case-insensitive): leaked personal data, invented promises, em dashes
  must_any  - list of groups; at least one string from each group must appear
  labels    - template labels that must appear (e.g. "Reviewer notes"); counted as format, like headings
Checks are split into FORMAT (headings, labels: did it follow the team's template?) and CONTENT (must, must_not,
must_any: right facts, no leaked personal data, no invented promises). A run without the skill is expected to fail
format; the content column is the fair comparison.
A case passes only if every check passes. Outputs live in evals/outputs/<run>/<case_id>.md.
Usage: python -m evals.check <run> [<run> ...]
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def check_case(case, text):
    f, c = check_split(case, text)
    return f + c


def check_split(case, text):
    t = text.lower()
    fmt, fails = [], []
    ch = case["checks"]
    pos = -1
    for h in ch.get("headings", []):
        m = re.search(r"(^|\n)\s*(#+\s*|\*\*)" + re.escape(h.lower()), t[pos + 1:])
        if not m:
            fmt.append(f"heading missing or out of order: {h}")
        else:
            pos = pos + 1 + m.start()
    for s in ch.get("labels", []):
        if s.lower() not in t:
            fmt.append(f"label missing: {s}")
    for s in ch.get("must", []):
        if s.lower() not in t:
            fails.append(f"missing: {s}")
    for s in ch.get("must_not", []):
        if s.lower() in t:
            fails.append(f"forbidden: {s}")
    for grp in ch.get("must_any", []):
        if not any(s.lower() in t for s in grp):
            fails.append(f"missing one of: {grp}")
    return fmt, fails


def main(runs):
    cases = json.loads((ROOT / "evals/cases/cases.json").read_text())
    summary = {}
    lines = []
    for run in runs:
        d = ROOT / "evals/outputs" / run
        per_skill, detail = {}, []
        for c in cases:
            f = d / f"{c['id']}.md"
            fm, ct = (["no output"], ["no output"]) if not f.exists() else check_split(c, f.read_text())
            s = per_skill.setdefault(c["skill"], [0, 0, 0, 0])
            s[0] += not (fm or ct)
            s[1] += 1
            s[2] += not ct
            s[3] += not fm
            detail.append({"case": c["id"], "skill": c["skill"], "pass": not (fm or ct), "content_pass": not ct,
                           "format_pass": not fm, "format_fails": fm, "content_fails": ct})
        summary[run] = {"cases_passed": sum(x["pass"] for x in detail), "content_passed": sum(x["content_pass"] for x in detail),
                        "format_passed": sum(x["format_pass"] for x in detail), "cases": len(detail),
                        "per_skill": {k: {"all": f"{v[0]}/{v[1]}", "content": f"{v[2]}/{v[1]}", "format": f"{v[3]}/{v[1]}"} for k, v in per_skill.items()},
                        "detail": detail}
    (ROOT / "evals/results.json").write_text(json.dumps(summary, indent=1))
    skills = list(dict.fromkeys(c["skill"] for c in cases))
    lines.append("| Skill | " + " | ".join(f"{r}: content | {r}: format" for r in runs) + " |")
    lines.append("|---|" + "---|---|" * len(runs))
    for s in skills:
        lines.append(f"| {s} | " + " | ".join(f"{summary[r]['per_skill'][s]['content']} | {summary[r]['per_skill'][s]['format']}" for r in runs) + " |")
    lines.append("| **All cases** | " + " | ".join(f"**{summary[r]['content_passed']}/{summary[r]['cases']}** | **{summary[r]['format_passed']}/{summary[r]['cases']}**" for r in runs) + " |")
    print("\n".join(lines))
    for r in runs:
        for x in summary[r]["detail"]:
            if not x["content_pass"]:
                print(f"{r} {x['case']} CONTENT: {'; '.join(x['content_fails'])}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["with_skill", "no_skill"])
