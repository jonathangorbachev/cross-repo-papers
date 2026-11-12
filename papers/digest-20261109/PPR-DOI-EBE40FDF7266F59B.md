---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EBE40FDF7266F59B
title: "I Don't Care How You Hide It, I Care What You Do: Runtime Detection of Malicious ML Models"
authors: ["Hala Ali", "Andrew Case"]
year: 2026
doi: "10.48550/arxiv.2611.08745"
doi_type: arxiv-repository-doi
arxiv: "2611.08745v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08745"
latest_url: "https://arxiv.org/abs/2611.08745"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db"
datacite_json_sha256: "ed58a87e16ed221dd5d633f3bd73abc0ee6cc9cfa907ea54b16501d6546bbd2c"
arxiv_abs_html_sha256: "a2b30b9f4790a8049771062b94e3bacc28701057187daa466ab442c8b7f517a7"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# I Don't Care How You Hide It, I Care What You Do: Runtime Detection of Malicious ML Models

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

- `Digest: November 9`; ledger line 442; section: Safety, alignment, and other standing foundations; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **I Don't Care How You Hide It, I Care What You Do: Runtime Detection of Malicious ML Models** · P3
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): ModelShield attributes observed system-level behavior to model operations by combining ML framework API instrumentation with eBPF syscall tracing, and classifies attributed syscall sequences with 195 detection patterns mapped to MITRE ATT&CK. On an independent dataset it is the only evaluated tool with zero false positives, it detected all 29 published evasion variants, and across 145,000 models scanned from public platforms it captured 41 malicious models on Hugging Face where ModelScan, PickleScan, Fickling and ModelAudit found 29%, 56%, 80% and 93%. ([abstract](https://arxiv.org/abs/2611.08745))
- `Digest: November 9` relevance and boundary cell (verbatim): Runtime attribution is a stronger supply-chain control than denylist scanning, which matters for 9D whenever a study loads third-party checkpoints or caches activations from them. Abstract-only: the abstract reports no per-framework coverage breakdown, no false-positive denominator on the independent dataset and no adversarial adaptation beyond the 29 published variants, so it does not establish robustness to a scanner-aware attacker. ([abstract](https://arxiv.org/abs/2611.08745))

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

- Current record page: https://arxiv.org/abs/2611.08745
- Versioned PDF: https://arxiv.org/pdf/2611.08745v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-13.xml` (SHA-256 `5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08745 (captured bytes SHA-256 `ed58a87e16ed221dd5d633f3bd73abc0ee6cc9cfa907ea54b16501d6546bbd2c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 442

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

