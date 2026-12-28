import csv
import unittest

from risk import ROOT, evaluate, load, replay


class TransitTests(unittest.TestCase):
    def test_boundaries(self):
        for count, delay, expected in [(3, 44, "MONITOR"), (4, 44, "REVIEW"),
                                       (3, 45, "REVIEW"), (4, 45, "HOLD")]:
            self.assertEqual(evaluate([0, 0, count, delay, 0], 40)[0], expected)

    def test_hard_stops(self):
        for i in (0, 1):
            flags = [0] * 5
            flags[i] = 1
            self.assertEqual(evaluate(flags, 40), ("HOLD", [f"I{i+1}"]))

    def test_advisory_requires_review(self):
        self.assertEqual(evaluate([0, 0, 0, 0, 1], 40), ("REVIEW", ["I5"]))

    def test_bad_input_cannot_clear_travel(self):
        for sample, row in [(19, [0]*5), (40, [0, 0, 41, 0, 0]),
                            (40, [0, 0, 0, None, 0]), (40, [2]*5)]:
            with self.assertRaises(ValueError):
                evaluate(row, sample)

    def test_overlap(self):
        cfg = load()
        cfg["scenarios"]["Routine pressure"].append([5, 6, [0]*5])
        with self.assertRaises(ValueError):
            list(replay(cfg))

    def test_full_replay(self):
        rows = list(replay(load()))
        self.assertEqual(len({tuple(row[:2]) for row in rows}), 270)
        self.assertEqual(rows[-1][1], "2027-03-27")
        with (ROOT / "replay.csv").open(encoding="utf-8") as src:
            self.assertEqual(list(csv.reader(src))[1:], [list(map(str, r)) for r in rows])

    def test_sensitivity(self):
        self.assertEqual(evaluate([0, 0, 4, 45, 0], 40, 15)[0], "REVIEW")

    def test_escalation_periods(self):
        from timeline import episodes
        rows = list(replay(load()))
        periods = list(episodes(rows))
        self.assertEqual(sum(p[3] for p in periods), 16)
        self.assertEqual(sum(p[3] for p in periods if p[4] == "HOLD"), 8)
        self.assertEqual(periods[0][1:4], ("2027-02-28", "2027-02-28", 1))
        self.assertEqual(periods[-1][1:4], ("2027-02-06", "2027-02-08", 3))

    def test_quiet_day_breaks_period(self):
        from timeline import episodes
        rows = [["A", day, state, reasons] for day, state, reasons in
                [("01", "REVIEW", "I3"), ("02", "MONITOR", ""),
                 ("03", "REVIEW", "I3")]]
        self.assertEqual([p[3] for p in episodes(rows)], [1, 1])

    def test_published_timeline(self):
        from timeline import render
        self.assertEqual(render(), (ROOT / "TIMELINE.md").read_text(encoding="utf-8"))
