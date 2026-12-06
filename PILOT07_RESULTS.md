# Actual Perci temporal router: isolated mathematical sequence pilot

Perci v0.11.8 was exercised with a temporary, independent profile containing only synthetic mathematical workflow labels. Three arithmetic families (sum, product, gcd), twelve training sequences, 36 recorded steps. The arithmetic demonstrations and held-out operands were independently checked. No original user ledger was used or altered.

The real temporal router predicted the correct family-specific verification step on all six held-out operand cases (three distinct routing contexts, two repeats per context). A second-order fixed lookup constructed from the same training mapping would also score 6/6; a constant first-order majority baseline scores 2/6. Training took 0.93 seconds including process startup; individual actual router requests took approximately 20–37 ms including CLI startup. No language-model inference occurred. The verifier remains independent.

On a deliberately unfamiliar mathematical context, Perci returned a global back-off suggestion rather than a family-specific prediction. The suggestion must be treated as low-specificity guidance, not a verified procedure. Future mathematical evaluation should distinguish seen-context accuracy, novel-context abstention/coverage, and calibration. Do not infer safe applicability from prediction confidence.

**Actual router wiring PASS; distinctive advantage and general lifecycle amortization HOLD.** No installation changes, policy decisions, or external actions were involved in the isolated test. The labels themselves identify the family, and the model did not receive raw operands. This does not demonstrate transfer of newly learned mathematical functions or automatic workflow discovery.

Reproduce using the installed Perci binary and `python pilot07.py`. The program creates an independent temporary profile; it does not replace the installed configuration.
