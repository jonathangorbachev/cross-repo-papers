---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5F2BA99BAA2BF7A6
title: "Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards"
authors: ["Song Yu", "Li Li", "Zhenming Wu"]
year: 2026
doi: "10.48550/arxiv.2611.09448"
doi_type: arxiv-repository-doi
arxiv: "2611.09448v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09448"
latest_url: "https://arxiv.org/abs/2611.09448"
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
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "2c9980fca82408fbe503857eba8053519a18b2d2a9c06ecfe37648b6771f95c0"
datacite_json_sha256: "1e09e0caa9ef34d2d916de30623737b809d1f643ecf5044cd4bc63e6e87a8b49"
arxiv_abs_html_sha256: "fbaaf65b6f07af396937c8d154ec9e47b54af118ce0f88cd4cd48af154efe6d2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards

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

- `Digest: November 9`; ledger line 355; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Across six RLVR objectives on Qwen2.5-3B and 7B, global entropy does not order accuracy: GTPO drives entropy near zero yet retains 61.0% and 71.0% MATH500 greedy accuracy, and effective-mode retention falls to 83.7% at 3B and 85.9% at 7B. Verifier-failed trajectories carry more token entropy in all 12 paired comparisons (10 intervals exclude equality), and the covariance approximation predicts the sign of entropy change in 95.5% of 44 transitions. ([full text](https://arxiv.org/pdf/2611.09448v1))
- `Digest: November 9` relevance and boundary cell (verbatim): The contribution is a diagnostic decomposition, not a control policy: it shows which uncertainty falls away, but no experiment uses RCEA to choose data or an objective and improve a later run. It rests on one seed and one model family at two scales, so neither the 95.5% covariance sign agreement nor the mode-retention association (Spearman 0.812 at 3B) is replicated. ([full text](https://arxiv.org/pdf/2611.09448v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Endpoint leaders change with scale and metric — Clip-Cov 27.75% five-benchmark macro accuracy at 3B; KL-Cov 35.72% at 7B (p. 5): "Clip-Cov has the highest 3B five-benchmark macro accuracy (27.75%), whereas KL-Cov leads at 7B (35.72%)."
- Near-zero entropy does not prevent nontrivial accuracy — GTPO retains 61.0% at 3B and 71.0% at 7B MATH500 greedy accuracy with training entropy close to zero (p. 5): "Most sharply, GTPO drives training entropy close to zero early, yet retains 61.0% and 71.0% MATH500 greedy accuracy at 3B and 7B."
- Failed trajectories carry more token entropy than successful ones under a common-question comparison — 12 of 12 paired failed/successful entropy ratios exceed one; bootstrap intervals exclude equality for 10 (p. 5): "All 12 paired estimates exceed one, and bootstrap intervals exclude equality for 10"
- All reportable trained endpoints contract correct-solution-mode breadth — effective-mode retention 83.7% to 99.9% at 3B and 85.9% to 96.2% at 7B (p. 5): "audited effective-mode retention ranges from 83.7% to 99.9% at 3B and from 85.9% to 96.2% at 7B"
- The local covariance approximation predicts the direction and magnitude of adjacent-checkpoint entropy change — 42 of 44 transitions (95.5%), Spearman rho 0.986, Pearson r 0.968, slope 0.993, R2 0.937 (p. 6): "the covariance approximation predicts the sign of the observed entropy change in 42 cases (95.5%), with Spearman ρ = 0.986, Pearson r = 0.968, slope 0.993, and R2 = 0.937"
- Positive chosen-token covariance is far more tail-concentrated in failed prefixes — q99 share 4.6% to 18.2% in successful-prefix strata vs 70.4% to 99.3% in failed-prefix strata; gaps 65.8 to 83.7 percentage points (p. 6): "the q99 tail accounts for 4.6–18.2% of positive chosen-token covariance within successful-prefix strata but 70.4–99.3% within failedprefix strata, gaps of 65.8–83.7 percentage points"

- Boundary (search pipeline): Does not establish that RCEA-guided control improves training, or that entropy allocation causes accuracy: the covariance analysis is diagnostic and no intervention uses the decomposition. One seed, one model family and two scales leave both the 95.5% sign agreement and the mode-retention association unreplicated.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09448v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09448
- Versioned PDF: https://arxiv.org/pdf/2611.09448v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-16.xml` (SHA-256 `2c9980fca82408fbe503857eba8053519a18b2d2a9c06ecfe37648b6771f95c0`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09448 (captured bytes SHA-256 `1e09e0caa9ef34d2d916de30623737b809d1f643ecf5044cd4bc63e6e87a8b49`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 355

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

