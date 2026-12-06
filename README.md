# THE THEORY OF CUMULATIVE COMPUTATION

**Temporal Routing, Verified Experience, and the Economics of Reusable Intelligence**

James Paul Jackson | Research program | v0.2 conditional framework

> Computation should leave behind more than an answer. It should leave behind evidence that makes future computation cheaper, when that evidence remains applicable.

## What the data says

| Observation | Count |
|---|---:|
| Recorded events | **14,798** |
| Session ledgers | **243** |
| Mathematical checks | **334** |
| Distinct mathematical inputs | **333** |
| Repeated mathematical input occurrences | **1** |

The records were observed across October 18 to December 6, 2026. These are counts of tool verdicts, not token savings or accuracy.

## The research question

Can ordinary tool use accumulate independently verified mathematical procedures that transfer to genuinely new tasks at lower cost?

```math
A_N = 1 - \frac{C_L(N)}{C_R(N)}
```

The framework charges acquisition, validation, retrieval, maintenance, execution and fallback. It requires matched correctness and compares against exact caching and a fixed expert baseline. The theory does not assume that more experience necessarily leads to cheaper computation.

## General mathematical framework

[**Read the general theory**](GENERAL_THEORY.md) · [Conditional proof](CONDITIONAL_THEOREM.md)

For uncertain reuse, the expected per-task gain is

```math
g=F-[qR+(1-q)B+M]
```

Positive gain requires avoided discovery costs to exceed failed reuse and maintenance costs. The theorem applies conditionally to changing, dependent task sequences and multiple resources; it does not promise universal acceleration.

## Latest bounded experiment

| Method | Exact results | Candidate checks | Applicability checks | Reads / writes |
|---|---:|---:|---:|---:|
| Fresh recomputation | 1,099/1,099 | 6,594 | 1,099 | 0 / 0 |
| Compiled history | 1,099/1,099 | 1,536 | 1,099 | 843 / 256 |
| Strong context-aware cache | 1,099/1,099 | 1,536 | 1,099 | 843 / 256 |
| Wrong history | 0/1,099; all abstained | 0 | 1,099 | 1,099 / 0 |

The constructed benchmark covered 64 synthetic sessions and 256 notified contexts. At equal abstract operation weights, compiled reuse reduced the counted cost by 51.46% relative to repeated discovery. The strong cache matched it exactly. This does not measure wall-clock savings, real-world temporal routing, or model-token savings.

[Latest results](PILOT05_RESULTS.md) · [Reproducible benchmark](pilot05.js) · [Raw aggregate output](pilot05_results.json)

### Real-model pilots

- [v0.1.1](PILOT_RESULTS.md): output budget gate failed.
- [v0.1.2](PILOT02_RESULTS.md): fresh correctness gate failed.
- [v0.1.3](PILOT03_RESULTS.md): exact arithmetic routing passed; fixed dispatcher tied.
- [v0.1.4](PILOT04_RESULTS.md): bounded changing-context reuse passed; general qualification held.

## Read the research

- [White paper](whitepaper.md)
- [Original v0.1.0 PDF edition](whitepaper.pdf)
- [Anonymized aggregate evidence](evidence.json)
- [Reproducible accounting checks](verify.py)

**Status:** research draft; token savings and causal transfer remain unqualified. No raw commands, identifiers or permission data are included.

