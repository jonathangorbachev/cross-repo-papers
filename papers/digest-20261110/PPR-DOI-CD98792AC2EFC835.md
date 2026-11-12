---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD98792AC2EFC835
title: "Remembering to Reason: Structured Memory for Scene and Workflow Understanding in Robot-Assisted Surgery"
authors: ["Zhiran Zhang", "Hu Wang", "Yichen Wu", "Yutong Xie"]
year: 2026
doi: "10.48550/arxiv.2611.10917"
doi_type: arxiv-repository-doi
arxiv: "2611.10917v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10917"
latest_url: "https://arxiv.org/abs/2611.10917"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "8ce1d5f2637a3901871daea392cf868da9f9440d03260235cdfa2b6f7995140e"
arxiv_abs_html_sha256: "c3402f8860b1f55bd9e785ecb7a9b46e42e1a7f48ba4f9e8dcb334476f17597f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Remembering to Reason: Structured Memory for Scene and Workflow Understanding in Robot-Assisted Surgery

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

- `Digest: November 10`; ledger line 256; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Remembering to Reason: Structured Memory for Scene and Workflow Understanding in Robot-Assisted Surgery** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): MemSurg builds a structured memory graph of timestamped entity categories, locations, motion cues and interaction summaries, linked both chronologically and by recurring entity, then retrieves task-adaptively to supply evidence-grounded prompts for scene and workflow reasoning in surgical video. On robot-assisted prostatectomy and two complementary surgical benchmarks the authors report a 10.43-percentage-point gain over SurgRAW with GPT-4o, 6.52 points added by memory conditioning under matched Qwen3-VL-8B fine-tuning, and 7.04 points from an inference-time plug-in on EndoChat. ([abstract](https://arxiv.org/abs/2611.10917))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a worked example of the memory unit a long-horizon embodied system needs, timestamped, entity-linked and retrieved per task rather than dumped as a transcript. Abstract-only: benchmark sizes and the retrieval budget are not given, the comparison is against named model baselines rather than a matched-context control, and none of the three gains isolates memory content from the extra prompt tokens it supplies. ([abstract](https://arxiv.org/abs/2611.10917))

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

- Current record page: https://arxiv.org/abs/2611.10917
- Versioned PDF: https://arxiv.org/pdf/2611.10917v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10917 (captured bytes SHA-256 `8ce1d5f2637a3901871daea392cf868da9f9440d03260235cdfa2b6f7995140e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 256

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

