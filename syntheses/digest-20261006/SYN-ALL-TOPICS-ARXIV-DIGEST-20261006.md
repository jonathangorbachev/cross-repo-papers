---
type: synthesis
status: retrieved-evidence-pattern
provenance: mixed
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261006
question: "What does the frozen October 6, 2026 all-topics arXiv digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261006/digest.md
digest_sha256: 0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2
digest_dates: ["2026-10-06"]
experiment_sources: []
eligibility_rule: "An identity enters the collection only if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year and landing page; an identity whose record disagrees receives no note (unresolved-identity-no-note); an identity already canonical is reused, never duplicated. The digest's finding and boundary cells are user-supplied triage, never paper evidence."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261006-coverage.json
collection_readme: papers/digest-20261006/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, all-topics, coverage, provenance]
---

# October 6, 2026 all-topics arXiv digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its own declared numbers reconcile exactly with an independent enumeration.** 128 unique arXiv identities; **124 new canonical notes** — 122 standard metadata/abstract notes, **1 withdrawn identity preserved as ineligible** (`2605.22902`) and **1 source-identity conflict preserved as ineligible** (`2610.03952`) — **3 identities already canonical here and therefore reused rather than duplicated** (`2609.38776`, `2609.39243`, `2610.01356`), and **1 identity without a note**: `2602.11157` resolves in the official API but its DataCite record's `publicationYear` (2026) does not equal the year of the API's first `published` (2025-12-08), so the import's identity rule dispositions it `unresolved-identity-no-note`. The import brief expected 123 standard notes and zero unresolved identities; the frozen captures say otherwise, and the deviation is recorded as observed, not forced.

Two things a reader should take from this synthesis rather than from the collection:

1. **This is a catalogue, not evidence.** Every new note is metadata/abstract-level. Thirty-four ledger rows claim a targeted full-text review *by the digest author*; that is a digest-side claim, not an audit performed for this vault, and no experiment, repository or claim was reproduced.
2. **The digest's own triage is the part most likely to be mistaken for evidence.** Its finding and boundary cells are frozen user-supplied judgment. They are reproduced in each note under an explicit `NOT verified by this note` heading and are excluded from any 9D claim.

## Frozen question and what counts

- **Unit of admission:** a normalized arXiv identifier appearing anywhere in the frozen artifact, including the two IDs that appear only in its audit trail.
- **Identity standard:** resolution through the official export API, plus a DataCite repository-DOI record agreeing on title, ordered authors after name-order inversion, publication year and landing page. HTTP 200 alone is not identity verification; a record that disagrees yields **no note**, not a forced match.
- **Duplicate rule:** an identity that is already canonical in this vault gets no new note. Its digest row is recorded in the coverage receipt and linked from the collection README.
- **Exclusions:** none on content grounds. The digest's P1/P2 labels are editorial priorities and are preserved as such, not converted into evidence grades.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Annotated papers | 126 | 126 ledger rows, 126 unique IDs | exact |
| Targeted full-text reviews | 34 | 34 rows with a targeted-full-text evidence cell | exact |
| Per-topic counts | 24/23/24/17/17/21, targeted 6/7/6/4/6/5 | identical | exact |
| Priority split | not declared | P1 45, P2 81, no P3 | n/a |
| Listing labels | New / cross-list / replacements stated narratively | New 98, Revision 24, Cross-list 4 | n/a |
| Screened listing corpus | 3,143 papers, 27 endpoints (1,310 new, 672 cross, 1,161 replacements) | **not recounted** | declared only |
| Unique identities imported | not declared | 128 (126 ledger + 2 audit-trail) | n/a |

