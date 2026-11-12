---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5E23D34C1D125BCD
title: "The Surprising Effectiveness of Deleting Weights in LLM Post-Training"
authors: ["Jack Lu", "Zhenbang Yang", "Mike Lasby", "Tejas Pote", "Yani Ioannou", "Mengye Ren"]
year: 2026
doi: "10.48550/arxiv.2611.10866"
doi_type: arxiv-repository-doi
arxiv: "2611.10866v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10866"
latest_url: "https://arxiv.org/abs/2611.10866"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Memory writing, consolidation, and support validity"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "d90149d0df8edb48dd7f95376df6b264cb341257adffe82eaf51252043386614"
arxiv_abs_html_sha256: "57771efb76ef24262c8f13a16d088e2fcb8cd6956bdc01fe9784c86aa80cc4e4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# The Surprising Effectiveness of Deleting Weights in LLM Post-Training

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

- `Digest: November 10`; ledger line 187; section: Memory writing, consolidation, and support validity; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **The Surprising Effectiveness of Deleting Weights in LLM Post-Training** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Deletion Tuning learns a binary mask over the gate projection of transformer blocks and zeroes fewer than 0.05% of a pretrained model's weights with no other modification, which the authors report matches full fine-tuning at scale across reinforcement learning with verifiable rewards, supervised fine-tuning and on-policy distillation. The trained mask is reported to be hundreds to thousands of times smaller than the corresponding full fine-tuning checkpoint, and under reinforcement learning prior-task accuracy stays near the base level while full fine-tuning, LoRA and random sparse fine-tuning lose up to 5.4 points. ([abstract](https://arxiv.org/abs/2611.10866))
- `Digest: November 10` relevance and boundary cell (verbatim): This is the strongest retention comparator in the batch, since a very small structured weight change carries a new capability in three post-training regimes, which reframes a memory write as a sparse mask rather than a full update. Abstract-only: the models, data and evaluation suites are unnamed, matching full fine-tuning at scale is given no metric or tolerance, and geometric closeness to full fine-tuning on three measures does not show that the deleted weights are the mechanism of the capability. ([abstract](https://arxiv.org/abs/2611.10866))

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

- Current record page: https://arxiv.org/abs/2611.10866
- Versioned PDF: https://arxiv.org/pdf/2611.10866v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10866 (captured bytes SHA-256 `d90149d0df8edb48dd7f95376df6b264cb341257adffe82eaf51252043386614`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 187

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

