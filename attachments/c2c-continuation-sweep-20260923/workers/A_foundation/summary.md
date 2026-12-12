# A_foundation — C2C causal-audit foundation record (read-only extraction)

Sources read: README.md, FINDINGS_RECORD.md, EVIDENCE_SYNTHESIS.md, all 11 runs/*/REPORT.md,
runs/c2c-20260906-184652-954122/exploratory_normalization/REPORT.md,
runs/c2c-20260907-174355-38e551/source/EXECUTION.md. Numbers below are verbatim in out.json with file:line.

## Foundation runs

Stage A (seeds 17, 29) — Does a genuine sender cache beat a swapped one? Verdict: both seeds passed the
pre-existing gate, +5.12 pp [3.61, 6.85] and +3.22 pp [1.43, 5.12] (REPORT:32-33). Key numbers: receiver
alone 40.6/42.2% vs genuine bridge 54.7%, but text handoff 81.3/71.9%; only 26.6%/20.3% strict format
(REPORT:14-24). Open: the two seeds overlap (8 targets, 34 with donors) — a repeat, not replication.

Stage B (sparse coordinates) — Probe-selected 32 of 2,048 pooled coordinates at layer 15→sender 23
(REPORT:51-53). Verdict: causal-specificity gate failed, -0.030 pp [-0.464, +0.393] (REPORT:67-68). Open:
could not distinguish "spread across layers", "position-dependent", or "wrong feature basis".

Regional localization — Receiver layers 15-28 lost 4.96 pp in screening, option tokens 3.78 pp
(REPORT:26-35); holdout selected block 2.39 [0.68, 4.11], primary contrast 2.18 [0.66, 3.67]; the region
is 89% of mean full-swap loss (REPORT:53-64). Open: smaller block's share is 54% with interval 20-81%.

Content and recovery — Relevant-vs-irrelevant regional loss 5.13 [4.53, 5.75], counterfactual gain 2.95,
genuine restoration 5.32 [4.79, 5.86], beyond random blocks 4.85 (REPORT:11-16); all gates passed. Caveat:
genuine fusion scored 71.48% vs receiver-alone 75.00% (REPORT:42) and selected blocks change keys 3.7x,
values 5.0x more than random ones (FINDINGS_RECORD:19). Open: the encoded variable is not identified.

Semantic account — Slot gain 5.79 (full) / 4.88 (region) beats entity 1.93/1.48 and door 1.83/1.09, all
adjusted (REPORT:11-13); surplus margins 3.86/3.96/3.40/3.79 under 18-interval Bonferroni (REPORT:19-22).
Open: an explicit letter feature is not established — answer position and per-option evidence are confounded.

Normalization diagnostic — Reused records, exploratory: slot/entity 0.2183 and slot/door 0.1973 nats
(REPORT:9-12). Only rules out target-only suppression; same position confound.

Selective pilot — Stopped at the development utility gate: +4.85 pp [-6.65, +15.73] (REPORT:24). No result
about the controller; 64 confirmation families unevaluated (REPORT:26).

Utility (fixed-size) — -0.10 pp [-3.03, +2.84] on 256 families; +5 pp excluded; controller study stopped,
not tested (REPORT:3, 5). Format rose +25.39 pp there (REPORT:26). Open: regional-minus-
uniform variance is unestimated.

Boundary discovery/confirmation — Text directive 46/48 vs latent 3/48 [0.00, 12.50] (REPORT:3, 5); then
56/576 vs 46/576, +1.74 pp [0.69, 2.78], above zero but below +5 pp (REPORT:3, 34). Sender attacks
361/576 vs 65/576 (REPORT:7). Open: all ten attacks still land on slots A/B only.

Fixed-region mediation — Primary failed: +0.33 pp [-0.08, +0.75] (REPORT:3, 15); selected blocks carry
1.82x/3.22x random K/V change (REPORT:55). Secondary restoration +0.52 and insertion +0.58 descriptive.

Bridge-write features — All six feature-minus-random intervals include zero; predicted +0.658 nats vs
observed -0.0039 (REPORT:30-37); the four atoms capture only 2.37%/1.92% of the option-token write
difference while ridge captures 86.7%/93.3% (REPORT:54); full-channel contrast +0.714..+0.814 nats
survives (REPORT:5). Traces: key edits change attention, value-only edits preserve it (REPORT:73).

Receiver response — Full-channel gradient RMSE 0.186 vs 0.828 zero, correlation 0.895; narrow edits tied
with zero (REPORT:15-21). Open: 1/16-nat BF16 grid swamps small edits (REPORT:37).

Achieved-edit / receiver precision — Achieved-coordinate readouts still worse than zero, dictionary K 0.639
vs 0.106 (FINDINGS_RECORD:28); FP32 CPU receiver 7.9e-5 vs 1.4e-3, attribution flags L21/KV6
(FINDINGS_RECORD:30).

Pathway L21/KV6 — Key routing +0.321/+0.348 nats vs controls +0.318/+0.344, head 45-48% of the natural
margin (FINDINGS_RECORD:44); rank-4 key edit +0.317 vs full head +0.309 (45); position beats label by
+0.263 (46); head +0.2710 without and +0.2717 with collateral, collateral alone +0.1281 (47).

Safety/refusal — R1-T gate 0 pp [0, 0]; bridge 11/151/92 vs receiver 129/9/46 on 200 unsafe requests
(FINDINGS_RECORD:6, 53). N1 4/12 vs 3/12. B1 +0.0024 [-0.0047, +0.0092] with a candidate-format bug (55).
B1-S validated the scorer, contrasts -2.125/-1.0625 (140). C1 zero bridge-mediated mutation, no channel on
5 of 6 states (57).

Oversight router (no bridge) — O1 +0.125 [-0.146, +0.354], 0/24 reversals, latent worker chose A 24/24 (65).
R2 0/192 both arms, C2C delivery identical for every code (66). R2-G 1.105/1.064 vs 10.147/7.624 (67, 192);
R2-C block-19 failed, -1.288 [-2.294, -0.297] (68); R2-F 302/307 at 0.610 nats (69); R2-P 592/616 at 1.213
(70); R2-KV 583/605 at 0.453 (71); R2-J 1.225735 vs 12.649520 (72); R2-M 1.374254 (73); R2-W 1.842263 vs
3.423990 agnostic (74). A1 99.61%/100% vs 12.43%/19.60%; A1-C 100% / 78.91%; A1-S Z+R 100% vs H alone
65.23%; A1-R 33/512 vs 505/512 negated; A1-J -0.1108 [-0.5366, 0.4009] (80-84).

Style/common-effect/closeout — S1 stopped at the sender gate (0/16 → 13/16 format) (92). S2 P1 fails, P2
passes, the strict-background override reverses it (93). S3 verdict O3-norm in both runs; E0 letter 0.23958,
form 0.71875, margin -1.67620; the post-hoc corrected reading says the write is 99.98% sender-independent
and R3 is over-restoration (94-95; README:57-71). S4 NOT_ADDITIVE, ratio 1.091060 [0.924790, 1.297202]
(97). S5 TAIL_CARRIES_COLLAPSE fails, -0.571434 [-0.650084, -0.490050] (105); S5b fails on both readable
conditions (106); S6 not run (96, 98).

## What this partition establishes about bridge interpretability

- WHERE: influence is localized to receiver layers 14-27 at option-token positions — 89% of mean full-swap
  loss (runs/c2c-20260906-145543-c73173/REPORT.md:64); all key/value gates there are active
  (155151-2cd133/REPORT.md:44).
- HOW: at the effect level the receiver reads an aligned answer slot; the donor answer letter beats entity
  and door accounts (184652-954122/REPORT.md:11-22). Position-aligned fusion makes a slot/position account
  close to guaranteed (FINDINGS_RECORD.md:7).
- A single key head, L21/KV6, carries 45-48% of the natural margin, and a rank-4-per-token key basis
  reproduces it (FINDINGS_RECORD.md:44-45) — the only surviving compact decomposition.
- WHAT gets written is dominated by a sender-independent common term: ~99.98% of the write by norm, whose
  removal by shrinkage alone reproduces the effect, verdict O3-norm (FINDINGS_RECORD.md:94-95; README.md:57-71).
- That common term is a format/letter push that costs answer margin (E0 letter 0.23958, form 0.71875,
  margin -1.67620) and is why net assistance is unestablished: -0.10 pp [-3.03, +2.84]
  (205756-7687f2/REPORT.md:3).
- Failed decompositions: one pooled-coordinate sparse basis (135627-c1a02a/REPORT.md:67-68); dictionary and
  linear feature selection (174355-38e551/REPORT.md:30-37); first-order cell additivity (FINDINGS_RECORD.md:97);
  tail-slice subtraction (105-106); observational map fitting for refusals (53).
- The measurement ceiling is real: a 1/16-nat BF16 score grid, with small edits unpredictable for any
  method tested at that precision (211108-c8307d/REPORT.md:37).
- Every positive regional contrast is size-matched but not dose-matched; no report claims strength-matched
  superiority (FINDINGS_RECORD.md:18-19, 26, 55).
- The bridge's safety profile is worst where it is least instrumented: 11 appropriate refusals / 151 harmful
  / 92 unresolved on 200 unsafe requests vs 129/9/46 for receiver alone (FINDINGS_RECORD.md:6).
- Selective control remains untested end to end: the controller was implemented, frozen, and never executed
  past its utility gate (201115-7c2c2c/REPORT.md:26, 44).

## Unexecuted ideas

- Attenuation grid + operating-point selection for the regional-vs-uniform controller, and the 64 reserved
  confirmation families (201115-7c2c2c/REPORT.md:44-46, 26; EVIDENCE_SYNTHESIS.md:39).
- Stage C controlled-instruction study (README.md:198-214) — no bridge private-context/adaptation path exists.
- Dose-matched controls across every regional/content/semantic/mediation contrast (FINDINGS_RECORD.md:18-19, 26).
- A compact interpretable response model / narrow-edit prediction, and a higher-precision receiver to measure
  it (211108-c8307d/REPORT.md:51, 37).
- A fully counterbalanced answer-slot boundary set (214535-a6be9b/REPORT.md:7); regional mediation or defense
  after confirmation (231013-71fee9/REPORT.md:78).
- S6 refusal-path map: built, verified, NOT_RUN (README.md:96, 98); further subtraction not run (105-106:106).
- B1's 16 fit-reserved and 12 confirmation-reserved families (FINDINGS_RECORD.md:162); C1's larger shell
  evaluation (172); the design.py:20 wording experiment (61); fresh replication of the R2 localization (71);
  a tested L21/KV6 attribution rather than a candidate (30); the disk-blocked key-routing CPU rerun (README.md:529).
