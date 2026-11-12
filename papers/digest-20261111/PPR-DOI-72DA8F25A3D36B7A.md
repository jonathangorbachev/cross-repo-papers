---
type: paper
provenance: external-literature
paper_id: PPR-DOI-72DA8F25A3D36B7A
title: "A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets"
authors: ["Audrey Huang", "Nan Jiang", "Sham M. Kakade", "Sadhika Malladi", "Akshay Krishnamurthy", "Dylan J. Foster"]
year: 2026
doi: "10.48550/arxiv.2611.14467"
doi_type: arxiv-repository-doi
arxiv: "2611.14467v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14467"
latest_url: "https://arxiv.org/abs/2611.14467"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d"
datacite_json_sha256: "79c3838444548d57d82d08e02b2ddd7bd0eb050a9adbb9797ce1826b61956adb"
arxiv_abs_html_sha256: "00641861fb9793ebf18303f42b045ea1b14cb176a29e82a378c6cebf8b1a33b7"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets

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

- `Digest: November 11`; ledger line 381; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): REINFORCE with exact gradients and KL to the base model needs exponentially many steps from a base with coverage Cbase ≤ 6, while in the paper's bandit APMD reaches reward 0.99 in 520 steps at K = 10 against 7,364 for REINFORCE. ([full text](https://arxiv.org/pdf/2611.14467v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The result is a bandit-level convergence statement with no language-model experiment, so it informs how 9D should regularize and reset an RL stage but does not establish that any measured post-training gain comes from coverage preservation. ([full text](https://arxiv.org/pdf/2611.14467v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A base model with constant coverage can still be driven into coverage collapse by REINFORCE. — Cbase ≤ 6 in Theorem 2.1's instance; coverage grows to an exponentially large value while expected reward increases monotonically. (p. 5): "The problem is that, in the first phase of training, Cπt
grows from Cbase ≤ 6 to an exponentially large value"
- In the paper's illustration, APMD with K = 10 reaches reward 0.99 faster than K = 100. — 520 steps versus 2,911 steps for K = 100. (p. 46): "The choice K = 10 reaches reward
0.99 fastest, in 520 steps, compared with 2,911 for K = 100."
- The 10,000-step budget is longer than REINFORCE needs to first reach reward 0.99. — REINFORCE first reaches reward 0.99 at step 7,364. (p. 46): "The common budget of 10,000 steps extends beyond REINFORCE’s first
attainment of reward 0.99, at step 7,364."
- APMD's learned policies preserve coverage and inherit the mirror-descent rate. — At least half the base model's optimal-response probability for most prompts; J* − J(πT) ≤ log(2Cbase)/(ηT). (p. 8): "The learned policies also
preserve coverage, meaning that, for most prompts, every iterate generates an optimal response at least half as
often as the base model."
- Kimi-style squared-loss algorithms get the paper's first end-to-end global convergence guarantee. — Corollary 4.1, under softmax linear policies. (p. 15): "To our knowledge, Corollary 4.1 gives the first end-to-end global convergence guarantee for a Kimi-style
algorithm."
- The normalizer baseline trades gradient steps for sampled responses relative to the mean baseline. — A factor 1/√ε saved in outer iterations and gradient steps, a factor 1/ε more sampled responses (Table 1). (p. 103): "For fixed problem parameters as ε → 0, the bounds for the normalizer baseline save a factor of 1/ √
ε in outer
iterations and gradient steps"

- Boundary (search pipeline): It does not establish that coverage collapse occurs in trained language models, that APMD's improvement survives stochastic gradients and nonlinear policies, or that the ε-exponents describe any measured PPO/GRPO run; the illustration is a single deterministic bandit with exact gradients.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14467v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14467
- Versioned PDF: https://arxiv.org/pdf/2611.14467v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-32.xml` (SHA-256 `94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14467 (captured bytes SHA-256 `79c3838444548d57d82d08e02b2ddd7bd0eb050a9adbb9797ce1826b61956adb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 381

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

