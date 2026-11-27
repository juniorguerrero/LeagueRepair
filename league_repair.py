"""Check a small fictional football schedule for basic conflicts."""

import argparse
from collections import Counter
import json
from pathlib import Path


def violations(schedule):
    teams = set(schedule["teams"])
    closed = {(row["week"], row["venue"]) for row in schedule["closures"]}
    team_slots = Counter()
    venue_slots = Counter()
    fixture_ids = set()
    issues = []
    for row in schedule["fixtures"]:
        ident, week, venue = row["id"], row["week"], row["venue"]
        home, away = row["home"], row["away"]
        if ident in fixture_ids:
            issues.append(f"{ident}: duplicate fixture ID")
        fixture_ids.add(ident)
        if home == away or home not in teams or away not in teams:
            issues.append(f"{ident}: invalid teams")
        for team in {home, away}:
            team_slots[week, team] += 1
        venue_slots[week, venue] += 1
        if (week, venue) in closed:
            issues.append(f"{ident}: {venue} is closed in week {week}")
    for week, team in sorted(team_slots):
        if team_slots[week, team] > 1:
            issues.append(f"Week {week}: {team} has overlapping fixtures")
    for week, venue in sorted(venue_slots):
        if venue_slots[week, venue] > 1:
            issues.append(f"Week {week}: {venue} is double-booked")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schedule", type=Path)
    args = parser.parse_args()
    problems = violations(json.loads(args.schedule.read_text(encoding="utf-8")))
    print("\n".join(problems) if problems else "No fixture conflicts found.")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
