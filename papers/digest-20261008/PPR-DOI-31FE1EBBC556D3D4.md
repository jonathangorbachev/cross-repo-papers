---
type: paper
provenance: external-literature
paper_id: PPR-DOI-31FE1EBBC556D3D4
title: "Where Success Breaks: Failure-Boundary Learning for Robust Vision-Language-Action Models"
authors: ["Yanzhe Chen", "Zhijun Cao", "Mike Zheng Shou"]
year: 2026
doi: "10.48550/arxiv.2609.06114"
doi_type: arxiv-repository-doi
arxiv: "2609.06114v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.06114"
latest_url: "https://arxiv.org/abs/2609.06114"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3"
datacite_json_sha256: "89459c4973c85cbaf233af1b1736083e8ae078b5ef74dd2e4c491670a1892d80"
arxiv_abs_html_sha256: "ce927abfe0aa715e77c798f490c71741d2cf4a52611173af48742dfb08e3aab1"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Where Success Breaks: Failure-Boundary Learning for Robust Vision-Language-Action Models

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

- `Digest: October 7–8`; ledger line 320; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **Where Success Breaks: Failure-Boundary Learning for Robust Vision-Language-Action Models** · P1 †
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): DLS adapts vision-language-action models from a real-grounded behavioral prior plus simulated co-training, discovers failure boundaries through on-policy digital twin rollouts, and uses privileged simulator states to assign progress-aware signals that directionally shape flow dynamics without action likelihoods or auxiliary critics. Across real-robot manipulation tasks it reports improved robustness over SFT and online RL baselines, especially under randomized initial states and unseen visual conditions. ([abstract](https://arxiv.org/abs/2609.06114))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the abstract reports no numbers, task counts, seeds or matched-compute comparison, so the size of the robustness gain and its controls are unspecified. It bears on failure-aware robot data value and the demonstration-versus-failure-signal asymmetry for VLA adaptation. ([abstract](https://arxiv.org/abs/2609.06114))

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

- Current record page: https://arxiv.org/abs/2609.06114
- Versioned PDF: https://arxiv.org/pdf/2609.06114v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-10.xml` (SHA-256 `956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.06114 (captured bytes SHA-256 `89459c4973c85cbaf233af1b1736083e8ae078b5ef74dd2e4c491670a1892d80`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 320

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

