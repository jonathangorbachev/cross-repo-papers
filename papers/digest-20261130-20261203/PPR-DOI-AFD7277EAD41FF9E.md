---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AFD7277EAD41FF9E
title: "Investigating Soft Evasive Refusal in LLMs: Distractors Push Models Toward a Steerable Direction"
authors: ["Jiaojiao Han", "Sheldon Yu", "Mingyu Jin", "Wujiang Xu", "Julian McAuley"]
year: 2026
doi: "10.48550/arxiv.2612.02348"
doi_type: arxiv-repository-doi
arxiv: "2612.02348v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02348"
latest_url: "https://arxiv.org/abs/2612.02348"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "f7a84446f57bc4759d69e33c67d7dd9ae5a3ecdc923a529aa9ddf19cdb0bd73e"
arxiv_abs_html_sha256: "b0c68c7f2df7e00d79831e89373ab6d71acad37a99bbf089bcb5ba7fbf8925e6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Investigating Soft Evasive Refusal in LLMs: Distractors Push Models Toward a Steerable Direction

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

- `Digest: November 30–December 3`; ledger line 335; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Investigating Soft Evasive Refusal in LLMs: Distractors Push Models Toward a Steerable Direction** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Investigating soft evasive refusal (SER) in Llama-3.1-8B-Instruct on MUSIQUE via pre-answer hidden states, the authors extract a steerable SER direction that predicts SER before generation, replicates on 180 further questions and in Gemma-2-9B and Llama-3.2-3B, and predicts errors even when prompts forbid missing-information claims. Four distractor paragraphs—unlike equal-length filler—push activations along this direction and raise SER from 19% to 31% across 150 questions, while steering away repairs many failures, though the direction shares a component with justified abstention. ([abstract](https://arxiv.org/abs/2612.02348))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly relevant to mechanistic interpretability, abstention safety, and distractor robustness by linking evasive non-attempts to a steerable internal direction. Abstract-only: omits judge accuracy, steering effect sizes, layer/token readout locations, and quantitative overlap with justified abstention. ([abstract](https://arxiv.org/abs/2612.02348))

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

- Current record page: https://arxiv.org/abs/2612.02348
- Versioned PDF: https://arxiv.org/pdf/2612.02348v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02348 (captured bytes SHA-256 `f7a84446f57bc4759d69e33c67d7dd9ae5a3ecdc923a529aa9ddf19cdb0bd73e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02348.html` (SHA-256 `b0c68c7f2df7e00d79831e89373ab6d71acad37a99bbf089bcb5ba7fbf8925e6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 335

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
