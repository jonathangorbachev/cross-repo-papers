---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A4CA0A1EF426E82D
title: "TAPDreamer: Transferable Adversarial Patches for World Action Models"
authors: ["Xuanyu Lu", "Fengqing Jiang", "Kaiyuan Zheng", "Yichen Feng", "Yaorui Ding", "Yuetai Li", "Zhen Xiang", "Bhaskar Ramasubramanian", "Basel Alomair", "Luyao Niu", "Radha Poovendran"]
year: 2026
doi: "10.48550/arxiv.2610.06814"
doi_type: arxiv-repository-doi
arxiv: "2610.06814v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.06814"
latest_url: "https://arxiv.org/abs/2610.06814"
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
categories: ["cs.CV", "cs.AI", "cs.RO"]
primary_category: "cs.CV"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853"
datacite_json_sha256: "37d5455ca94519de491c1f1d2784e445ec66a1aa17c71e95e3e33d738c2c0865"
arxiv_abs_html_sha256: "27b604fb6f76f6b01768ada05261a12f35d4d653f7e7cdc8da65aa838ec16b5d"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# TAPDreamer: Transferable Adversarial Patches for World Action Models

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

- `Digest: October 7`; ledger line 378; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **TAPDreamer: Transferable Adversarial Patches for World Action Models** · P2
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): Proposes TAPDreamer, an attack that uses a public encoder alone, with no target-policy queries, to construct a fixed local perturbation transferring across tasks and action architectures, guided by attention-value interactions broadcasting a representation shift beyond the patch footprint using six frames from one source task. In closed-loop evaluation, one frozen patch per benchmark covering about 6.5% of the input reduces FastWAM success from 97.7% to 0.0% across 40 LIBERO tasks and from 90.86% to 0.0% across 50 RoboTwin tasks, while matched random patches retain 81.5% and 79.2% success. ([abstract](https://arxiv.org/abs/2610.06814))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to the 9D world-action-model line as evidence that shared visual encoders are a cross-task vulnerability and that protecting action generation alone is insufficient, with matched random patches as the control. Abstract-only: defense responses are absent, and transfer conditions and evaluation budgets across attacked configurations cannot be checked. ([abstract](https://arxiv.org/abs/2610.06814))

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

- Current record page: https://arxiv.org/abs/2610.06814
- Versioned PDF: https://arxiv.org/pdf/2610.06814v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-02.xml` (SHA-256 `1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06814 (captured bytes SHA-256 `37d5455ca94519de491c1f1d2784e445ec66a1aa17c71e95e3e33d738c2c0865`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 378

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

