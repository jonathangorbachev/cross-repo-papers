---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FA3BAD34FA4AB35B
title: "Theoretical Limits of Language Model Alignment"
authors: ["Lucas Monteiro Paes", "Natalie Mackraz", "Barry-John Theobald", "Federico Danieli"]
year: 2026
doi: "10.48550/arxiv.2605.07105"
doi_type: arxiv-repository-doi
arxiv: "2605.07105v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.07105"
latest_url: "https://arxiv.org/abs/2605.07105"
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
categories: ["cs.LG", "cs.CL", "cs.CY", "cs.IT"]
primary_category: "cs.LG"
digest_date: 2026-12-04
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d"
datacite_json_sha256: "9062d1951574bc20a77c0c8a035978da985de75eced541fc1d47b256a11c1109"
arxiv_abs_html_sha256: "ab8606f93ac4d7185c4fb899704703a648edcac8c02dfc5331b7ff40b1abee29"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Theoretical Limits of Language Model Alignment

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

- `Digest: December 4`; ledger line 192; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Theoretical Limits of Language Model Alignment** · P1
- `Digest: December 4` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Derives a closed-form upper bound on KL-constrained alignment reward improvement governed by a Jeffreys divergence term (reformulated as a base-model covariance estimator) rather than sqrt(KL), and proves that proxy-alignment reward hacking grows exponentially with reward error magnitude and inverse KL penalty while reward ensembling mitigates it. Empirical KL-reward Pareto frontiers on safety and summarization show best-of-N closely approaches the theoretical limit whereas PPO, GRPO, and DPO remain substantially suboptimal. ([abstract](https://arxiv.org/abs/2605.07105))
- `Digest: December 4` relevance and boundary cell (verbatim): Foundational post-training and RLHF theory characterizing why online and offline RL optimizers trail best-of-N on the KL-reward frontier and formalizing reward hacking scaling. Abstract-only: provides no empirical gap magnitudes, model families, reward model details, KL budgets, or N values. ([abstract](https://arxiv.org/abs/2605.07105))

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

- Current record page: https://arxiv.org/abs/2605.07105
- Versioned PDF: https://arxiv.org/pdf/2605.07105v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-00.xml` (SHA-256 `505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.07105 (captured bytes SHA-256 `9062d1951574bc20a77c0c8a035978da985de75eced541fc1d47b256a11c1109`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2605.07105.html` (SHA-256 `ab8606f93ac4d7185c4fb899704703a648edcac8c02dfc5331b7ff40b1abee29`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 192

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
