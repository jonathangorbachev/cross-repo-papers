---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D56B4104C3EE5A5F
title: "Co-Evolving Robot Orchestrators and Policies through Deployment"
authors: ["Xilun Zhang", "Maggie Wang", "Erik Bauer", "Hong-Xing Yu", "Huang Huang", "Jiajun Wu", "Marco Pavone"]
year: 2026
doi: "10.48550/arxiv.2610.09228"
doi_type: arxiv-repository-doi
arxiv: "2610.09228v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09228"
latest_url: "https://arxiv.org/abs/2610.09228"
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
categories: ["cs.RO", "eess.SY"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "971a15ccc4b7f688b0773005e8b6266046d3ac3b659cba0ee94d6a5cdcc54453"
datacite_json_sha256: "6bb8d84e1698c42dcd2fa69539a6ebc6a41f11ec524fa2727710ac9411b26203"
arxiv_abs_html_sha256: "be70723acea3e4f14e566f6996c80b110113d8422ad620839ed196cdd72fc8bc"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Co-Evolving Robot Orchestrators and Policies through Deployment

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

- `Digest: October 7–8`; ledger line 327; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **Co-Evolving Robot Orchestrators and Policies through Deployment** · P1 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The abstract introduces Robo-COP, in which a VLM orchestrator and a policy co-evolve during deployment, curating skill demonstrations from the policy's own executions and adopting each new policy only after it improves the skills it was trained for. Across ten simulated RoboLab tasks it raises mean held-out success from 64.8% to 73.8% over a frozen-policy harness, while fine-tuning on a fixed schedule reaches only 65.8%, and on three real-world tasks it raises held-out success from 38.3% to 50.0%. ([abstract](https://arxiv.org/abs/2610.09228))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the abstract reports no seed counts or variance, no budget matching of curated versus other data and no ablation of the adoption rule. It is directly relevant to deployment-time demonstration curation for a robot policy and to correcting recurring failures from self-generated experience. ([abstract](https://arxiv.org/abs/2610.09228))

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

- Current record page: https://arxiv.org/abs/2610.09228
- Versioned PDF: https://arxiv.org/pdf/2610.09228v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-13.xml` (SHA-256 `971a15ccc4b7f688b0773005e8b6266046d3ac3b659cba0ee94d6a5cdcc54453`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09228 (captured bytes SHA-256 `6bb8d84e1698c42dcd2fa69539a6ebc6a41f11ec524fa2727710ac9411b26203`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 327

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

