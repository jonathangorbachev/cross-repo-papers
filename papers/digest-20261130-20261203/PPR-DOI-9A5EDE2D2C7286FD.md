---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9A5EDE2D2C7286FD
title: "Where, What, and How to Forget: A Causal-Geometric Framework for Selective Capability Unlearning"
authors: ["Akash Das", "Ishan Roy"]
year: 2026
doi: "10.48550/arxiv.2611.35555"
doi_type: arxiv-repository-doi
arxiv: "2611.35555v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35555"
latest_url: "https://arxiv.org/abs/2611.35555"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36"
datacite_json_sha256: "c21ed483d0ef1241f14192ff09d0e0d13e063e65cc8c5482c09ce90fdd404f6f"
arxiv_abs_html_sha256: "e229e3aad00b40d33c08bb5a5e9a557bac75d289e39c0de971dcacdb5945084b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Where, What, and How to Forget: A Causal-Geometric Framework for Selective Capability Unlearning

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

- `Digest: November 30–December 3`; ledger line 463; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Where, What, and How to Forget: A Causal-Geometric Framework for Selective Capability Unlearning** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Formulates selective capability unlearning as a causal-geometric intervention via LOCUS, combining hierarchical bidirectional causal localization, contrastive capability-subspace estimation, utility-aware geometric projection, and localized utility-orthogonal hardening. Evaluated on Qwen3-8B, Gemma-3-4B-IT, and Phi-4-mini-instruct across WMDP biological, cybersecurity, and chemical tasks, LOCUS matches competitive forgetting while retaining substantially more general utility than global baselines and slowing recovery under steering, relearning, and adversarial LoRA fine-tuning, though strong adaptation can partially restore capabilities. ([abstract](https://arxiv.org/abs/2611.35555))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Combines mechanistic localization with safety-critical unlearning to improve the forgetting-utility trade-off and tamper resistance on hazardous knowledge benchmarks. Abstract-only: omits WMDP and retained-utility scores, baseline names, relearning step budgets, and LoRA recovery margins. ([abstract](https://arxiv.org/abs/2611.35555))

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

- Current record page: https://arxiv.org/abs/2611.35555
- Versioned PDF: https://arxiv.org/pdf/2611.35555v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-08.xml` (SHA-256 `00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35555 (captured bytes SHA-256 `c21ed483d0ef1241f14192ff09d0e0d13e063e65cc8c5482c09ce90fdd404f6f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35555.html` (SHA-256 `e229e3aad00b40d33c08bb5a5e9a557bac75d289e39c0de971dcacdb5945084b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 463

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
