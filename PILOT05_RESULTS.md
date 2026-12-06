# Pilot 0.1.5: synthetic qualification

64 seeded synthetic sessions, 256 notified mathematical regimes, 1,099 fresh operand pairs. Six candidate arithmetic operations. Each regime has a unique identifying example; no hidden natural-language inference. All methods independently validate the selected operation against the current example before applying it. Output correctness is checked by a separate reference implementation.

| Arm | Correct | Abstain | Discovery checks | Applicability checks | Reads | Writes |
|---|---:|---:|---:|---:|---:|---:|
| Fresh recomputation | 1099 | 0 | 6594 | 1099 | 0 | 0 |
| Compiled history | 1099 | 0 | 1536 | 1099 | 843 | 256 |
| Strong current-context cache | 1099 | 0 | 1536 | 1099 | 843 | 256 |
| Deliberately wrong history | 0 | 1099 | 0 | 1099 | 1099 | 0 |

The compiled method and strong cache are equivalent in this construction. The 5,058 avoided candidate checks relative to fresh computation must pay for extra reads, writes, and all other lifecycle burdens. With abstract equal unit weight on those four counted categories, fresh costs 7,693 and compiled costs 3,734 (51.46% lower). This is a sensitivity example, not a wall-time or full lifecycle measurement. Execution costs are shared for matched-success arms and not counted. No model or actual Perci router was run in this synthetic stress test. No independent-world confidence interval or cross-domain claim follows.

**Bounded correctness and reuse: PASS. Unique advantage beyond strong caching: NOT ESTABLISHED. General empirical qualification: HOLD.**

Reproduce: node pilot05.js. This test explicitly rules out attributing the same known-context cache behavior to a novel temporal mechanism.
