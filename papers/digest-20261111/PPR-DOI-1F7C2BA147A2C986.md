---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1F7C2BA147A2C986
title: "Tracing Moral Foundations in Large Language Models"
authors: ["Chenxiao Yu", "Bowen Yi", "Farzan Karimi-Malekabadi", "Suhaib Abdurahman", "Jinyi Ye", "Shrikanth Narayanan", "Yue Zhao", "Morteza Dehghani"]
year: 2026
doi: "10.48550/arxiv.2601.05437"
doi_type: arxiv-repository-doi
arxiv: "2601.05437v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2601.05437"
latest_url: "https://arxiv.org/abs/2601.05437"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe"
datacite_json_sha256: "43dacc5c04fd3ac7603fd11590097454d4f2f19b4e87ed8904d369b6ca7de200"
arxiv_abs_html_sha256: "3d7bfecb45b78a716d5340ddd7571d1d93722420771e49aaf6920948cc343a78"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Tracing Moral Foundations in Large Language Models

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

- `Digest: November 11`; ledger line 300; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Tracing Moral Foundations in Large Language Models** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v4; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Across 14 base and instruction-tuned LLMs from four families (Llama, Qwen2.5, Qwen3-MoE and Mistral) and scales from 7B to 70B, the paper combines layer-wise analysis of moral-foundation representations, pretrained sparse autoencoders over the residual stream, and causal steering with dense vectors and sparse features. It reports that models represent and distinguish moral foundations in a way that aligns with human judgments, that this geometry emerges from pretraining and is selectively rewired by post-training, and that steering along either dense vectors or sparse features produces predictable shifts in foundation-relevant behavior. ([abstract](https://arxiv.org/abs/2601.05437))
- `Digest: November 11` relevance and boundary cell (verbatim): It upgrades a probe-like internal measurement to a causal steering test, which is the step 9D's interpretability program treats as the difference between describing a representation and showing it is used. Abstract-only: the number of steering conditions, the held-out evaluation and the effect sizes are not given, so the abstract does not establish that the directions are stable across prompts or that moral-foundation geometry is causally used in unprompted behavior. ([abstract](https://arxiv.org/abs/2601.05437))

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

- Current record page: https://arxiv.org/abs/2601.05437
- Versioned PDF: https://arxiv.org/pdf/2601.05437v4
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-01.xml` (SHA-256 `16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.05437 (captured bytes SHA-256 `43dacc5c04fd3ac7603fd11590097454d4f2f19b4e87ed8904d369b6ca7de200`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 300

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

