"""Weekly adoption report from a skill usage log.

usage_log.csv columns: date (YYYY-MM-DD), user, skill, accepted (yes/edited/no), minutes_saved_est
roster.csv columns:    user, team, trained (yes/no)
Prints one row per ISO week: active users, adoption rate, runs, acceptance rate, estimated hours saved.
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("log")
    ap.add_argument("--roster", required=True)
    a = ap.parse_args(argv)
    trained = {r["user"] for r in csv.DictReader(open(a.roster)) if r["trained"].strip().lower() == "yes"}
    weeks = collections.defaultdict(list)
    for r in csv.DictReader(open(a.log)):
        d = dt.date.fromisoformat(r["date"])
        weeks[d - dt.timedelta(days=d.weekday())].append(r)
    print("| Week of | Active users | Adoption (of trained) | Runs | Accepted or lightly edited | Est. hours saved |")
    print("|---|---|---|---|---|---|")
    for wk in sorted(weeks):
        rows = weeks[wk]
        users = {r["user"] for r in rows}
        ok = sum(r["accepted"] in ("yes", "edited") for r in rows)
        hrs = sum(float(r["minutes_saved_est"] or 0) for r in rows) / 60
        adopt = len(users & trained) / len(trained) if trained else 0
        print(f"| {wk} | {len(users)} | {adopt:.0%} | {len(rows)} | {ok / len(rows):.0%} | {hrs:.1f} |")


if __name__ == "__main__":
    main()
