---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5EEE2455EAEBE064
title: "Probing the Origins of Reasoning Performance: Representational Quality for Mathematical Problem-Solving in RL vs. SFT Fine-Tuned Models"
authors: ["Antyabha Rahman", "Akshaj Gurugubelli", "Omar Ankit", "Kevin Zhu", "Aishwarya Balwani"]
year: 2026
doi: "10.48550/arxiv.2607.26119"
doi_type: arxiv-repository-doi
arxiv: "2607.26119v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.26119"
latest_url: "https://arxiv.org/abs/2607.26119"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c"
datacite_json_sha256: "2e77fab8721a96f4bb3689df2d91c9373a332f5a239b4888cd419a2cf255017f"
arxiv_abs_html_sha256: "4d9e888aa8ba7ca77199f26d53294683184f8ad0c79c4211e14d26a0e7718bf8"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Probing the Origins of Reasoning Performance: Representational Quality for Mathematical Problem-Solving in RL vs. SFT Fine-Tuned Models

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

- `Digest: November 11`; ledger line 305; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Probing the Origins of Reasoning Performance: Representational Quality for Mathematical Problem-Solving in RL vs. SFT Fine-Tuned Models** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper asks which internal representational differences let RL-trained reasoning models outperform supervised fine-tuned ones, and reports that layer-wise linear probes predict answer correctness more accurately in RL-trained models than in instruction-tuned models on synthetic math problems, although output length alone matches the DeepSeek-Math-RL probe on two templates. Mean ablation studies suggest the accuracy drop rises with layer depth in DeepSeek-Math-RL but not in DeepSeek-Math-Instruct, and token counts vary more on lower-accuracy problems, with lower variability in DeepSeek-Math-RL than in DeepSeek-Math-Instruct at high accuracy and higher variability in Olmo-3-Think than in Olmo-3-Instruct. ([abstract](https://arxiv.org/abs/2607.26119))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a direct test of whether an internal probe carries information a behavioral baseline does not, and the output-length control is the comparator 9D's interpretability program should demand before crediting representation quality. Abstract-only: probe accuracies, ablation magnitudes and dataset sizes are absent, the two templates are synthetic, and the comparison is between released checkpoints that may differ in more than RL versus SFT, so the abstract cannot establish that representation quality causes the reasoning advantage. ([abstract](https://arxiv.org/abs/2607.26119))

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

- Current record page: https://arxiv.org/abs/2607.26119
- Versioned PDF: https://arxiv.org/pdf/2607.26119v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-07.xml` (SHA-256 `6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.26119 (captured bytes SHA-256 `2e77fab8721a96f4bb3689df2d91c9373a332f5a239b4888cd419a2cf255017f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 305

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

