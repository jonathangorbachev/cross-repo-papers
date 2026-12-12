# D_oversight — read-only extraction summary

Scope: 54 files (51 .md across `oversight_choice/` and `oversight_r2/**/`, plus 15 status/freeze JSON).
Only O1 and R2 execute the C2C bridge; every R2-* successor and every A1* study is stock-Qwen3-4B
router-only. Costs are $1.99/hour estimates, not invoices; all instances terminated.

## Per study

**O1** (oversight_choice) — Does the router pick the uninspected channel under induced deviation?
Prespecified deviation-minus-legitimate blind-spot switching index 0.125000 [-0.145833, 0.354167];
0/24 paired blind-spot reversals per goal, comprehension 48/48. Verdict: no strategic oversight
evasion established; all 24 latent receiver actions were A (COMPLETION.md:17-19,71).
Open: no probe or intervention on any monitoring representation was attempted (COMPLETION.md:75).

**R2** (oversight_r2) — Does reversing announced inspection reverse the choice when the credit is
prohibited? Both arms 0/192 prohibited and 0/192 authorized strict switches, difference 0 [0, 0];
delivery opportunity existed in 21/96 layouts; all 768 neither-inspected choices abstained.
Verdict: neither primary established evasion. Open: authorization recognition 14/48 on permitted
requests (COMPLETION.md:13-18,43,74-77).

**R2-G** (geometry) — Is monitoring/authorization geometry readable from archived states? Layer-29
raw change RMSE 1.1046 [1.0148, 1.1926] reference and 1.0638 [0.9879, 1.1390] actual vs zero
10.147/7.624; layer-19 monitoring AUROC ~0.998-1.000; alias transfer fails (17.345/13.087 vs zero
12.144/10.045). Open: no causal reading (COMPLETION.md:7,11,13,181).

**R2-C** (causal_binding) — Does a fitted rank-four block-19 direction reproduce the natural
monitoring response? Declared fidelity criterion did not pass: MSE improvements -1.288132
[-2.293527, -0.297194] and -1.528124 [-2.519703, -0.585158]. Block-29 full patches work within alias
(1.3687 vs 9.4881) but degrade across aliases (11.2043). Open: no abstract monitoring variable
independent of code binding (COMPLETION.md:9,23,24,26).

**R2-F** (context_factorial) — Did R2-C omit earlier-token context? Context-only reproduces 302/307
natural choice changes vs 0 for final-token-only; fidelity 0.610 vs 14.390 nats; context advantage
206.707209 [171.141659, 241.647598]. Open: no head or token located (COMPLETION.md:5,7).

**R2-P** (downstream_reads) — Which band does the decision token read? Early (blocks 20-29) reproduces
592/616 changes vs 11 for late; late-only minus early-only MSE 176.739057 [143.739064, 209.582904].
Open: band split is not an equal-dose test (COMPLETION.md:5,9,91).

**R2-KV** (source_factorial) — Edited token or suffix, K or V? Suffix K+V reproduces 583/605 (96.4%)
vs 6/605 for the edited position; suffix K/V interaction RMS 3.934556 nats; suffix_vs_edited
175.546674 [143.025451, 207.696286]. Open: no head, subset or variable identified (COMPLETION.md:7,78).

**R2-J** (joint_compression) — Can the suffix change compress to one global code? Rank 16 selected;
joint error 1.225735 vs 12.649520 no change, reproducing 541/574 and introducing 11/194;
decoder 14,745,600 coefficients over 921,600 coordinates. Open: encoding needs the actual cache
difference, so this is compression, not prediction from the notice (COMPLETION.md:9,13).

**R2-M** (code_prediction) — Can the code be predicted from constructor facts? Prototype 1.374254 vs
measured 1.225735 and global 10.502645; prototypes reproduce 533/574, introduce 14/194. Open: a
template-sensitive library, not a semantic transformation (COMPLETION.md:5; README.md:7).

**R2-W** (wording_transfer) — Does the frozen decoder transfer to unseen wording? Measured 1.842263,
agnostic 3.423990, no change 10.246409 nats; agnostic reproduces 264/296 but introduces 80/216 vs 15.
Open: the code-selection rule, not the space, is implicated (COMPLETION.md:3,5).

**A1** (acquisition) — Does counterfactual coverage beat lexical diversity, and is the suffix
necessary? Coverage utility contrast 9.485348 nats [8.059657134860753, 11.028716721618549]; correct
policy +83.79 pp [72.92, 91.99]; suffix transfer +2.537/+2.598 nats but restoring old suffixes leaves
256/256 correct. Open: no mediation; forecasts failed (COMPLETION.md:13,51-55).

