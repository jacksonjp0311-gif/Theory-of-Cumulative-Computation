# Pilot05 stronger comparator audit

Every identifying example in pilot05 uses (3,8). The six candidate operations have distinct outputs 11,24,1,3,8,5. A fixed dictionary from these values to procedures therefore selects a valid route without session history.

Independently reproduce the same seeded 64-session workload with `node pilot05_fixed_comparator.js`. The fixed dictionary completed 1,099/1,099 tasks correctly, with 1,099 current applicability checks, 1,099 dictionary reads, six setup evaluations and six writes.

Under the same equal-unit accounting convention:

| Method | Counted cost |
|---|---:|
| Fresh discovery | 7,693 |
| Compiled history / context-aware cache | 3,734 |
| Fixed dictionary | 2,210 |

The fixed comparator uses 40.81% fewer counted operations than compiled history. It preserves correctness on these inputs, including changing notified regimes, because the signature is unique and the verifier is applied afresh. This does not measure runtime, prove a general dominance claim, or invalidate the conditional cost identities. It narrows the interpretation of pilot05. A stronger next evaluation must vary identifying examples and test genuinely held-out mathematical procedure families, rather than reuse a single fixed signature. The old evidence is preserved.
