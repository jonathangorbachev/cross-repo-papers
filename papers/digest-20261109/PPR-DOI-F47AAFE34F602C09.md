---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F47AAFE34F602C09
title: "Knowledge Localization in Mixture-of-Experts LLMs Using Cross-Lingual Inconsistency"
authors: ["Lucas Bandarkar", "Alan Ansell", "Trevor Cohn"]
year: 2026
doi: "10.48550/arxiv.2603.17102"
doi_type: arxiv-repository-doi
arxiv: "2603.17102v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2603.17102"
latest_url: "https://arxiv.org/abs/2603.17102"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "1ed647ea94efbaad6717602fa667e9abce61d523d5e9762bb02439cc2dec7853"
arxiv_abs_html_sha256: "76804785406f0e6ed312f1151a2257ce9a317cedde007e53bc9b0b53e0e2e284"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Knowledge Localization in Mixture-of-Experts LLMs Using Cross-Lingual Inconsistency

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

- `Digest: November 9`; ledger line 346; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Knowledge Localization in Mixture-of-Experts LLMs Using Cross-Lingual Inconsistency** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): The method contrasts mixture-of-experts routing on difficult factual questions between languages where the model answers correctly and languages where it fails, then applies a statistical contrastive analysis to router logits to isolate a small set of experts important for the knowledge. Deactivating about 20 out of 6000 experts leaves the model unable to answer correctly in over 40% of cases, which the authors read as a necessity test for those experts. ([abstract](https://arxiv.org/abs/2603.17102))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a cross-lingual natural-experiment design for causal localization that 9D could borrow wherever a behaviour varies across matched inputs, and it reports a necessity test rather than a probe score. Abstract-only: it measures answer correctness after ablation in one mixture-of-experts setting, not sufficiency of the identified experts, robustness across other languages or tasks, or any relation between the localization and training-data value. ([abstract](https://arxiv.org/abs/2603.17102))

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

- Current record page: https://arxiv.org/abs/2603.17102
- Versioned PDF: https://arxiv.org/pdf/2603.17102v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.17102 (captured bytes SHA-256 `1ed647ea94efbaad6717602fa667e9abce61d523d5e9762bb02439cc2dec7853`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 346

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

