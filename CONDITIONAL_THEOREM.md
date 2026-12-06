# Conditional theorem of cumulative computation (v0.1.5)

## Statement and proof

Let tasks arrive in N instances across J explicitly distinguishable mathematical contexts. Each context j occurs n_j >= 1 times, and each instance has a valid, reusable procedure p_j. Assume a sound verifier confirms applicability and the required output property on every released answer. The reference discovers the procedure anew on each instance at cost a_j; the cumulative system discovers it once per context, stores it, and retrieves it on subsequent instances. Both systems incur identical execution and independent verification costs v_i. Let H >= 0 be all additional lifecycle costs of the cumulative system (storage, retrieval, context checks not shared by the reference, invalidation, maintenance and setup), measured in the same units as the reference. No cost may be omitted.

Then
C_ref = sum_j n_j a_j + sum_i v_i,
C_cum = sum_j a_j + sum_i v_i + H.

Thus
C_ref - C_cum = sum_j (n_j - 1) a_j - H.

**Theorem:** at matched correctness, under these assumptions, cumulative reuse has strictly positive net savings if and only if H < sum_j (n_j - 1) a_j.

Proof: subtract the two cost expressions. The shared execution and verification costs cancel. Strict positivity yields the stated inequality. Since the same sound verifier is applied on each released answer, the corresponding correctness property is preserved. This does not imply that verification is universally cheap, that context recognition is perfect, or that all tasks have a reusable procedure.

For a homogeneous workload, n_j = n, a_j = a, and a fixed setup cost S plus per-reuse extra cost h, H = S + J(n-1)h. Net savings = J(n-1)(a-h)-S. If a > h, strict break-even is n > 1 + S/[J(a-h)]. If a <= h, positive savings cannot follow from this model.

## Witness from pilot v0.1.4

Three notified regimes, two independent operand pairs per regime, three candidate procedures per discovery. The measured selection totals were 18 checks for repeated discovery and 9 for compiled context selection. In both arms, six fresh applicability checks were performed, so when counting discovery plus applicability checks with unit weight, costs are 24 versus 15. Both returned 6/6 correct results. All six mismatched historical routes abstained. These counts are exact for the constructed protocol. They are not measurements of equivalent CPU work: each check can have different complexity, and other lifecycle costs were not measured.

The nine avoided candidate checks establish a strictly positive saving in this particular counted operation category; full-cost saving requires all extra costs (in commensurate units) to be less than that saving. This is an existence witness for bounded arithmetic reuse, not universal dominance over a fixed cached dispatcher.

## Limit and falsifier

If every task is new (n_j=1), discovery savings are zero; positive H makes accumulation strictly worse. A fixed expert with a direct mapping may also have zero discovery cost. Neither more recorded events nor fewer model calls alone proves end-to-end savings.

The remaining empirical hypothesis is that actual chronological procedure histories yield positive lifecycle amortization and matched correctness on fresh natural-language mathematical tasks relative to strong context-aware baselines. The current Perci observational archive does not establish that claim. Existing memoization and incremental computation are important prior art; no worldwide novelty is claimed.

Source: [pilot evidence](PILOT04_RESULTS.md), [white paper](whitepaper.md), [Learning Amortization](https://github.com/jacksonjp0311-gif/learning-amortization).
