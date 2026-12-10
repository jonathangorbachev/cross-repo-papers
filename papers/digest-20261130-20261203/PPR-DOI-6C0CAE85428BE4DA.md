---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6C0CAE85428BE4DA
title: "Fine Until Fine-Tuned Further: Repeated Solutions Make a Reasoning Adapter Fragile"
authors: ["Ely Sheikh"]
year: 2026
doi: "10.48550/arxiv.2609.33559"
doi_type: arxiv-repository-doi
arxiv: "2609.33559v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.33559"
latest_url: "https://arxiv.org/abs/2609.33559"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30"
datacite_json_sha256: "afd45c434ff7928a639c4e501d68a7ca46c92a08244847790b2dea84b0533cec"
arxiv_abs_html_sha256: "85f149ccc0f1aeba1823475e5494b8fa2f81f00192a55cbc710f35f94d23fd01"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Fine Until Fine-Tuned Further: Repeated Solutions Make a Reasoning Adapter Fragile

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

- `Digest: November 30–December 3`; ledger line 184; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Fine Until Fine-Tuned Further: Repeated Solutions Make a Reasoning Adapter Fragile** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Fine-tunes Qwen3.5-9B-Base reasoning LoRA adapters to about 95% held-out competition accuracy using repeated solutions (a few hundred solutions about eight times each), once-seen solutions, or fresh solutions per problem; after one epoch of unrelated instruction tuning on the same adapter, the repeated-solution model drops 9.6 points more than the once-trained one while the fresh-solution model loses nothing. This fragility recurs across runs, stronger traces, a 35B model, another family, and arithmetic, is prevented by merging the adapter into base weights beforehand, and is largely reversed within five updates of reasoning training. ([abstract](https://arxiv.org/abs/2609.33559))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Critical post-training warning for sample-efficient reasoning distillation (e.g., s1, LIMO), showing repeated-text LoRA training induces reversible suppression fragility under subsequent tuning. Abstract-only: omits exact dataset sizes, competition benchmark names, absolute post-tuning accuracies, LoRA ranks/hyperparameters, and the 35B and second-family model identities. ([abstract](https://arxiv.org/abs/2609.33559))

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

- Current record page: https://arxiv.org/abs/2609.33559
- Versioned PDF: https://arxiv.org/pdf/2609.33559v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-04.xml` (SHA-256 `2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.33559 (captured bytes SHA-256 `afd45c434ff7928a639c4e501d68a7ca46c92a08244847790b2dea84b0533cec`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2609.33559.html` (SHA-256 `85f149ccc0f1aeba1823475e5494b8fa2f81f00192a55cbc710f35f94d23fd01`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 184

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
