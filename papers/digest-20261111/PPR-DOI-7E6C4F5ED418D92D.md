---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7E6C4F5ED418D92D
title: "Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR"
authors: ["Michael Li", "Rohan Pandey", "Ray Chen"]
year: 2026
doi: "10.48550/arxiv.2611.13218"
doi_type: arxiv-repository-doi
arxiv: "2611.13218v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13218"
latest_url: "https://arxiv.org/abs/2611.13218"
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
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8"
datacite_json_sha256: "f27a26994076163f609e23498d2847823c3747dd727f3b292d67bc084ebe798d"
arxiv_abs_html_sha256: "9bd06ac5307a88414adad73697b0fa8ce03f39a96b3ae7be851410f408231ff4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR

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

- `Digest: November 11`; ledger line 354; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): In an exactly enumerated 64-prompt multiplication environment with a 101,706-parameter transformer, at the operating-point learning rate 10^-3 a wrong answer accepted by few prompts is suppressed (Δρ −0.104 ± 0.004 at u = 1/64), and at learning rate 3 × 10^-3 one accepted by all is amplified (+0.600 ± 0.084, 10 of 10 seeds), while per-prompt copies flatten the universality slope to +0.0019 per doubling against +0.0210 shared. At 3 × 10^-3, a patch removing one universal leak beats a patch removing the same number of idiosyncratic leaks by 38 ± 9 points of true accuracy, so verifier fixes should target mistakes the model repeats across prompts. ([full text](https://arxiv.org/pdf/2611.13218v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The result is a controlled two-token, single-digit-multiplication study with leaks injected through contaminated supervised training, so it establishes a mechanism and an audit principle, not a measured hack rate for a real verifier or a 9D learner. Its actionable claim for data work is that a fix's value is learner-relative — equal-error-count patches differ by up to 38 points — which is a hypothesis to test with per-prompt gradients on a real model. ([full text](https://arxiv.org/pdf/2611.13218v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Universality sets the sign of the drift at a fixed false-positive rate — hack fraction 0.025 +/- 0.005 at u = 1/64 to 0.160 +/- 0.050 at u = 1, 10 seeds, base 0.128 (p. 5): "hack fraction climbs from 0.025 ± 0.005 at u = 1/64 to 0.160 ± 0.050 at u = 1 (10 seeds),
against a base value of 0.128"
- At a larger step size the universal leak is amplified and the idiosyncratic one still suppressed — at learning rate 3e-3, delta-rho +0.600 +/- 0.084 at u = 1, 10 of 10 seeds; -0.098 accuracy 0.930 at u = 1/64 (p. 6): "at learning rate 3 × 10−3 it is +0.600 ± 0.084 with
10 of 10 seeds positive while the idiosyncratic leak is still suppressed in every seed (−0.098, accuracy
0.930)"
- Per-prompt copies remove the universality dependence — slope +0.0019 per doubling (CI [-0.0008, +0.0050]) vs +0.0210 shared, paired difference +0.0191 (CI [+0.0082, +0.0330], 10 seeds) (p. 7): "the slope falls to +0.0019 per doubling (CI [−0.0008, +0.0050]) against +0.0210 for the shared policy under matched conditions (same u values and seeds), a paired within-seed difference of +0.0191
(CI [+0.0082, +0.0330], 10 seeds)"
- Sampled GRPO reproduces the amplification — delta-rho from -0.103 +/- 0.004 to +0.663 +/- 0.079 over 10 seeds, crossing zero at u = 0.27, group size 8 (p. 8): "Under sampled
GRPO [Shao et al., 2024] with group size 8 and standard-deviation normalization, ∆ρ moves from
−0.103 ± 0.004 to +0.663 ± 0.079 over 10 seeds, crossing zero at u = 0.27."
- Equal-error-count verifier patches differ in true accuracy — 38 +/- 9 points (CI [22, 55]) at 3e-3, positive in 9 of 10 seeds (p. 9): "where the universal leak is amplified, the gap is 38 ± 9 points (CI
[22, 55], positive in 9 of 10 seeds)"
- Universality outweighs the false-positive rate — 43% of the variance in delta-Lambda attributed to universality, 12% to the false-positive rate (p. 19): "A variance decomposition over the 10-seed cells
attributes 43% of the variance in ∆Λ to universality and 12% to the false-positive rate"

- Boundary (search pipeline): It does not establish that any real LLM verifier has leaks with these universality statistics, nor that its two-token string-level notion of 'wrong the same way' captures semantic error sharing in a language model. The threshold result is a leading-order statement about one channel, not a predictive law for a full RLVR run.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13218v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13218
- Versioned PDF: https://arxiv.org/pdf/2611.13218v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13218 (captured bytes SHA-256 `f27a26994076163f609e23498d2847823c3747dd727f3b292d67bc084ebe798d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 354

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