- Frozen artifact: `attachments/arxiv-digest-20261006/digest.md`, SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`, 161,735 bytes, no trailing newline.
- **The 3,143-paper screening population and the endpoint body counts are the digest's claim and are not independently recounted here.** The import can be no more complete than the artifact it came from.
- Version labels in the live API capture: 102 records at v1, 20 at v2, 4 at v3, 1 at v4, 1 at v5. No abstract-page version label disagreed with the API. One ledger version cell disagreed with the live record (`2610.06798`: digest v1 versus live v2); the three reused identities sit at v1 in the vault against live v2, and their update is deferred (recorded in the receipt and the README).
- Every requested ID, its disposition, its identity checks and its capture hashes: `generated/all-topics-arxiv-digest-20261006-coverage.json`.

## What the digest adds to each lane

The digest's own priority findings are reproduced in the artifact; what follows is only the identity-level map into this vault's lanes, with every statement attributed to the digest and its editorial priority preserved as a reading order rather than a claim.

**Data learnability and training value (24 identities; P1: `2605.26761`, `2609.32380`, `2609.33169`, `2610.04978`, `2610.05126`, `2610.05402`, `2610.05407`, `2610.05591`, `2610.06542`).** The digest reports TUCO (`2610.05407`) as its strongest selection-with-retraining comparator: influence-conditioned utility plus complementary coverage, retrained from scratch, reaching real-task macro success 85.8% versus 25.8% for random selection at fixed source-subset size, while noting the scoring reuses successful target rollouts and a lighting shift drops Peg success to 25%. It reports `2610.04978` as model-relative predictability without selection proof (gains correlate only 0.25 across two bases), Traceprop (`2609.32380`) as lower-cost attribution instrumentation (2.6% versus 10.7% overhead) rather than a prospective selector, OnceSelect (`2605.26761`) as a reusable structural baseline that retains 99.2% of a nine-metric aggregate at 15% of LLaVA-625K, and the policy-memory study (`2609.33169`) as evidence that applied optimizer updates must be measured because neither local gradients nor updates reliably predict persistent-training rankings. Repetition dose (`2610.05591`, `2610.05126`) and exposure order (`2610.05402`) are framed as explicit experimental axes.

**Mechanistic interpretability (23 identities; P1: `2609.39243`, `2610.04017`, `2610.04119`, `2610.04905`, `2610.04915`, `2610.06235`, `2610.06383`).** The digest's P1 rows are audit designs: interaction-aware circuit discovery that explicitly evaluates necessity and collateral damage while its default loses faithfulness in 8 of 15 cells (`2610.04017`); copying-then-suppression dynamics in language-model training (`2610.04119`); predicted-token control for SAE scope selection (`2610.04905`); a small hand-constructed audit of evidence-grounded answering (`2610.04915`); the grounding gap in vision-language robot policies, where four evaluated policies can encode changed target instructions without reliably redirecting actions (`2610.06235`); and influence-weighted activation steering with a severe collapse case (`2610.06383`). It recommends separating recoverability, natural use and successful action rather than reading probe accuracy as task benefit.

**AI safety and alignment (24 identities; P1: `2608.24988`, `2610.03818`, `2610.04083`, `2610.04316`, `2610.04575`, `2610.05163`, `2610.05282`, `2610.05295`, `2610.05818`, `2610.06452`, `2610.06576`).** The digest reports operational-validity audits: a mean-activation monitor reaching AUROC 0.9215 but detecting 2 of 38 positive cases at its locked 5% alarm point (`2610.04575`); event-aligned deception AUROC of 90.4% seven calls before the identified event against a 51.2% first-prefix average, with steering reducing deceptive outcomes from 50% to 27% while 35 of 48 flagged baseline-honest trajectories stay honest (`2610.06576`); Jacobian-space measurement where refusal rises from .05 to .96 while SafetyAUC falls from .728 to .541 (`2610.04316`); test-time-training jailbreaking with unmatched costs (`2610.05282`); and self-propagating misalignment whose auditor numbers disagree across sections (`2610.04083`). It treats retrospective alignment around a known event as a diagnostic, not automatically an early-warning policy.

**Memory and continual learning (17 identities; P1: `2607.11020`, `2609.31630`, `2610.03902`, `2610.03940`, `2610.04701`, `2610.05700`, `2610.05872`).** The digest separates writing, preservation, access and readout: test-time-training residual memory lifts its strongest reported RoboMME configuration from 42.8% to 45.4% while resetting fast weights every episode (`2610.04701`); memory repair saves 5–10 times revision tokens versus rebuilding but costs 3.5–4.3 times re-reading, with the four primary replacement tests nonsignificant (`2610.03902`); replay schedules face 2.2 times the samples and 35 times the updates (`2609.31630`); and memory-state volatility is separated from stochasticity in recurrent models (`2610.05700`). It asks for construction and update costs, and the option to re-read rather than maintain.

**Robotics and world models (17 identities; P1: `2610.04933`, `2610.05483`, `2610.05550`, `2610.05755`, `2610.06582`, `2610.06805`).** The digest reports decision-critical verifier selection at 71.9% real-task success versus 65.6% uniform and 58.3% single-sample with identical candidate pools (`2610.04933`); an imagination-only planning result whose executed-plan and learning-gain claims remain future work (`2610.05483`); a prediction-error audit in which corrected control contrasts cross zero and a preregistered replication confirms one response ordering without its regret prediction (`2610.05550`); controller-gain retuning that raises reported OpenVLA-OFT success from .60 to .78 with policy weights unchanged (`2610.05755`); an execution-gap study where fixed-delay-trained checkpoints can worsen under a corrected interface (`2610.06582`); and a hierarchy-dependent dataset-utility result, 67% versus 2% for the reversed data pairing (`2610.06805`). Its recommended design reuses physical starts and candidate actions across representation, ranking and execution tests.

**Energy, graphs, spectra, and foundations (21 identities; P1: `2610.04697`, `2610.05570`, `2610.05832`, `2610.06344`, `2610.06798`).** The digest treats this as a distinct mathematical track that clarifies which assumptions a diagnostic controls: activity-efficient recurrent solutions with genuine transient amplification and an exact linear tradeoff under stated assumptions (`2610.04697`); a metriplectic neural operator with 61/72 seed-level wins whose structured training costs 25–40 times more (`2610.05570`); Hodge-decomposition priority games with a sharp design limit (`2610.05832`, cross-list); graph-learning stability conditions that do not certify finite-horizon nonlinear amplification (`2610.06344`); and a Lorenz-63 response probe in which 20 of 26 reservoir rollouts pass invariant checks and susceptibility but fail the slow-mode check (`2610.06798`).

## Withdrawn, quarantined, reused and unresolved identities

- **Withdrawn (`2605.22902`, note `PPR-DOI-6D51AF878DBFD857`).** The live abstract page carries a withdrawal statement and the API comment reads "Later experiments showed that the reported results are not correct." Ineligible for positive evidence; supports no claim.
- **Quarantined (`2610.03952`, note `PPR-DOI-C48B29DE6FB9B2C1`).** The record metadata title and the fetched v1 HTML/PDF title name different works, with the same three authors. Neither text is assessed; ineligible for positive evidence. Evidence file: `attachments/arxiv-digest-20261006/evidence-2610.03952-title-conflict.txt`.
- **Reused (`2609.38776`, `2609.39243`, `2610.01356`).** Already canonical in `papers/digest-20261001-20261002/`; no second note. Version drift recorded: vault v1 against live v2 for all three; the digest lists each as "Revision; v2". The update is deferred because editing would invalidate the October 1–2 receipt's bound hashes.
- **Unresolved (`2602.11157`).** No note. DataCite `publicationYear` 2026 versus the API's first `published` 2025-12-08; the record was re-fetched once and returned byte-identical bytes, so the disagreement is persistent at import time. The check and captures are recorded in the coverage receipt.

## Contradictions, nulls and negative evidence carried in

- The digest's own cautions, carried in and **not verified here**: the 25% lighting-shift result against TUCO's headline (`2610.05407`); the 2-of-38 detection at the locked 5% alarm point and a 23-negative calibration set (`2610.04575`); faithfulness loss in 8 of 15 cells for the circuit-discovery default (`2610.04017`); the 5.8%/3.3% requested-target pickup under instruction conflicts (`2610.06235`); noise-limited pretrained attribution and no advantage on planted detection (`2609.32380`); corrected control contrasts crossing zero and a failed preregistered regret prediction (`2610.05550`); one split-step seed violating its physical-energy bound (`2610.05570`); 20 of 26 rollouts failing the slow-mode check (`2610.06798`); gradient-vs-update diagnostics failing to rank persistent training (`2609.33169`); and nonsignificant primary replacement tests (`2610.03902`).
- These are digest-reported. None is verified here, and none may be cited as an established result without reopening the paper.

## Digest-proposed tests

The digest's closing section proposes six test designs for 9D — separate the controller from the policy; cross scoring and update rules; require prospective and persistent utility; separate recoverability, use and successful action; audit evidence use and monitoring hooks; charge all preparation costs. These are **labelled proposals: neither adopted nor executed by this import**, and they authorize no spend.

## Candidate connections to live 9D work

Parent-supplied pointers, reproduced as such and **not verified by this synthesis**; no first-party numbers are asserted.

- **Robot data-curation lane** (curated against size-matched random subsets): `2610.05407` TUCO, `2610.06235`, `2610.05755` PHRetune, `2610.05994` (augmentation placement for pi-0.5 / GR00T N1.5), `2610.05882` Mulligan, `2610.04933` DiVeR, `2610.04681` RoboIRS.
- **LLM data-selection lane**: `2609.32380` Traceprop against [[SYN-BERGSON-LIBRARY-AND-9D-PIPELINES-20261004]] and [[PPR-DOI-456155BAA051BD30]]; `2610.04978` gain prediction versus causal selection; `2605.26761` OnceSelect; `2606.19625` TrackStar provenance with unlearning; `2609.38776` TID/TIDE (reused); `2610.05544` FractAL; `2609.33169`, `2610.03940` and `2610.04249` optimizer-applied updates versus gradients; `2610.05591` and `2610.05126` repetition dose.
- **Safety and steering lane**: `2608.24988`, `2610.06383` and `2610.04245`, against [[PPR-DOI-116C1DC00C235022]]; `2610.04575` alarm-policy validity; `2602.11157` and `2610.04269`, against [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]] (note `2602.11157` has no note here — see above).
- **Interpretability audits**: `2609.39243` (reused), against [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]].

## Claim boundary

- Identity and metadata are verified; **content is not**. Every new note carries `positive_evidence_eligibility: not-assessed-metadata-only` and `scientific_claim_eligibility: not-assessed`; the withdrawn and quarantined notes are ineligible outright.
- The digest is one author's triage. Its selection, its priorities and its per-paper characterizations are not consensus and were not re-derived.
- No first-party 9D work is asserted, compared or validated here. No experiment is proposed or authorized. **`RECALL_GATE_BLOCKED`** stands for any new spend.
- The collection README links 126 ledger rows (125 resolved note links; `2602.11157` carries no note) plus the 2 audit-trail identities; the coverage receipt dispositions all 128 IDs.

## Prior-digest continuity

The vault already held digests for 2026-09-01, 09-02, 09-03, 09-14–18, 09-21, 09-24, 09-25 and 10-01–02. Identities recurring across those imports were deduplicated against canonical frontmatter identity, not against mentions: exactly three requested IDs overlap an earlier digest coverage receipt — `2609.38776`, `2609.39243` and `2610.01356`, all against `all-topics-arxiv-digest-20261001-20261002-coverage.json` — and all three were already canonical, so no second note was written. Zero overlap was found with the earlier receipts. The digest's `prior coverage` flag appears on four ledger rows (the three reused identities and `2609.32380`); it is the digest author's own coverage marker — `2609.32380` was not canonical in this vault and receives a new note here.

## Audit trail

- Digest artifact hashed before generation; the frozen copy is byte-identical to the supplied file (SHA-256 above).
- Identity evidence: 7 export-API batch captures (at most 20 IDs per request, at least 3 s apart), 128 DataCite DOI records, 128 live abstract-page captures and the two v1 captures for `2610.03952` under `.cache/arxiv-digest-20261006/`, each hashed in the coverage receipt and the attachment manifest.
- **One source-metadata quirk recorded, not smoothed over**: the official API author list for `2605.26761` contains a name fragment (`' JieLi'`, a leading space inside one `<author>` element); identity holds because DataCite lists the same ordered creators.
- **One identity disagreement recorded, not forced**: `2602.11157` (DataCite `publicationYear` versus API first `published`), re-fetched once, byte-identical; disposition `unresolved-identity-no-note`.
- Verification performed after the notes and this synthesis were on disk: link check, the vault test suite and wikilink resolution, with results recorded in the dated curated-snapshot receipt for this operation.

## Verdict

`retrieved-evidence-pattern`. The import is complete for the artifact as supplied and its declared counts reconcile exactly, but the artifact is a curated triage of a screening population it does not fully enumerate, one identity fails the record-level agreement rule and receives no note, and 92 of the 126 ledger rows carry abstract-level evidence only. Use this collection to locate candidates and to order reading; do not use it as evidence.

## Related work

- Collection: [[papers/digest-20261006/README]]
- Receipt: `generated/all-topics-arxiv-digest-20261006-coverage.json`
- Lane syntheses this import feeds: [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]], [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]], [[SYN-BERGSON-LIBRARY-AND-9D-PIPELINES-20261004]], [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]
- Prior digests: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]], [[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260902]], [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]
