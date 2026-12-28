"""Deterministic tabletop replay. No network, live flight data or prediction."""
import argparse
import csv
import json
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ["closure", "leg_cancelled", "cancelled_in_sample",
          "inbound_delay_minutes", "new_advisory"]
STATES = ("MONITOR", "REVIEW", "HOLD")


def evaluate(values, sample_size, threshold=10):
    if type(sample_size) is not int or sample_size < 20:
        raise ValueError("Need at least 20 scheduled departures")
    if type(threshold) is not int or not 1 <= threshold <= 100:
        raise ValueError("Invalid cancellation percentage")
    if len(values) != 5 or any(type(v) is not int or v < 0 for v in values):
        raise ValueError("Incomplete or invalid snapshot")
    closure, leg, count, delay, advisory = values
    if max(closure, leg, advisory) > 1 or count > sample_size:
        raise ValueError("Invalid flag or count")
    active = [closure, leg, 100 * count >= threshold * sample_size,
              delay >= 45, advisory]
    reasons = [f"I{i}" for i, flag in enumerate(active, 1) if flag]
    if closure or leg or (active[2] and active[3]):
        return "HOLD", reasons
    return ("REVIEW" if reasons else "MONITOR"), reasons


def replay(config, threshold=10):
    if config["fields"] != FIELDS or config["days"] != 90:
        raise ValueError("Unexpected schema or horizon")
    start = date.fromisoformat(config["start"])
    for scenario, overrides in config["scenarios"].items():
        days = {}
        for first, last, row in overrides:
            if not 1 <= first <= last <= 90:
                raise ValueError("Invalid interval")
            for day in range(first, last + 1):
                if day in days:
                    raise ValueError("Overlapping intervals")
                days[day] = row
        for day in range(1, 91):
            values = days.get(day, config["baseline"])
            state, reasons = evaluate(values, config["sample_size"], threshold)
            yield [scenario, (start + timedelta(days=day-1)).isoformat(),
                   *values, state, " ".join(reasons)]


def load():
    return json.loads((ROOT / "scenarios.json").read_text())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=int, default=10)
    parser.add_argument("--csv", type=Path, help="Optional output file")
    args = parser.parse_args()
    config = load()
    rows = list(replay(config, args.threshold))
    for name in config["scenarios"]:
        events = [r for r in rows if r[0] == name]
        print(name, {s: sum(r[-2] == s for r in events) for s in STATES})
    if args.csv:
        with args.csv.open("w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(["scenario", "date_utc", *FIELDS, "state", "triggers"])
            writer.writerows(rows)
