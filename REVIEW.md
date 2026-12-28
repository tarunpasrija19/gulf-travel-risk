# Would you hold a connection?

[Project overview](README.md) · [Supporting evidence](transit-brief.md) · [Portfolio](https://tarunpasrija19.github.io/#timeline)

## Reproduce the baseline

Use a clean checkout. Record the commit with `git rev-parse HEAD` and the interpreter with `python --version`. Run from the repository root.

```sh
python risk.py
python -m unittest discover -v
```

## Walkthrough

Pick one journey day and record the initial disposition, the warning indicator and the evidence needed to release the hold. Compare thresholds 5 and 15 using `python risk.py --threshold 5` and `python risk.py --threshold 15`.

**Decision check** — Count the decisions that change in each scenario. Explain the cost of intervening too early versus missing a disruption. A second bulletin repeating the first is one underlying source.

## Record your review

| Evidence | What to capture |
| --- | --- |
| Baseline | Fixture identifier, command and observed result |
| Challenge | One changed assumption and the decision it affects |
| Outcome | Expected versus observed behaviour, plus any failed assertion |
| Follow-up | Responsible role and the evidence needed to close the case |

A regional bulletin cannot confirm an individual booking. Route status and current official guidance must be checked before operational use.
