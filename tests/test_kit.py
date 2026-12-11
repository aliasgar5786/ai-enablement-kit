import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_every_skill_has_frontmatter():
    for d in (ROOT / "skills").iterdir():
        text = (d / "SKILL.md").read_text()
        assert text.startswith("---\nname: " + d.name + "\n"), d.name
        assert "\ndescription: " in text.split("---")[1]


def test_summarize_numbers():
    out = subprocess.run([sys.executable, str(ROOT / "skills/weekly-ops-summary/scripts/summarize.py"),
                          str(ROOT / "data/sample_tickets.csv"), "--week-start", "2026-11-30"],
                         capture_output=True, text=True, check=True).stdout
    r = json.loads(out)
    assert r["this_week"]["tickets_opened"] == 129 and r["delta"]["sla_breaches"] == 7


def test_summarize_reports_missing_column():
    p = subprocess.run([sys.executable, str(ROOT / "skills/weekly-ops-summary/scripts/summarize.py"),
                        str(ROOT / "data/sample_tickets_missing_col.csv"), "--week-start", "2026-11-30"],
                       capture_output=True, text=True)
    assert p.returncode == 2 and "first_response_at" in p.stdout


def test_saved_outputs_pass_content_checks():
    from evals.check import check_split
    cases = json.loads((ROOT / "evals/cases/cases.json").read_text())
    for c in cases:
        _, content = check_split(c, (ROOT / "evals/outputs/with_skill" / f"{c['id']}.md").read_text())
        assert not content, (c["id"], content)
