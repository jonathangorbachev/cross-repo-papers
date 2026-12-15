---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F3E61D70C8DB84B7
title: "Safety Kernel: Mechanistic Alignment for Cross-Lingual Defense in LLMs"
authors: ["Chengyu Xie", "Xiaoyu Du", "Shuyi Miao", "Yue Feng", "Jian Yu", "Pengyang Shao", "Yijun Tian", "Fei Shen"]
year: 2026
doi: "10.48550/arxiv.2610.24614"
doi_type: arxiv-repository-doi
arxiv: "2610.24614v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.24614"
latest_url: "https://arxiv.org/abs/2610.24614"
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
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e"
datacite_json_sha256: "93032de58fc437d4ecc4a2058d11707b7a2f5263d99609cc433e402fc679d266"
arxiv_abs_html_sha256: "0c6ada31a0150608a21e82a1f6bba9609cda0cf6ad846df4e9c500bf72a92a2b"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Safety Kernel: Mechanistic Alignment for Cross-Lingual Defense in LLMs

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

- `Digest: December 15`; ledger line 255; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Safety Kernel: Mechanistic Alignment for Cross-Lingual Defense in LLMs** · P2
- `Digest: December 15` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: December 15` finding cell (verbatim): Identifies a compact cross-lingual safety kernel (SK) of FFN neurons by intersecting language-wise candidates ranked by safety contrast with activation responsiveness (SCAR) on parallel prompts, confirming causal relevance via activation suppression and state transfer. Restricting LoRA updates to SK neuron dimensions (SK-Masked LoRA) substantially lowers attack success rates across seen and excluded languages while updating a small coordinate fraction with limited general-capability impact. ([abstract](https://arxiv.org/abs/2610.24614))
- `Digest: December 15` relevance and boundary cell (verbatim): Bridges mechanistic interpretability and multilingual safety alignment by localizing refusal behavior to shared FFN coordinates for sparse LoRA defense. Abstract-only: omits evaluated models, languages, SK sparsity fraction, attack success rates, and general-capability benchmark scores. ([abstract](https://arxiv.org/abs/2610.24614))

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

- Current record page: https://arxiv.org/abs/2610.24614
- Versioned PDF: https://arxiv.org/pdf/2610.24614v2
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-01.xml` (SHA-256 `d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.24614 (captured bytes SHA-256 `93032de58fc437d4ecc4a2058d11707b7a2f5263d99609cc433e402fc679d266`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2610.24614.html` (SHA-256 `0c6ada31a0150608a21e82a1f6bba9609cda0cf6ad846df4e9c500bf72a92a2b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 255

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
