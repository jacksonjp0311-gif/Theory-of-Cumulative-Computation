# Pilot v0.1.3: routing wiring PASS, theory HOLD

Six new arithmetic cases were completed in each of three arms. Every answer was independently checked using a different arithmetic implementation.

| Arm | Correct | Model tokens |
|---|---:|---:|
| Qwen4 procedure selection | 6/6 | 402 |
| Verified demonstration history lookup | 6/6 | 0 |
| Fixed expert dispatcher | 6/6 | 0 |

The model selected the method correctly on every case. Deterministic execution and independent checking eliminated the arithmetic errors seen in prior pilots. The lookup also matched the fixed expert. This demonstrates a working bounded procedure selection and verification pipeline with zero inference tokens on known explicit task labels, but not a unique advantage of learned history: the fixed dispatcher is equally effective. The historical map was seeded by the expert using three verified examples; no actual Perci temporal router was invoked. No acquisition, storage, or maintenance cost is converted into model tokens; zero inference tokens is not zero computational cost.

Next study: held-out natural-language task variants and changing mathematical workflow contexts, with chronological training demonstrations, fixed and shuffled-history controls, all lifecycle costs, and independent applicability checks. The initial white paper and earlier failed pilots are preserved.
