# General conditional theory of cumulative computation
James Paul Jackson | Research extension v0.2 draft

## 1. Arbitrary tasks, histories, and cost

Let X_t be the task, E_t the environment, H_{t-1} the available verified mathematical history, and F_t the fresh reference cost to attain a fixed correctness target. These may be random, nonstationary, and dependent. The archive chooses a candidate procedure using only information available before its evaluation. Every released answer must satisfy a current, sound mathematical verifier; unavailable or failed applicability requires fallback or abstention.

For a common resource unit, let D_t be the entire realized cost of the cumulative method for task t, including unsuccessful selection, discovery, verification, execution, retrieval, and fallback. Let S_N be additional lifecycle costs not allocated to tasks (setup, storage, maintenance, and invalidation). All costs are nonnegative; do not double count. Fix an identical outcome target and charge failures, including the cost of reaching the target by fallback. A censored task without a known cost-to-target cannot be treated as a cheap success.

Define G_N = sum_{t=1}^N (F_t-D_t) - S_N.
For positive C_ref=sum F_t, A_N=G_N/C_ref=1-C_cum/C_ref.

**Theorem 1 (pathwise criterion).** On every realized sequence with finite, matched costs, cumulative computation improves total cost if and only if G_N>0. No stationarity, independence, recurrence or perfect routing is required. Proof: subtract the total cost expressions.

## 2. Uncertain applicability and failed transfer

Condition on available information I_t. A candidate is usable with conditional probability q_t. Let a_t be its expected full cost on success, b_t its expected full cost on failure including fallback. Let f_t be the conditional expected fresh cost, and m_t the expected incremental maintenance burden (allocated setup separately). All conditional means are finite. By total expectation,

g_t = f_t - [q_t a_t + (1-q_t)b_t + m_t].

If b_t>a_t, g_t>0 exactly when
q_t > (b_t + m_t - f_t)/(b_t-a_t).

If b_t=a_t the condition is f_t>a_t+m_t independent of q_t. If b_t<a_t, the inequality reverses. Thresholds outside [0,1] must be interpreted literally; they need not be feasible. The success and failure costs are conditional on their respective events, not unconditional means.

**Theorem 2 (finite-horizon expected savings).** If S_N is the remaining setup burden after allocating m_t consistently, expected net savings equal sum E[g_t] - E[S_N], by the tower property and linearity of expectation. This does not require independent tasks or stationary success probabilities. Positive expected savings need not imply positive savings on every realized sequence.

Special case: f_t=F, a_t=R, b_t=F+H, m_t=M gives the v0.1 condition with explicit setup S/N. An advisory selector may compare g_t to zero for a one-task choice, but that does not establish global optimality when choices alter future experience.

## 3. Correctness and uncertainty

**Theorem 3 (conditional correctness).** If the current verifier is sound over the admitted mathematical domain, each released answer is correct by implication, regardless of how its candidate was generated. Abstention is not correct completion. For an imperfect verifier, suppose each task has conditional probability of releasing an incorrect answer at most epsilon_t, given the actual prior history, with deterministic bounds epsilon_t. Then P(any incorrect release by N) <= min(1,sum epsilon_t), by the tower property and union bound. No independence assumption is needed. Empirical estimates of verifier error are not proofs of those conditional bounds.

## 4. Multiple resources

Let cost vectors lie in R_+^d (e.g., model tokens, CPU time, storage byte-seconds). Define G_N componentwise. Cumulative computation Pareto-improves the reference exactly when all components G_N>=0 and at least one is strictly positive, under matched outcome quality. For a fixed nonnegative price vector w, weighted savings equal w dot G_N. Nonnegative savings for all nonnegative price vectors are equivalent to componentwise nonnegative savings: sufficiency follows from summing nonnegative products; necessity follows by selecting a coordinate vector for any negative component. This prevents a token saving from being mistaken for universal resource savings. Costs with zero reference denominator must be reported as absolute differences, not ratios.

## 5. Impossibility and falsification

No unconditional strict advantage over all references and workloads follows. Consider a workload where the reference already uses a correct zero-discovery-cost procedure for each task, and both systems incur the same execution and verification cost. Any positive archive overhead makes cumulative computation worse; zero overhead ties. More generally, if history has no applicable information, reuse can impose only extra costs in a model with the same baseline solver. Thus positive universal strict savings are false, even if evidence is perfectly retained.

## 6. Empirical qualification

The existing examples establish only bounded feasibility and a counted selection-operation reduction. The real observational Perci history is not a randomized comparison. To validate the general hypothesis, use chronological held-out benign mathematical task families, frozen variants of the same solver, independently verified output, exact-cache and context-aware expert comparators, and a shuffled-history control. Include setup, storage, verification, failed reuse, fallback, and maintenance. Replicate across models and domains of mathematics. Report per-resource savings, paired uncertainty at independent family/session level, and censored outcomes. Preregister the minimum acceptable correctness and costs before evaluation.

The statements here are general accounting and conditional correctness results, grounded in standard probability and cost reasoning. They are not a claim of new fundamental complexity theory, nor a measured universal speedup. Prior art includes memoization, self-adjusting computation and explanation-based generalization, as referenced in the original white paper.

Related: [conditional theorem](CONDITIONAL_THEOREM.md), [original white paper](whitepaper.md), [pilot 0.1.4](PILOT04_RESULTS.md).

Status: mathematical conditional framework established; general empirical performance and novelty remain open.
