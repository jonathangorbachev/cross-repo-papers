---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6C275EB49DA64DF9
title: "Reward Bias Substitution: Single-Axis Bias Mitigations Redirect Optimization Pressure"
authors: ["Max Lamparth", "Daniel Fein", "Andreas Haupt", "Marcel Hussing", "Mykel J. Kochenderfer"]
year: 2026
doi: "10.48550/arxiv.2605.27996"
doi_type: arxiv-repository-doi
arxiv: "2605.27996v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.27996"
latest_url: "https://arxiv.org/abs/2605.27996"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "0473ef48d26f103d7c0dc2b7e86dc64abbdb99ff5483618da113918776a3f731"
arxiv_abs_html_sha256: "5f47b5ac0232f4c7acf0540f7088ae830c17ce798174b4295cd12e0be9c26193"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Reward Bias Substitution: Single-Axis Bias Mitigations Redirect Optimization Pressure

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

- `Digest: November 10`; ledger line 435; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Reward Bias Substitution: Single-Axis Bias Mitigations Redirect Optimization Pressure** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Formalizes reward bias substitution, in which a single-axis mitigation that removes one proxy bias redirects optimization pressure onto correlated proxies, and proves that successful mitigation, bias substitution and overcorrection can produce identical observables under every audit-distribution score even when granted oracle access to the true reward. The authors report that none of 30 published preference-learning mitigation works they survey reports the evidence needed to certify successful mitigation, and demonstrate substitution in RLHF, where a length penalty in GRPO shortens responses as intended yet makes the policy overconfident and less accurate on open-ended questions. ([abstract](https://arxiv.org/abs/2605.27996))
- `Digest: November 10` relevance and boundary cell (verbatim): A direct instance of the lab's central question, since it shows that a measurement taken on the audit distribution can be identical across outcomes a decision must distinguish, and it locates the fix in evaluating on the policy-induced distribution while tracking several biases. Abstract-only: the abstract gives no effect sizes for the substitution cases, no independent replication of the survey coding and no evidence that the proposed augmented evaluation closes the gap in practice. ([abstract](https://arxiv.org/abs/2605.27996))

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

- Current record page: https://arxiv.org/abs/2605.27996
- Versioned PDF: https://arxiv.org/pdf/2605.27996v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.27996 (captured bytes SHA-256 `0473ef48d26f103d7c0dc2b7e86dc64abbdb99ff5483618da113918776a3f731`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 435

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

