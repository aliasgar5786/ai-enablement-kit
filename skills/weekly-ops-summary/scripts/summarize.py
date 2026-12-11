"""Compute weekly support KPIs from a ticket export so the model never does arithmetic.

CSV columns required: ticket_id, created_at, first_response_at, resolved_at, category, priority
Timestamps are ISO 8601. Empty first_response_at / resolved_at = not yet.
SLA: first response within 4 business-agnostic hours for P1, 8 for P2, 24 for P3/P4.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import statistics
import sys

REQUIRED = ["ticket_id", "created_at", "first_response_at", "resolved_at", "category", "priority"]
SLA_HOURS = {"P1": 4, "P2": 8, "P3": 24, "P4": 24}


def parse(ts: str):
    return dt.datetime.fromisoformat(ts) if ts else None


def pct(values, q):
    if not values:
        return None
    s = sorted(values)
    k = (len(s) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(s) - 1)
    return round(s[lo] + (s[hi] - s[lo]) * (k - lo), 1)


def week_stats(rows, start: dt.datetime):
    end = start + dt.timedelta(days=7)
    opened = [r for r in rows if start <= r["created"] < end]
    frt = [(r["first"] - r["created"]).total_seconds() / 3600 for r in opened if r["first"] and r["first"] < end]
    breaches = 0
    for r in opened:
        limit = dt.timedelta(hours=SLA_HOURS.get(r["priority"], 24))
        responded = r["first"] if r["first"] else end
        if responded - r["created"] > limit:
            breaches += 1
    backlog = sum(1 for r in rows if r["created"] < end and (r["resolved"] is None or r["resolved"] >= end))
    cats = {}
    for r in opened:
        cats[r["category"]] = cats.get(r["category"], 0) + 1
    return {
        "tickets_opened": len(opened),
        "median_first_response_h": round(statistics.median(frt), 1) if frt else None,
        "p90_first_response_h": pct(frt, 0.9),
        "sla_breaches": breaches,
        "backlog_end": backlog,
        "top_categories": dict(sorted(cats.items(), key=lambda x: -x[1])[:5]),
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--week-start", required=True)
    a = ap.parse_args(argv)
    with open(a.csv, newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            print(json.dumps({"error": "missing columns", "columns": missing}))
            return 2
        rows = [{"created": parse(r["created_at"]), "first": parse(r["first_response_at"]),
                 "resolved": parse(r["resolved_at"]), "category": r["category"], "priority": r["priority"]} for r in reader]
    start = dt.datetime.fromisoformat(a.week_start)
    this, last = week_stats(rows, start), week_stats(rows, start - dt.timedelta(days=7))
    delta = {}
    for k in ["tickets_opened", "median_first_response_h", "p90_first_response_h", "sla_breaches", "backlog_end"]:
        if this[k] is not None and last[k] is not None:
            delta[k] = round(this[k] - last[k], 1)
    cat_change = {c: this["top_categories"].get(c, 0) - last["top_categories"].get(c, 0)
                  for c in set(this["top_categories"]) | set(last["top_categories"])}
    flags = []
    if this["sla_breaches"] > max(3, 1.5 * last["sla_breaches"]):
        flags.append(f"SLA breaches rose from {last['sla_breaches']} to {this['sla_breaches']}")
    if last["backlog_end"] and this["backlog_end"] > 1.2 * last["backlog_end"]:
        flags.append(f"Backlog grew more than 20% ({last['backlog_end']} to {this['backlog_end']})")
    print(json.dumps({"week_start": a.week_start, "this_week": this, "last_week": last, "delta": delta,
                      "category_change": dict(sorted(cat_change.items(), key=lambda x: -abs(x[1]))),
                      "flags": flags}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