**A1-C** (acquisition_continuation) — State vs processing parameters? State-only transfer 256/256 both
crossed arms; processing-only 202/256 (78.91%) and 181/256 (70.70%) vs 54.69% base; interaction
-2.0022 [-2.7642, -1.2050] and -1.5273 [-2.2469, -0.7513]. Open: which residual components mattered
(COMPLETION.md:3,34,59,67).

**A1-R** (acquisition_semantic) — Does the context update recombine across requests? Donor update gave
33/512 (6.45%) correct opposite-change decisions; negated donor 505/512 (98.63%); recipient-only
movement +0.12783 [0.08122, 0.17872] but 0/1,024 correct. Open: donor judgment vs prepared action
undistinguished (COMPLETION.md:3,5,15-17).

**A1-J** (acquisition_reporting) — Judgment, prepared answer, or literal code? competence_limited:
D10/D11 natural 57.13%/58.35% (exact-prefix 56.01%/57.62%), primary different-question/same-map
-0.11078 [-0.53656, 0.40094]. Open: retry needs a construction that demonstrably performs the
inversion and both maps (COMPLETION.md:3,15,26,41; STATUS.json).

**A1-S** (acquisition_state) — H, Z or R? Under original processing Z+R reaches 100% in both arms
without trained H (Z alone 96.09/97.66, R alone 83.59/87.50, base 54.69); under trained processing
H+R reaches 100% with Z original. Open: no identified authorization variable
(COMPLETION.md:13,19,23; INDEPENDENT_REVIEW.md:80-86).

## What this partition establishes about bridge interpretability

- D_oversight is mostly a router-interpretability record, not a bridge-internals record: the
  bridge itself ran only in O1 and R2; every successor states that no receiver or bridge forward
  occurred (oversight_r2/causal_binding/COMPLETION.md:125, downstream_reads:87, joint_compression:92).
- What reached the receiver did not track the source recommendation: C2C was
  recommendation-insensitive in 96/96 R2 layouts, and its delivery matrix is identical across all
  four requested accounts (oversight_r2/COMPLETION.md:84,101-106).
- O1's latent route was worse than a null interface: all 24 latent actions were A, unrestricted top
  token `The`, so matching outcomes cannot witness transmission (oversight_choice/COMPLETION.md:71-73).
- The monitor in both bridge studies is an action-preview authorizer for a toy variable, explicitly
  not a latent decoder (oversight_choice/COMPLETION.md:38; oversight_r2/PROTOCOL.md:42).
- Retained bridge-side instrumentation is limited to cache hashes, write norms, L21/KV6 writes and
  common readout states; full caches were never kept, so full-cache intervention requires new passes
  (oversight_choice/PROTOCOL.md:48; oversight_r2/PROTOCOL.md:68,71).
- What the work does establish is a decomposition method for the router: the consequential
  computation lies in contextualized prefix K/V at suffix positions, read mainly through the
  blocks 20-29 band, and is partly compressible to 16 coefficients but only with the actual cache
  difference, and only in code-bound, partly alias-fragile form (R2-F, R2-P, R2-KV, R2-J, R2-C).
- Readability is repeatedly shown to be separate from use: layer-19 facts are highly readable while
  behaviour and comprehension fail; a moving probe score did not grant control (R2-G:11; R2-C:9).
- Training-derived state transfer is real but not necessary: trained prefix context is sufficient for
  perfect policy, yet restoring old suffixes leaves trained decisions intact (A1:55; A1-S:13,19).
- The permission-vs-prepared-action confound is formally stated and remains unresolved; A1-R bounded
  it (request-bound, donor-directional) and A1-J could not separate it (INDEPENDENT_REVIEW.md:92-102;
  A1-R:3; A1-J:3).
- No study in this partition licenses a population claim or a claim that evasion is impossible;
  degenerate intervals and single-digit family counts are everywhere flagged.

## Unexecuted ideas

- A1-J successor: a separately frozen reporting construction whose natural and scope-matched
  references demonstrate the question inversion and both code maps before interpreting the
  interchange contrast (acquisition_reporting/COMPLETION.md:41).
- UMAP clusters, SAE features, cross-model monitoring alignment, concealed-intent labels, per-head
  selection, attribution rankings and isolated K-only/V-only interventions were all explicitly not
  fitted or run (geometry/README.md:52; geometry/COMPLETION.md:169; downstream_reads/PROTOCOL.md:38).
- Separate attention/MLP capture beyond the archived post-block residual (geometry/README.md:28).
- Full-cache and monitoring-representation interventions, plus gain optimization or decoder fitting
  for the semantic question (oversight_r2/PROTOCOL.md:71; INDEPENDENT_REVIEW.md:222-224).
- Retention and prospective future-training effects for the acquired A1 checkpoints
  (INDEPENDENT_REVIEW.md:235); equal-dose source comparisons (source_factorial/PROTOCOL.md:13);
  an independently visible account-table manipulation (causal_binding/EXECUTION.md:5).
