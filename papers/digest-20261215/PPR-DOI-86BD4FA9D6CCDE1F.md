---
type: paper
provenance: external-literature
paper_id: PPR-DOI-86BD4FA9D6CCDE1F
title: "One Model, Two Failure Modes: Near-Orthogonal Hallucination Directions in Large Vision-Language Models"
authors: ["Ming Feng", "guanghui Pan", "Liao Wenjie", "Jiaqing Lyu", "Liangjie Zhao"]
year: 2026
doi: "10.48550/arxiv.2612.20803"
doi_type: arxiv-repository-doi
arxiv: "2612.20803v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20803"
latest_url: "https://arxiv.org/abs/2612.20803"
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
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "cbda1f38b01a8b242d4667c684689823db4493cd06ea4b1999f2126ae5441c2a"
arxiv_abs_html_sha256: "69c5aa6b6e38456ec1f9540622db33c126d86ca333c5b9ead487d1703f31b60d"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# One Model, Two Failure Modes: Near-Orthogonal Hallucination Directions in Large Vision-Language Models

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

- `Digest: December 15`; ledger line 208; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **One Model, Two Failure Modes: Near-Orthogonal Hallucination Directions in Large Vision-Language Models** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Across three LVLM architectures, the authors show that open-generation hallucination subspaces and factual-probe evidence subspaces sit at mean principal angles of 79 to 86.5 degrees across every probed layer—near a random baseline and explaining why mitigations fail to transfer—with factual directions leaving CHAIRs unchanged while open-generation directions reduce it from 22.5% to 12.5% and alter at most one of 9,000 POPE decisions. Combining task-aligned soft-gated steering (ORBIT-SG) and conservative claim verification (ORBIT-CV) training-free on LLaVA-1.5 cuts 512-token CHAIRs from 59.6% to 11.8% (an 80% relative reduction) with longer captions than base. ([abstract](https://arxiv.org/abs/2612.20803))
- `Digest: December 15` relevance and boundary cell (verbatim): Strong geometric and causal interpretability result for VLM safety and hallucination control, proving evaluation regime defines nearly orthogonal feature subspaces. Abstract-only: leaves the other two architectures unnamed, omits ORBIT's POPE scores, and lacks caption precision/recall or informativeness trade-offs. ([abstract](https://arxiv.org/abs/2612.20803))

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

- Current record page: https://arxiv.org/abs/2612.20803
- Versioned PDF: https://arxiv.org/pdf/2612.20803v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20803 (captured bytes SHA-256 `cbda1f38b01a8b242d4667c684689823db4493cd06ea4b1999f2126ae5441c2a`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20803.html` (SHA-256 `69c5aa6b6e38456ec1f9540622db33c126d86ca333c5b9ead487d1703f31b60d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 208

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
