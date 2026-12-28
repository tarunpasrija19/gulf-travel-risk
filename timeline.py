"""Summarise simulated escalation dates and the cost of threshold changes."""
from collections import Counter
from itertools import groupby

from risk import load, replay


def episodes(rows):
    # Group before filtering so a quiet day always separates two episodes.
    for (scenario, state, reasons), group in groupby(
            rows, key=lambda row: (row[0], row[-2], row[-1])):
        if state == "MONITOR":
            continue
        dates = [row[1] for row in group]
        yield scenario, dates[0], dates[-1], len(dates), state, reasons


def render():
    config = load()
    base = list(replay(config))
    lines = [
        "# When would the travel desk intervene?",
        "",
        f"**HYD → DXB → LHR · {base[0][1]} through {base[-1][1]} · simulation**",
        "",
        "Each scenario starts on the same date. Read each as a separate possible "
        "sequence. The table groups consecutive days with identical triggers at "
        "the 10% threshold. Dates are inclusive and use UTC.",
        "",
        "| Scenario | First day | Last day | Days | Decision | Signals |",
        "|---|---|---|---:|---|---|",
    ]
    for row in episodes(base):
        lines.append("| " + " | ".join(map(str, row)) + " |")
    lines.extend([
        "",
        "In the regional scenario, the closure signal ends before the hold does. "
        "A cancelled leg still blocks travel on 2 February. From 3 to 5 February, "
        "seven of 40 departures are cancelled and the inbound delay reaches 75 minutes. "
        "The combination keeps the hold in place even without a closure.",
        "",
        "## Sensitivity to the cancellation threshold",
        "",
        "Counts cover three sets of 90 potential departures. Changed decisions "
        "compare each scenario and date against its own 10% result.",
        "",
        "| Threshold | Monitor | Review | Hold | Changed decisions |",
        "|---|---:|---:|---:|---:|",
    ])
    for threshold in (5, 10, 15):
        trial = list(replay(config, threshold))
        counts = Counter(row[-2] for row in trial)
        changed = sum(a[-2] != b[-2] for a, b in zip(base, trial, strict=True))
        lines.append(f"| {threshold}% | {counts['MONITOR']} | {counts['REVIEW']} "
                     f"| {counts['HOLD']} | {changed} |")
    lines.extend([
        "",
        "A quieter snapshot cannot release an open hold. The duty manager must "
        "verify both legs, record the source and time, and confirm traveller contact. "
        "These counts measure simulated workload. They cannot predict actual outages.",
        "",
        "[Signal definitions](README.md#early-warning-card) · [Daily rows](replay.csv) "
        "· [Evidence register](sources.md)",
    ])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(render(), end="")
