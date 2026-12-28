# When would the travel desk intervene?

**HYD → DXB → LHR · 2026-12-28 through 2027-03-27 · simulation**

Each scenario starts on the same date. Read each as a separate possible sequence. The table groups consecutive days with identical triggers at the 10% threshold. Dates are inclusive and use UTC.

| Scenario | First day | Last day | Days | Decision | Signals |
|---|---|---|---:|---|---|
| Routine pressure | 2027-02-28 | 2027-02-28 | 1 | REVIEW | I4 |
| Rolling disruption | 2027-01-12 | 2027-01-13 | 2 | REVIEW | I3 |
| Rolling disruption | 2027-01-14 | 2027-01-15 | 2 | HOLD | I3 I4 |
| Rolling disruption | 2027-02-18 | 2027-02-18 | 1 | REVIEW | I5 |
| Regional suspension | 2027-01-30 | 2027-01-30 | 1 | REVIEW | I5 |
| Regional suspension | 2027-01-31 | 2027-02-01 | 2 | HOLD | I1 I2 I3 |
| Regional suspension | 2027-02-02 | 2027-02-02 | 1 | HOLD | I2 I3 I4 |
| Regional suspension | 2027-02-03 | 2027-02-05 | 3 | HOLD | I3 I4 |
| Regional suspension | 2027-02-06 | 2027-02-08 | 3 | REVIEW | I3 |

In the regional scenario, the closure signal ends before the hold does. A cancelled leg still blocks travel on 2 February. From 3 to 5 February, seven of 40 departures are cancelled and the inbound delay reaches 75 minutes. The combination keeps the hold in place even without a closure.

## Sensitivity to the cancellation threshold

Counts cover three sets of 90 potential departures. Changed decisions compare each scenario and date against its own 10% result.

| Threshold | Monitor | Review | Hold | Changed decisions |
|---|---:|---:|---:|---:|
| 5% | 250 | 11 | 9 | 5 |
| 10% | 254 | 8 | 8 | 0 |
| 15% | 259 | 3 | 8 | 5 |

A quieter snapshot cannot release an open hold. The duty manager must verify both legs, record the source and time, and confirm traveller contact. These counts measure simulated workload. They cannot predict actual outages.

[Signal definitions](README.md#early-warning-card) · [Daily rows](replay.csv) · [Evidence register](sources.md)
