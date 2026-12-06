# Pilot 0.1.1 results: HOLD

All 12 planned requests completed on the locally served Qwen4-35B-A3B Q4_K_M model. All ended at the registered 160-token output cap, without the requested answer marker.

| Arm | Exact answers | Input tokens | Output tokens | Total tokens | Sum request seconds |
|---|---:|---:|---:|---:|---:|
| Fresh | 0/4 | 272 | 640 | 912 | 24.015 |
| Provided procedure | 0/4 | 398 | 640 | 1038 | 22.953 |
| Fixed expert | 0/4 | 398 | 640 | 1038 | 22.985 |

All twelve responses ended with finish_reason=length. No cache tokens were reported. The provided procedure increased input costs by 126 tokens (13.82% of fresh total cost); this is not a comparison at matched successful quality. The examples were unique; there were no exact-input cache hits by design. Procedure and expert arms used the same hand-authored verified hint, not Perci-selected or passively learned procedures. No temporal-selection effect is identified.

The first failure was response-budget adequacy. Fix the response format and establish fresh baseline competence before registering a new campaign. Do not rerun or replace these scored cases. This pilot is not evidence of token savings or a disproof of the general theory. It is an observed failure of the registered inference protocol. The full synthetic receipts are provided.

Reproduce the run using pilot.py with a compatible local server; existing result receipts are not overwritten. The initial white paper remains unchanged.
