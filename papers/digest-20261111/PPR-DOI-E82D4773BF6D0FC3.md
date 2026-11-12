---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E82D4773BF6D0FC3
title: "Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3"
authors: ["Enhao Cui", "Junzhi Yang", "Yaoshun Lin", "Yuhan Feng", "Zijian Chen"]
year: 2026
doi: "10.48550/arxiv.2611.14060"
doi_type: arxiv-repository-doi
arxiv: "2611.14060v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14060"
latest_url: "https://arxiv.org/abs/2611.14060"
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
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af"
datacite_json_sha256: "c7b1ef198b5ff502afd025bb1c884bc8e8eb71d09e819516647d4887a3ab0f07"
arxiv_abs_html_sha256: "d65baa360ef7c68a865694798d56abc38297e1262628cf6ce3339329902e10bb"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3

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

- `Digest: November 11`; ledger line 317; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Where Do Vision-Language Models Get Left and Right? Position-Code Counterfactuals in Qwen2.5-VL, Qwen3-VL and InternVL3** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Mirroring only the ViT width position code reproduces the flipped-image answer on 84.3-93.2% of CV-Bench left-right questions in Qwen2.5-VL-7B, Qwen3-VL-4B and InternVL3-2B, and on 87.5% in Qwen2.5-VL-3B, which is partly a left fallback, while LLM-side id and token-order mirrors change few left-right answers when the ViT code is intact. Post hoc analyses qualify this: on CV-Bench items with located objects random permutations flip 18.9-31.0 points more answers when reversing the objects order than when keeping it, and on What'sUp the share of left-right changes made by random permutations that land on the mirror relation is mostly below chance. ([abstract](https://arxiv.org/abs/2611.14060))
- `Digest: November 11` relevance and boundary cell (verbatim): This is a sufficiency test of one position code by intervention, the kind of causal check 9D's interpretability emphasis asks for before crediting an internal measurement with control. Abstract-only: it places the effect in the global-attention ViT blocks, mostly the last, but does not establish that repairing relation binding, object localization or reference-object use would remove the residual errors, since those repairs are untested. ([abstract](https://arxiv.org/abs/2611.14060))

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

- Current record page: https://arxiv.org/abs/2611.14060
- Versioned PDF: https://arxiv.org/pdf/2611.14060v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14060 (captured bytes SHA-256 `c7b1ef198b5ff502afd025bb1c884bc8e8eb71d09e819516647d4887a3ab0f07`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 317

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

