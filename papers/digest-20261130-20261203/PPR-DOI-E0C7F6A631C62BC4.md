---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E0C7F6A631C62BC4
title: "What Should Remain After Forgetting? Rethinking LLM Unlearning as Predictive Posterior Correction"
authors: ["Jingyue Cong", "Andy Song", "Alexis Horde-Vo", "Kai Wei", "Li Shen", "Yameng Peng", "Feng Liu", "Estrid He"]
year: 2026
doi: "10.48550/arxiv.2611.40439"
doi_type: arxiv-repository-doi
arxiv: "2611.40439v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40439"
latest_url: "https://arxiv.org/abs/2611.40439"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb"
datacite_json_sha256: "a6ed802b49578a4ec5c251eaa8566bd08f1c1d53ca414356e68a8a3e79d3142a"
arxiv_abs_html_sha256: "d8c3e2fa7ca3e869b9caf2e652c282ef91eb40be7862f3f8b9d6f399010dcf50"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# What Should Remain After Forgetting? Rethinking LLM Unlearning as Predictive Posterior Correction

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

- `Digest: November 30–December 3`; ledger line 430; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **What Should Remain After Forgetting? Rethinking LLM Unlearning as Predictive Posterior Correction** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Formulates counterfactual LLM unlearning as recovering the retain-only predictive posterior and proposes EASE, an inference-time logit-space method using lightweight deletion and compensation assistants to subtract forget-neighbor evidence while restoring nearby retain-supported predictions. On TOFU and MUSE, EASE achieves the best aggregate score in 5/6 main TOFU settings, cuts mixed-query semantic leakage by 22.2%, and matches or exceeds full-retain baselines using 9x fewer retain examples. ([abstract](https://arxiv.org/abs/2611.40439))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Addresses unlearning in mixed-evidence regimes with formal posterior-recovery guarantees instead of destructive refusal or likelihood-suppression surrogates. Abstract-only: omits base model families and sizes, MUSE-specific metrics, inference overhead of running two assistants, and robustness to weight-level relearning attacks. ([abstract](https://arxiv.org/abs/2611.40439))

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

- Current record page: https://arxiv.org/abs/2611.40439
- Versioned PDF: https://arxiv.org/pdf/2611.40439v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-14.xml` (SHA-256 `de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40439 (captured bytes SHA-256 `a6ed802b49578a4ec5c251eaa8566bd08f1c1d53ca414356e68a8a3e79d3142a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40439.html` (SHA-256 `d8c3e2fa7ca3e869b9caf2e652c282ef91eb40be7862f3f8b9d6f399010dcf50`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 430

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
