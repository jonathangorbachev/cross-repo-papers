---
type: paper
provenance: external-literature
paper_id: PPR-DOI-224CC5877D8D5CEC
title: "Outcome-Based RL Provably Leads Transformers to Reason, but Only With the Right Data"
authors: ["Yuval Ran-Milo", "Yotam Alexander", "Shahar Mendel", "Nadav Cohen"]
year: 2026
doi: "10.48550/arxiv.2601.15158"
doi_type: arxiv-repository-doi
arxiv: "2601.15158v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2601.15158"
latest_url: "https://arxiv.org/abs/2601.15158"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe"
datacite_json_sha256: "5c754c61992f62b509fe859e52cb2066f85db96bdb0a8f4dd84c99a242eb0199"
arxiv_abs_html_sha256: "343f543201f51937c05d50c9bbbb5dedb4a2046aa0c8f2c58d58fa696959fedb"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Outcome-Based RL Provably Leads Transformers to Reason, but Only With the Right Data

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: November 9`; ledger line 295; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Outcome-Based RL Provably Leads Transformers to Reason, but Only With the Right Data** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v5; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): On a 15-variable GF(2) equation task, GRPO post-training of Qwen2.5-3B-Instruct on a mixed complexity distribution reaches 96.2% Hard-15 accuracy against 52.9% for Hard-15-only training, and the synthetic pre-training model reaches 84.77% versus 43.15% on Hard-20 (Table 1). The proof shows forward-step traversal emerging at t = O(n^2 c^-1 epsilon^-2) with per-step probability at least 1 - epsilon, while zero simplicity mass leaves the rollout distribution epsilon-close to initialization up to t < epsilon^2 e^(kappa n). ([full text](https://arxiv.org/pdf/2601.15158v5))
- `Digest: November 9` relevance and boundary cell (verbatim): The decision variable is the training distribution's mass on examples that need few reasoning steps, defined relative to a chain end and a particular learner rather than as a per-datapoint value, so it does not hand a selector a score. The effect size rests on one equation task and two base models (Qwen2.5-3B-Instruct and Llama-3.2-3B-Instruct) with no seed-level variance, so its magnitude in a production corpus is not established. ([full text](https://arxiv.org/pdf/2601.15158v5))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Theorem 2: when the s-simplicity mass and the ceil(a n)-simplicity mass equal c, gradient flow reaches forward-step probability at least 1 - epsilon per step at time t = O(n^2 c^-1 epsilon^-2), for any test distribution. — per-step forward probability >= 1 - epsilon at t = O(n^2 c^-1 epsilon^-2) (p. 8): "Choosing t = O(n2 c−1 ε−2 ) therefore ensures that each rollout step is forward with probability at least 1 − ε."
- Theorem 3: with zero ceil(a n)-simplicity mass, every example needs at least ceil(a n) autoregressive steps and learning is intractable, with the rollout distribution essentially unchanged from initialization even after exponential training time. — no learning up to exponential time when simplicity mass is zero (p. 8): "Theorem 3 shows that if the training distribution has zero ⌈an⌉-simplicity mass (Definition 1), so all examples require at least ⌈an⌉ autoregressive steps, learning is intractable:"
- Table 1, real-world pre-training panel (Qwen2.5-3B-Instruct, n = 15), rows Hard-15, Mixed-15 and Mixed-10: test accuracy on Hard-15 is 52.9%, 96.2% and 91.6% respectively. — 52.9% (Hard-15) vs 96.2% (Mixed-15) vs 91.6% (Mixed-10) (p. 8): "52.9% 96.2% 91.6%"
- Table 1, synthetic pre-training panel (100M model pre-trained on chain-of-thought, n = 20), rows Hard-20, Mixed-20 and Mixed-17: test accuracy on Hard-20 is 43.15%, 84.77% and 78.68%. — 43.15% (Hard-20) vs 84.77% (Mixed-20) vs 78.68% (Mixed-17) (p. 8): "43.15% 84.77% 78.68%"
- Table 5 ablation holding the number of distinct complexity levels, the mass on the hardest level and the training budget fixed: real-world pre-training with levels {5, 10, 15} reaches 96.80% on Hard-15 against 52.90% with levels {13, 14, 15}, so the gain is not explained by more distinct levels. — 96.80% vs 52.90% at equal number of complexity levels (p. 96): "96.80% 52.90%"
- Table 4, the same real-world setting with Llama-3.2-3B-Instruct as the base model, rows Hard-15, Mixed-15 and Mixed-10: Hard-15 test accuracy is 50.2%, 99.3% and 98.6%. — 50.2% (Hard-15) vs 99.3% (Mixed-15) vs 98.6% (Mixed-10) (p. 92): "50.2% 99.3% 98.6%"

- Boundary (search pipeline): It does not establish that a simplicity-mass condition governs RLVR on natural reasoning corpora, where simplicity is not a single ordered axis and the base model already has strong task priors; the theorem is single-layer, linear and gradient-flow. It does not show that adding easy examples beats other interventions at equal compute or equal unique data, and the negative result concerns one stylized distribution family rather than every curriculum without easy examples. It also does not say which examples are simple for a given learner, which is what a data-selection method would need to decide.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2601.15158v5` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2601.15158
- Versioned PDF: https://arxiv.org/pdf/2601.15158v5
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-01.xml` (SHA-256 `16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.15158 (captured bytes SHA-256 `5c754c61992f62b509fe859e52cb2066f85db96bdb0a8f4dd84c99a242eb0199`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 295

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

