---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FD10947957BBDAD7
title: "Activation Flow: Manufacturing Activations for Steering by Lifting Logit Paths"
authors: ["Hong Kiat Tan", "Linh Le", "David Williams-King"]
year: 2026
doi: "10.48550/arxiv.2609.32530"
doi_type: arxiv-repository-doi
arxiv: "2609.32530v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2609.32530"
latest_url: "https://arxiv.org/abs/2609.32530"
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
categories: ["cs.LG", "cs.AI", "cs.CL", "math.DG"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "fd108af690733ab1fc0b74e2943b32c07af176b3db23b8ed2fe024898c25dbb2"
arxiv_abs_html_sha256: "8593c8a9d0133464ba02e74b6899d342708550cae690a1aa3ef742f05ac03752"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Activation Flow: Manufacturing Activations for Steering by Lifting Logit Paths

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

- `Digest: December 10`; ledger line 157; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Activation Flow: Manufacturing Activations for Steering by Lifting Logit Paths** · P1
- `Digest: December 10` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): Introduces Activation Flow (ActFlow) and ActFlow_5 (keeping only the top five Jacobian singular directions at each step) to manufacture steering vectors from k correct labels by lifting straight-line logit paths into one residual-stream layer without fine-tuning. At k=40 across nine sandbagging models (three instruction-tuned models under prompt, password-locked LoRA, and RL), ActFlow_5 raises mean held-out ARC-Easy accuracy from 0.12 to 0.82 (vs 0.77 gradient descent, 0.68 minimum-norm flow, 0.91 non-sandbagging) about seven times faster with a smaller norm than gradient descent on eight of them, while lowering non-sandbagging GSM8K accuracy by 0.10 (vs 0.32 and 0.38 for two trained single-layer rank-one edits). ([abstract](https://arxiv.org/abs/2609.32530))
- `Digest: December 10` relevance and boundary cell (verbatim): High relevance to safety evaluation (anti-sandbagging capability elicitation) and mechanistic steering, avoiding the need to observe desired behavior beforehand while quantifying collateral capability loss. Abstract-only: does not name the three models, specify the two rank-one edit baselines, or test open-ended generation tasks and larger model scales. ([abstract](https://arxiv.org/abs/2609.32530))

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

- Current record page: https://arxiv.org/abs/2609.32530
- Versioned PDF: https://arxiv.org/pdf/2609.32530v3
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.32530 (captured bytes SHA-256 `fd108af690733ab1fc0b74e2943b32c07af176b3db23b8ed2fe024898c25dbb2`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2609.32530.html` (SHA-256 `8593c8a9d0133464ba02e74b6899d342708550cae690a1aa3ef742f05ac03752`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 157

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
