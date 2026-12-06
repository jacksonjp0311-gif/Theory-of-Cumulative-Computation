# The Theory of Cumulative Computation
## Temporal Routing, Verified Experience, and the Economics of Reusable Intelligence
James Paul Jackson | Research draft v0.1.0 | 6 December 2026

### Abstract
Computational systems routinely discard the procedural evidence generated during successful work. We propose cumulative computation as a framework for measuring whether a frozen solver can use verified experience to reduce the cost of future tasks. Unlike exact-result memoization, the proposed mechanism transfers procedures across different inputs. The initial observational case study comprises 14,798 parsed ledger events from 243 Perci sessions. Among 334 mathematical verification records, 333 distinct tool-and-input combinations were observed. This establishes the existence of a substantial recorded history, not the causal effectiveness of temporal transfer. We derive a lifecycle cost condition and propose a matched, chronological evaluation. No token savings or universal speedup are claimed.

### 1. Introduction
A computation can produce both its immediate result and evidence about how that result was obtained. If a later task shares a verifiable structure, the prior work may be useful even when the input is different. We distinguish three objects: the answer, a checkable certificate, and a reusable procedure. A receipt commits to historical data; it is not automatically a certificate of correctness, nor does it grant authorization for later work. The research question is whether accumulated experience improves future cost-to-target.

### 2. Formal framework
Let task x_t have a correctness predicate V_t(x_t,y), a fixed target quality, and a resource budget. Let E_t be the archive of earlier, independently checked mathematical procedures and their domain assumptions. A procedure p is a candidate mapping from a valid input to an answer. Admission requires an explicit applicability predicate A_p(x_t), a current verification predicate V_t, and a fresh check of any relevant assumptions. The archive is not assumed to contain all necessary dependencies. If applicability fails or verification cannot establish the required quality, fall back to the fresh solver or abstain.

Temporal routing is the selection of an already available mathematical procedure using prior benign task history. It is advisory: no previous permission verdict, external action, or unverified conclusion is carried forward. The model weights may remain fixed while the available library changes.

### 3. Lifecycle accounting
Use the author's earlier Learning Amortization metric, C_R as reference cost, C_L as cumulative learner cost:
A_N = 1 - C_L(N)/C_R(N), for C_R(N)>0.
Costs include acquisition, checking, storage, retrieval, maintenance, execution, fallback, and the cost of unsuccessful candidates. report token counts, wall time and compute separately. Compare only at matched quality and count abstentions and censored runs.

Proposition 1 (break-even). Suppose fresh work costs F>0 per task; an archived procedure costs R on an applicable successful task, while a miss costs F plus H, with additional per-task overhead M and one-time setup S. For N tasks and k successful transfers, total learner cost equals S+kR+(N-k)(F+H)+NM. Therefore net saving equals k(F-R)-(N-k)H-NM-S. Cumulative computation saves resources precisely when this expression is positive. Proof: subtract learner cost from NF and rearrange. If q=k/N, the per-task expected saving is q(F-R+H)-H-M-S/N. For F-R+H>0 the break-even transfer rate is (H+M+S/N)/(F-R+H). This is a conditional accounting identity, not a claim that any particular architecture reaches the threshold.

Proposition 2 (no universal gain). If every task is outside the library's verified applicability domain, k=0 and net saving is -NH-NM-S. Any positive overhead makes the mechanism worse than fresh computation. Thus accumulation alone cannot guarantee efficiency.

Proposition 3 (conditional correctness). If each released answer satisfies a sound current verification predicate, and the required correctness is logically implied by that predicate on the admitted domain, then transferred answers satisfy the same correctness requirement. Proof: apply the implication to each released answer individually. No independence assumption is required; this does not guarantee completeness, validator soundness outside the domain, or performance.

