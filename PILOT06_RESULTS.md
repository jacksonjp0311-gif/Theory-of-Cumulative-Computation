# Pilot06: varied evidence and held-out catalog families

This exploratory synthetic comparison uses 64 seeded sessions, 256 notified regimes, 1,536 queries, and all 81 positive operand-pair signatures in a 1..9 demonstration grid. Each regime reveals six sequential demonstrations of an unknown arithmetic operation from a fixed six-operation catalog. The final two regimes of every session use catalog families not seen in the initial two. This is not open-ended discovery of procedures: all candidate functions are available in advance.

| Method | Exact answers | Abstentions | Candidate tests | Verification checks | Reads/writes |
|---|---:|---:|---:|---:|---:|
| Recompute from full current evidence | 1352/1536 | 184 | 14008 | 5073 | 0/0 |
| Incremental history | 1352/1536 | 184 | 3031 | 5073 | 1536/1536 |
| Strong incremental cache | 1352/1536 | 184 | 3031 | 5073 | 1536/1536 |
| Deliberately wrong history | 0/1536 | 1536 | 3031 | 1546 | 1536/1536 |

All 1,352 released answers in each successful arm matched an independent reference. The 184 ambiguous instances abstained. Held-out catalog families yielded 637/768 correct in each matched arm. The wrong-history control also maintains the current candidate set, so ambiguity detection is charged instead of supplied free.

On equal abstract weights, the counted cost of fresh recomputation is 19,081, versus 11,176 for either incremental method (41.43% lower). Actual CPU cost, storage bytes, and model tokens are not measured, and full cost-to-target is unknown for abstained instances. No model or actual Perci router ran. The history and strong adaptive cache methods are equivalent: both maintain the intersection of surviving candidates. There is no evidence for a distinct temporal-learning advantage.

**Bounded incremental reuse: PASS on matched coverage. General empirical qualification: HOLD.** This is a useful negative result for the claimed distinction from existing incremental caching.

Reproduce with `node pilot06.js`. Earlier evidence remains unchanged.
