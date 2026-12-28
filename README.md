# Gulf security and travel risk

**Transit brief · 28 December 2026 – 27 March 2027 · tabletop exercise**

An Indian business traveller has a single ticket from Hyderabad via Dubai to London with a two-hour connection. Should the travel desk keep the booking, review alternatives or pause release? The exercise considers a hypothetical departure on each of 90 dates. All flight conditions are synthetic. Do not use this exercise to clear actual travel.

**Decision in the base case** — Keep a changeable booking and identify an alternate connection outside the affected airspace. Confirm both legs with the carrier before departure. Place an immediate hold on a confirmed suspension or cancellation. Verify transit eligibility, connections, capacity and cost before accepting a substitute routing.

[Escalation timeline](TIMELINE.md) · [12 graded references](sources.md) · [Scenario inputs](scenarios.json) · [Decision logic](risk.py) · [270 daily decisions](replay.csv)

The [separate US transit brief](transit-brief.md) explores an itinerary with no fixed connection time. All calculations below apply to the London itinerary only.

## Judgement over 90 days

Classify the period by the most disruptive event affecting this itinerary. These are relative judgements with low to moderate confidence. The number of days in a constructed scenario cannot estimate the chance it occurs.

| Scenario | Relative likelihood | Consequence and reasoning | What changes the judgement |
|---|---|---|---|
| Routine pressure | Most likely | Holiday congestion may narrow a connection. The May resumption and December capacity outlook favour continued service (S02, S06). | Repeated cancellations across carriers weaken this case. |
| Rolling disruption | Plausible | A missed connection or overnight stay is possible. Selective resumptions and onward restrictions can leave gaps even with the airport open (S01, S04, S05). | Two normal departure banks and reconfirmed seats reduce concern. |
| Regional suspension | Less likely, highest impact | Travel may slip by days. March shows a severe shock is possible (S01, S07, S11, S12). Regional warnings alone do not demonstrate an imminent closure (S03, S08–S10). | A current authority notice affecting the route overrides the baseline immediately. |

## Early warning card

| Signal | Inclusive trigger | Who checks and when |
|---|---|---|
| I1 | One confirmed authority or airport closure affecting either leg | Duty analyst on notice, then every 30 minutes |
| I2 | Carrier cancels either booked leg | Booking desk at 24 hours, 6 hours and before departure |
| I3 | At least 10% cancelled among scheduled DXB departures in the next six hours, minimum 20 flights | Analyst hourly, counting each operating flight once, excluding duplicate codeshares |
| I4 | Inbound delay of at least 45 minutes | Desk on every estimate change. This leaves at most 75 minutes on the assumed schedule. Verify the actual minimum connection. |
| I5 | One newly escalated official advisory relevant to travel on this route | Security lead on each update. Check traveller applicability and effective dates. |

**HOLD** if I1, I2 or both I3 and I4 fire. Stop automatic release and seek a decision from the duty manager. **REVIEW** for any other signal. Contact the carrier and assess alternatives within 30 minutes. **MONITOR** otherwise. Binding restrictions and local instructions always take precedence. Missing or stale observations require manual review. The engine rejects invalid values and assumes a human has checked freshness.

The replay evaluates individual snapshots. A human must close an active case after verifying reopening, both legs and traveller acknowledgement. A later MONITOR row cannot release a prior hold.

## Reproduce and challenge the decision

Run from this folder with Python 3.10+ and no additional packages.

~~~sh
python risk.py
python timeline.py
python risk.py --threshold 5
python risk.py --threshold 15
python -m unittest -v
~~~

| Scenario at 10% | Monitor | Review | Hold |
|---|---:|---:|---:|
| Routine pressure | 89 | 1 | 0 |
| Rolling disruption | 85 | 3 | 2 |
| Regional suspension | 80 | 4 | 6 |

On day 63 in the routine case, two of forty flights are cancelled and the inbound flight is 45 minutes late. A 5% trigger adds a hold. At 15%, five review days disappear across the other two cases while their hold counts stay unchanged. The 10% choice balances those two operational costs in this sample. Validation would require a timestamped historical schedule and actual missed connections.

The [input](scenarios.json) uses one-based inclusive day ranges. Unlisted days inherit the baseline. Generate a separate CSV with `python risk.py --csv trial.csv`. For a real briefing, refresh all rolling sources, especially S03 before its expiry inside the horizon.

## Reviewer exercise

[Would you hold a connection?](REVIEW.md) Follow the evidence, challenge one assumption and document your decision.
