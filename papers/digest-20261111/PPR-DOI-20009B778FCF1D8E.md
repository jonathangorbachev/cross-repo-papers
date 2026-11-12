---
type: paper
provenance: external-literature
paper_id: PPR-DOI-20009B778FCF1D8E
title: "An Analytical Model of Compute-limited Multistage Training Pipelines"
authors: ["Nishil Patel", "Jin Hwa Lee", "Basile Confavreux", "Andrew Saxe"]
year: 2026
doi: "10.48550/arxiv.2611.13276"
doi_type: arxiv-repository-doi
arxiv: "2611.13276v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13276"
latest_url: "https://arxiv.org/abs/2611.13276"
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
categories: ["cs.LG"]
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
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "7c07364433a7f9e80e9624a13ab0a425ddd6c5ef9345b36882f0764cb888bd26"
arxiv_abs_html_sha256: "934adf52b4d837919b0a6c9775a27980cbe37d7d3b268fc578dd65b2f30164d4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# An Analytical Model of Compute-limited Multistage Training Pipelines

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

- `Digest: November 11`; ledger line 370; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **An Analytical Model of Compute-limited Multistage Training Pipelines** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): In a teacher–student model with linear-autoencoder pretraining, asymptotic SFT and RL errors both fall as α−1/2 in the pretraining sample ratio α, while the optimal RL share of compute first rises and then falls with the total budget (Figure 5a). ([full text](https://arxiv.org/pdf/2611.13276v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The paper supplies a stage-budget accounting frame, not a per-datapoint value estimate, and its exponents come from an abstract single-layer closure rather than a measured training pipeline. ([full text](https://arxiv.org/pdf/2611.13276v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Asymptotic SFT and RL error follows the α^−1/2 scaling of the representation-dependent Bayes error. — α^−1/2 exponent in Figure 3a; both errors remain above the Bayes bound. (p. 6): "Figure 3a shows that the asymptotic SFT and RL
errors decrease as α−1/2 , matching the scaling of the representation-dependent Bayes error despite
remaining above it."
- Longer SFT warm starts reduce the asymptotic error of subsequent RL. — Excess error relative to a fully warm-started RL run; curves approach a common power-law decay (Figure 3b). (p. 6): "At longer SFT durations, the curves approach a common power-law decay,
indicating similar convergence towards their respective fully warm-started RL asymptotes."
- Better pretraining reduces the excess SFT error caused by label noise at a fixed noise rate. — Excess error falls as α increases at fixed ϵ (Figure 3c). (p. 7): "At fixed ϵ, increasing α
reduces this excess error, showing that better pretraining reduces sensitivity to corrupted supervision"
- Most compute goes to pretraining, and the optimal RL share inside the fine-tuning budget is non-monotonic. — Allocation across pretraining, SFT and RL in Figure 5a. (p. 9): "Most compute is
allocated to pretraining; within the fine-tuning budget there is non-monotonicity in the optimal RL
share."
- At a fixed total budget, noisier intermediate labels increase the optimal RL share. — Optimal RL share versus label noise at a fixed total budget (Figure 5b). (p. 8): "At a fixed total budget, increasing intermediate-label noise increases the
optimal RL share in Figure 5b."
- OLMo-2 1B initialized from SFT checkpoints improves reward faster than the RL-only baseline. — RL-only baseline stays near zero early in training (Figure 4b). (p. 7): "models initialized from SFT checkpoints show faster reward improvement while the
RL-only baseline initially remains near zero."

- Boundary (search pipeline): It does not establish that any real multistage pipeline follows the derived exponents, that the plateau shortening transfers beyond OLMo-2 1B on GSM8K, or that the optimal allocation is computable where SFT and RL costs are not the assumed 2ρTD^2 per episode.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13276v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13276
- Versioned PDF: https://arxiv.org/pdf/2611.13276v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13276 (captured bytes SHA-256 `7c07364433a7f9e80e9624a13ab0a425ddd6c5ef9345b36882f0764cb888bd26`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 370

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

