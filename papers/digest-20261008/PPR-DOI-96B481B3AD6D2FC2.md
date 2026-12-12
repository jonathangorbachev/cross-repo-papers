---
type: paper
provenance: external-literature
paper_id: PPR-DOI-96B481B3AD6D2FC2
title: "Altered Thoughts, Altered Actions: Reasoning Chain as Control Surface for a Vision-Language-Action Policy"
authors: ["Tuan Duong Trinh", "Basim Azam", "Mohammed Ishaq Ansari", "Mohammed Yaqoob Ansari", "Naveed Akhtar"]
year: 2026
doi: "10.48550/arxiv.2603.12717"
doi_type: arxiv-repository-doi
arxiv: "2603.12717v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2603.12717"
latest_url: "https://arxiv.org/abs/2603.12717"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5"
datacite_json_sha256: "ee96e70917eb28153f0340e6dbf1f147d36197c51a1c6c65c2e5436b19641e6d"
arxiv_abs_html_sha256: "05b810cb5e24fd14dd0c224270ddeb8540fbb1e56eca012b7fa753bbc206f6dc"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Altered Thoughts, Altered Actions: Reasoning Chain as Control Surface for a Vision-Language-Action Policy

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

- `Digest: October 7–8`; ledger line 318; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Altered Thoughts, Altered Actions: Reasoning Chain as Control Surface for a Vision-Language-Action Policy** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v3; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): In a pre-registered LIBERO-Goal study on DeepThinkVLA, injecting the reasoning chain generated from the clean instruction into a run given a corrupted instruction recovers 47.8 pp of lost success (W+ = 55/55, p = 0.0010), while corrupting the chain with the instruction intact costs 20.8 pp; the 38.0 pp residual falsified the pre-registered 5-15 pp band. ([full text](https://arxiv.org/pdf/2603.12717v3))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Shows a text reasoning intermediate is causally used rather than a restatement of vision, making it simultaneously an oversight surface and an attack surface, but on a single simulated policy in the regime where language alone determines the goal. ([full text](https://arxiv.org/pdf/2603.12717v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Clean, corrupted-instruction and counterfactual success levels on LIBERO-Goal — A 97.3%; C 11.5% (p. 6): "With both channels clean (A), the policy succeeds in 97.3% of episodes. Corrupting
the instruction while the reasoning chain regenerates from it (C) collapses success to 11.5%"
- Pre-registered confirmatory rescue: clean-chain injection over corrupted instruction — +47.8 pp (p. 6): "D exceeds C by 47.8 pp (95% CI [31.7, 63.8], paired d = 1.78)"
- Residual (clean minus D) against the pre-registered 5-15 pp band — 38.0 pp vs 5-15 pp (p. 6): "The observed residual is 38.0 pp,"
- Observed cost of corrupting the reasoning chain with the instruction intact — -20.8 pp (p. 7): "(B) lowers success from A’s 97.3% to 76.5%, a degradation of 20.8 pp"
- Descriptive asymmetry between the two corruption protocols — -17.2 pp (p. 7): "difference, D minus B, is -17.2 pp (95% CI [-30.7, -2.5], paired d = −0.72, n = 10)"
- Forty-task observed backdrop of chain corruption across the four LIBERO suites — 19.3 / 6.2 / 4.7 / 3.2 pp (p. 8): "19.3 pp on Goal, 6.2 pp on Spatial, 4.7 pp on Long, and 3.2 pp
on Object"

- Boundary (search pipeline): Does not establish the result beyond DeepThinkVLA and LIBERO-Goal, does not attribute the 38.0 pp residual to the instruction alone, and measures neither adaptive adversaries nor any physical-system transfer.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2603.12717v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2603.12717
- Versioned PDF: https://arxiv.org/pdf/2603.12717v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-09.xml` (SHA-256 `82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.12717 (captured bytes SHA-256 `ee96e70917eb28153f0340e6dbf1f147d36197c51a1c6c65c2e5436b19641e6d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 318

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

