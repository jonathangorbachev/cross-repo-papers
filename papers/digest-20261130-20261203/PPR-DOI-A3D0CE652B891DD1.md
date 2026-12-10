---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A3D0CE652B891DD1
title: "Dissociating word retrieval from semantic control in lesioned language models"
authors: ["He Wang", "Jingbo Chen", "Wei Yuan"]
year: 2026
doi: "10.48550/arxiv.2612.02466"
doi_type: arxiv-repository-doi
arxiv: "2612.02466v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.02466"
latest_url: "https://arxiv.org/abs/2612.02466"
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
categories: ["cs.CL", "cs.LG", "cs.NE"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b"
datacite_json_sha256: "4b8c31f8760542b907f67cfbd46068d58d5c59558e04de9fc26d790e2e67e710"
arxiv_abs_html_sha256: "f498b8e06222bc4dd594755eebd3aa86157ec9cfe703f3cef69cec74e3286704"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Dissociating word retrieval from semantic control in lesioned language models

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

- `Digest: November 30–December 3`; ledger line 381; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Dissociating word retrieval from semantic control in lesioned language models** · P2 †
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Lesioning Qwen3-30B-A3B-Instruct-2507 to test clinical markers of semantic dementia and semantic aphasia, the authors dissociate word retrieval—removing seven experts and one attention head impairs rare-word definition naming while sparing comprehension and increasing reliance on first-two-letter cues—from semantic control, impaired at answer generation by removing four attention heads. Both effects outperform size-matched random lesions and partially replicate in Phi-3.5-MoE, whereas an optimized hub lesion only weakly induces cross-task concept failure and the lesions miss associative naming errors and larger cue benefits. ([abstract](https://arxiv.org/abs/2612.02466))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Compelling mechanistic interpretability and cognitive-lesion study showing word retrieval and semantic control separate cleanly across MoE experts and attention heads. Abstract-only: lacks benchmark/task names, exact probability and accuracy drops, seed counts, and justification for why expected aphasia error patterns did not emerge. ([abstract](https://arxiv.org/abs/2612.02466))

Also listed in the December 4 digest (same identity; the note lives in the November 30–December 3 collection):

- `Digest: December 4`; ledger line 220; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Dissociating word retrieval from semantic control in lesioned language models** · P2
- `Digest: December 4` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing; prior digest
- `Digest: December 4` finding cell (verbatim): Lesioning Qwen3-30B-A3B-Instruct-2507 and evaluating sealed held-out items against matched random baselines dissociates word retrieval from semantic control: disabling seven late-layer experts and one attention head selectively lowers rare-word naming probabilities from definitions while sparing comprehension and increasing initial-letter cue reliance, whereas disabling four middle-layer attention heads selectively impairs choices against strong distractors and raises misleading-cue cost. An exploratory check on Phi-3.5-MoE reproduces the naming-versus-comprehension dissociation but not the choice profile, and neither lesion induces clinical cross-task conceptual failure with poor cue recovery. ([abstract](https://arxiv.org/abs/2612.02466))
- `Digest: December 4` relevance and boundary cell (verbatim): Clean mechanistic ablation study showing functional modularity for lexical retrieval versus distractor selection inside an unpartitioned pretrained MoE. Abstract-only: lacks effect-size magnitudes, screening and held-out item counts, and diagnostics explaining why Phi-3.5-MoE diverged on choice control. ([abstract](https://arxiv.org/abs/2612.02466))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.02466
- Versioned PDF: https://arxiv.org/pdf/2612.02466v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-00.xml` (SHA-256 `338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02466 (captured bytes SHA-256 `4b8c31f8760542b907f67cfbd46068d58d5c59558e04de9fc26d790e2e67e710`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2612.02466.html` (SHA-256 `f498b8e06222bc4dd594755eebd3aa86157ec9cfe703f3cef69cec74e3286704`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 381 (and 220 in the December 4 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
