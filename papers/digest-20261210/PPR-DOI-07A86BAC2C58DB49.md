---
type: paper
provenance: external-literature
paper_id: PPR-DOI-07A86BAC2C58DB49
title: "High-Probability Global Convergence of Stochastic PPO-Clip with Regularized Policy Objectives"
authors: ["Qiming Dai", "Yin Liu", "Zaiwen Wen"]
year: 2026
doi: "10.48550/arxiv.2612.14570"
doi_type: arxiv-repository-doi
arxiv: "2612.14570v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14570"
latest_url: "https://arxiv.org/abs/2612.14570"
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
categories: ["cs.LG", "math.OC"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "3a82f419a5f923fdf806582d4b8d69448a8ce0ad3f0ae6079718aa007772af2f"
arxiv_abs_html_sha256: "2962877542394c657b30eadbcb0a6bca6cdcf0037669231456d882b0323a8053"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# High-Probability Global Convergence of Stochastic PPO-Clip with Regularized Policy Objectives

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

- `Digest: December 10`; ledger line 149; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **High-Probability Global Convergence of Stochastic PPO-Clip with Regularized Policy Objectives** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): For tabular softmax policies in discounted finite MDPs with forward KL or coercive f-divergence regularization, the paper proves finite-horizon high-probability last-iterate convergence to an explicit bias-and-variance neighborhood under both random reshuffling and fresh sampling (plus exact Δn → 0 under growing geometric-horizon schedules). On 12 finite MDPs (eight nested seeds), random-reshuffling path radius scales with slope 0.930 and complete-pass endpoint error stays below 2.3 × 10^-16 (vs. approximately 1.8 × 10^-2 for with-replacement and fresh controls), while on Pong, Breakout, and BeamRider (five seeds per game, 89/90 runs), regularization cuts median low-ratio mass C_{10^-2} from 0.6512 to at most 9.94 × 10^-4. ([full text](https://arxiv.org/pdf/2612.14570v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Provides the first finite-horizon high-probability pathwise containment and last-iterate convergence analysis for stochastic PPO-Clip under forward KL and coercive f-divergences, separating advantage-estimation bias, mini-batch reshuffling cancellation, and shared-advantage selection covariance for post-training optimization theory. Boundary: convergence proofs assume tabular softmax policies, full-support reference policies, frozen critics, and coercive regularizers (excluding pure reverse KL), with local PL constants exponentially small in 1/λ; in the 5-seed Atari check, regularization lowers low-ratio mass across all 74 completed paired runs yet trails unregularized PPO in median raw-return AUC rank. ([full text](https://arxiv.org/pdf/2612.14570v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Random reshuffling path radius matches the predicted scaling across sample sizes and passes. — slope 0.930 (range 0.922–0.938) (p. 7): "The fitted slope is 0.930, and the individual MDP slopes lie between 0.922 and 0.938."
- Independent advantage estimates suppress clipping branch-selection covariance relative to a shared estimate. — 0.00184 vs. 0.3426 (p. 7): "A shared estimate gives mean absolute covariance 0.3426 between update magnitude and branch selection, while independent estimates reduce it to 0.00184, with every signed interval containing zero."
- Reference regularization reduces low policy-to-reference ratio mass across all completed paired Atari comparisons. — 74/74 paired runs; median 0.6512 to <= 9.94 × 10^-4 (p. 34): "Out of 90 runs, 89 completed, and every one of the 74 completed regularized comparisons attains a smaller C10−2 than its unregularized counterpart (Tables 11 and 12, Figure 5)."
- Algebraic complete-pass cancellation persists in convolutional actor-critic Atari policies compared to four draws with replacement. — median log10 ratio 16.0, 16.2, 16.1 (p. 35): "Across all runs, the median paired log10 ratio of with-replacement to complete-pass endpoint norms is 16.0 on Pong, 16.2 on Breakout, and 16.1 on BeamRider, confirming that algebraic complete-pass cancellation persists with neural-network policies."

- Boundary (search pipeline): In the Atari check, unregularized PPO achieves rank-1 median raw-return AUC while forward KL and reverse KL drop raw-return AUC on Breakout (3.936 and 3.781 vs. 13.798) and BeamRider (584.3 and 589.1 vs. 623.9), showing that suppressing low-ratio mass does not improve returns in those runs; additionally, 1 of 15 reverse χ^2 runs failed to complete, and Atari complete-pass cancellation is measured only at the first continuation update with a frozen reference.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14570v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14570
- Versioned PDF: https://arxiv.org/pdf/2612.14570v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14570 (captured bytes SHA-256 `3a82f419a5f923fdf806582d4b8d69448a8ce0ad3f0ae6079718aa007772af2f`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14570.html` (SHA-256 `2962877542394c657b30eadbcb0a6bca6cdcf0037669231456d882b0323a8053`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 149

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