### 4. Observational case study: Perci
A local aggregate scan on 6 December 2026 counted 243 JSONL session ledgers, 8,557,928 bytes at initial enumeration and 14,798 parsed records. Time coverage was 18 October 2026 12:15:04 UTC to 6 December 2026 15:38:03 UTC. All scanned lines parsed. Recorded outcomes: 5,542 pass; 9,070 abstain; 135 fail; 51 error. These are heterogeneous tool verdicts, not model accuracy estimates. The documented ledger format includes tool, timestamp, input/output hashes and chained receipt identifiers; the scan did not cryptographically validate all chains. No raw receipt contents, policy details, prompts or identifiers are published.

Of 334 mathematical verification records, 333 distinct (tool, input hash) keys were observed. One repeated group had identical output hashes, giving one repeat occurrence beyond the first. Within this limited subset, raw exact repetition accounts for 1/334 (0.299%) of events. Different hashes do not establish semantic novelty, and identical hashes are not sufficient to authorize reuse. No token ledger was available. These findings motivate testing cross-input procedural transfer, rather than asserting it has already occurred.

A user-supplied Aperture report described 800 byte-identical Qwen4 capture files and 60 verified Qwen3.6 capture files after adapting the earlier Pallium procedure. This is an illustrative report of reuse, not a controlled attribution to Perci's router; the underlying data were not independently audited for this paper.

### 5. Proposed experiment (not yet run)
Use a fixed library of benign mathematical procedures (rational arithmetic, linear systems and polynomial identities), frozen solver and independent exact validators. Generate task families with held-out operands, changed representations, and unrelated families. Split by chronological session and family before fitting. Compare (A) fresh solver, (B) exact key cache, (C) verified reusable procedure library, (D) library with history ordering shuffled, and (E) a fixed expert dispatcher as a strong baseline. All arms use identical correctness predicates, budgets and fresh authorization; no security policy reuse or external actions. Log tokens, time, acquisition/check/retrieval/storage costs, fallback, accuracy and abstentions. Include validation of altered or stale procedure assumptions. Report paired differences by independent family/seed, with confidence intervals and failures. Predeclare quality noninferiority, savings threshold, and sample size before collecting outcomes. Claim transfer only if C exceeds both B and E at matched quality on genuinely held-out inputs. A temporal contribution requires C to exceed D. Observational data alone cannot identify causality.

### 6. Prior art and novelty boundary
The closest foundations include explanation-based generalization (Mitchell, Keller and Kedar-Cabelli, 1986), which derives transferable knowledge from explanations, and self-adjusting computation (Acar et al., 2009), which reuses computational traces while adapting to changed inputs. Classical memoization and speedup learning also address reuse and its overhead. The author's Learning Amortization research already formalizes full lifecycle cost-to-target and break-even. The proposed contribution is a synthesis and operational measurement program for passive evidence accumulation and temporal procedure transfer in frozen-model workflows. Priority and novelty are not established; this is not a claim of a new general complexity law.

### 7. Conclusion
The observed ledgers demonstrate that ordinary tool use can generate a persistent evidence record. The stronger hypothesis is that a validated procedural archive and temporal selection make later computation cheaper without reducing correctness. The mathematical conditions specify when that is possible and when the approach loses. The controlled evaluation remains open.

### References
1. James Paul Jackson, Learning Amortization, https://github.com/jacksonjp0311-gif/learning-amortization
2. Mitchell, Keller, Kedar-Cabelli (1986). Explanation-Based Generalization: A Unifying View. Machine Learning 1, 47-80. https://doi.org/10.1023/A:1022691120807
3. Acar et al. (2009). An Experimental Analysis of Self-Adjusting Computation. https://www.cs.cmu.edu/~guyb/papers/ABBHT09.pdf
4. Acar, Blume, Donham. A Consistent Semantics of Self-Adjusting Computation. https://arxiv.org/abs/1106.0478

### Status
Observational evidence: preliminary. Conditional mathematical derivations: stated with assumptions. Scientific qualification: OPEN. Token savings: unmeasured. Worldwide priority: unverified.

