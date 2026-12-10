---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B9F35E19B52F959A
title: "Statistical mechanics of episodic memory in LLMs"
authors: ["Huck Stepanyants", "Xu Pan", "Daniel Lee", "Haim Sompolinsky"]
year: 2026
doi: "10.48550/arxiv.2611.36995"
doi_type: arxiv-repository-doi
arxiv: "2611.36995v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.36995"
latest_url: "https://arxiv.org/abs/2611.36995"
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
categories: ["cond-mat.dis-nn"]
primary_category: "cond-mat.dis-nn"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "8168b62f4670128e4f4d7d5a841f95d807aca9f2f5ee5b718b983f559e0608c0"
datacite_json_sha256: "e8a9261dd5c7a38d09f0ab047d89814db8f68d080df46c0ab45e1943759ac391"
arxiv_abs_html_sha256: "99b771b0d7e82db8990f5132f251019ad7aef56cac846b8ff5fecd6c6c5f1b5a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Statistical mechanics of episodic memory in LLMs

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

- `Digest: November 30–December 3`; ledger line 492; section: Model dynamics and physics; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Statistical mechanics of episodic memory in LLMs** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Using statistical mechanics and replica symmetry breaking to analyze gated LoRA fine-tuning on an LLM's penultimate weight matrix, the authors show that episodic sequences of length P require O(1) parameters per association rather than the O(P) of classical recurrent models, with capacity decreasing only logarithmically in vocabulary size. Pretrained weights convert a vanishing retrieval margin into a finite one and induce prediction-error coding where association strength grows with surprise under the pretrained network. ([abstract](https://arxiv.org/abs/2611.36995))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides rare statistical-physics theory explaining why per-episode LoRA adapters store continual memories efficiently atop pretrained representations. Abstract-only: empirical LLM architectures, tested sequence lengths, cross-episode interference dynamics, and exact simulation discrepancies are not stated. ([abstract](https://arxiv.org/abs/2611.36995))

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

- Current record page: https://arxiv.org/abs/2611.36995
- Versioned PDF: https://arxiv.org/pdf/2611.36995v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-09.xml` (SHA-256 `8168b62f4670128e4f4d7d5a841f95d807aca9f2f5ee5b718b983f559e0608c0`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.36995 (captured bytes SHA-256 `e8a9261dd5c7a38d09f0ab047d89814db8f68d080df46c0ab45e1943759ac391`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.36995.html` (SHA-256 `99b771b0d7e82db8990f5132f251019ad7aef56cac846b8ff5fecd6c6c5f1b5a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 492

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
