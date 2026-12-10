---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F94DBBBD563E1611
title: "When Does Online Imitation Learning Help in LLM Post-Training? The Role of (Non-)Realizability Beyond Horizon"
authors: ["Huaqing Zhang", "Jingchu Gai", "Juno Kim", "Bingbin Liu", "Andrej Risteski"]
year: 2026
doi: "10.48550/arxiv.2606.30445"
doi_type: arxiv-repository-doi
arxiv: "2606.30445v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.30445"
latest_url: "https://arxiv.org/abs/2606.30445"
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
digest_date: 2026-12-10
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "64a023dee1741fe3c3ce564a6e39bd683577541efe9ffbfe34232f3a8748e416"
arxiv_abs_html_sha256: "293c222ee1c6619bd2495f4ea9cdfc8d6ec4e12ef103bac8f80e8a51c254c82e"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# When Does Online Imitation Learning Help in LLM Post-Training? The Role of (Non-)Realizability Beyond Horizon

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

- `Digest: December 10`; ledger line 148; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **When Does Online Imitation Learning Help in LLM Post-Training? The Role of (Non-)Realizability Beyond Horizon** · P2
- `Digest: December 10` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): Challenges error accumulation as the main driver of online imitation learning (IL) gains in LLM post-training, showing offline IL matches the expert under realizability. In non-realizable settings, proves an information-theoretic bottleneck for offline IL even at horizon H=1 and characterizes reward-relative misspecification under which online IL provably achieves high performance despite large student-expert distributional mismatch. ([abstract](https://arxiv.org/abs/2606.30445))
- `Digest: December 10` relevance and boundary cell (verbatim): Relevant to LLM post-training and on-policy distillation by pinpointing student-policy misspecification rather than horizon compounding as the key regime where online interaction beats offline SFT. Abstract-only: provides no model names, tasks, sample sizes, or quantitative empirical gaps comparing online versus offline IL. ([abstract](https://arxiv.org/abs/2606.30445))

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

- Current record page: https://arxiv.org/abs/2606.30445
- Versioned PDF: https://arxiv.org/pdf/2606.30445v2
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.30445 (captured bytes SHA-256 `64a023dee1741fe3c3ce564a6e39bd683577541efe9ffbfe34232f3a8748e416`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2606.30445.html` (SHA-256 `293c222ee1c6619bd2495f4ea9cdfc8d6ec4e12ef103bac8f80e8a51c254c82e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 148

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
