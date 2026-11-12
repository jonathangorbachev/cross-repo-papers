---
type: paper
provenance: external-literature
paper_id: PPR-DOI-09BF886FBDB267B3
title: "Recursive memory for prediction and generation"
authors: ["Pengbin Feng", "Chunlei Meng"]
year: 2026
doi: "10.48550/arxiv.2611.13760"
doi_type: arxiv-repository-doi
arxiv: "2611.13760v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13760"
latest_url: "https://arxiv.org/abs/2611.13760"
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
categories: ["stat.AP", "cs.IT"]
primary_category: "stat.AP"
digest_date: 2026-11-11
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af"
datacite_json_sha256: "63429be8a97e4890108b501a72aecd0e2b080dbd8f9593118f285c202219e614"
arxiv_abs_html_sha256: "966909e9ff6551f4d35a8272969bc974eacb58f764131b29f428d41822d1932c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Recursive memory for prediction and generation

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

- `Digest: November 11`; ledger line 186; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Recursive memory for prediction and generation** · P2
- `Digest: November 11` status/evidence cell (verbatim): Cross-list; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): For a known positive two-state HMM, future-event queries cost Θ(log(1/ε)) bits at every horizon while unifilar generation costs Θ(log(T/ε)); at ε = 0.1 the query observer needs 6 states in the lower bound (29 reachable, 5 bits), whereas total-KL generation at T = 100 needs 4 in the lower bound and 51 reachable (6 bits). Keeping a window count current at n = 512, δ = 0.02 and count tolerance E ≈ 2.4997 takes at most 47 bits for log-probability error 0.0995121, against a 1143-bit queue bound and a 512-bit exact register. ([full text](https://arxiv.org/pdf/2611.13760v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The bound says what a fixed-size state can and cannot keep current, which is a real constraint on a CELL-style memory design. It concerns known stationary sources and no learner, so it cannot rank memory designs by their realised cost. ([full text](https://arxiv.org/pdf/2611.13760v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Query answering is horizon-free: a rounded filter answers every future-event query to relative error epsilon with O(log(1/epsilon)) bits, however far ahead the event lies. — Theorem 3.1, state count 1 + (1 + 2L/eta)^(m-1) with eta = (1-kappa)epsilon; Theorem 3.2 gives Theta(log(1/epsilon)) for the two-state class. (p. 1): "For a known hidden Markov source with positive transition probabilities, a state of O(log(1/ε)) bits answers every question about the future to accuracy ε, however far ahead it looks, because the Bayesian filter forgets its rounding errors."
- At epsilon = 0.1 the query observer needs 6 states in the lower bound but only 29 reachable states (5 bits) for every horizon, while unifilar generation grows with T. — Table 3, epsilon = 0.1: event queries, all T, lower 6 (3 bits), full grid 72, reachable 29 (5); uniform-word generation T = 100: 6 / 4590 / 257 (9 bits); T = 10000: 11 / 458825 / 3139 (12 bits); total-KL generation T = 100: 4 / 225 / 51 (6 bits); T = 10000: 11 / 2198 / 183 (8 bits). (p. 14): "The query observer uses 29 reachable states for every horizon. The private simulator adds two hidden-state labels, for 29 + 2 = 31 states, or five bits."
- For the n = 512 delayed-copy window, a completed-block estimator holds the count in at most 47 bits and reaches log-probability RMS 0.0995121, while the general queue bound is 1143 bits, above an exact register's 512 bits. — Section 5.3: n = 512, delta = 0.02, B = 99, M = 6, count tolerance E = 2.49966663. (p. 17): "This uses K ≤ 99 · 1006 states, or at most 47 bits. The queue used for Theorem 5.1 has a capacity bound of 1143 bits at these parameters, more than the 512 bits of an exact register."
- The uniform, every-history criterion is far more expensive than mean-square: at least 102 bits are needed, and the uniform carry construction with block length 3 uses at most 174 bits at absolute log-probability error 0.08001066. — Proposition 5.3 and Table 4: lower bound floor(512/(floor(2E)+1)) = 102; upper 512/3 + ceil(log2 6) = 174. (p. 17): "Requiring absolute log probability error at most 0.1 on every history instead needs at least 102 bits; the uniform carry construction uses at most 174."
- A private-state generator that draws a hidden regime from the retained belief removes the horizon term: optimal memory is again Theta(log(1/epsilon)), uniformly in T. — Corollary 4.5; for the two-regime model the two private labels take the observer from 29 to 31 states, five bits. (p. 2): "With the labels of both phases counted, the optimal memory is again Θ(log(1/ε)) bits, uniformly in T (Corollary 4.5)."
- The converse applies to autoregressive students: a student whose state is determined by the prompt and emitted tokens pays at least the summed quantization error of the teacher's next-token laws, and the bit count must cover every persistent buffer, including a growing cache. — Equation 6.2: DKL(Px||Qx) >= 2 * sum_{j=0}^{T-1} D_Kj(mu_j,x); a b-bit student has Kj <= 2^b. (p. 19): "With fixed weights and deterministic updates, a student with b bits of persistent state has Kj ≤ 2b , whatever its architecture or training, and a cache that grows with the context enters through Kj ."

- Boundary (search pipeline): Does not establish that any trained recurrent or state-space model attains these bounds, nor measure the predictor quantization dimension for a real teacher, and it runs no learner on any task. The window result is proved for one delayed-copy family under mean-square loss, not for arbitrary statistics or losses.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13760v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13760
- Versioned PDF: https://arxiv.org/pdf/2611.13760v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13760 (captured bytes SHA-256 `63429be8a97e4890108b501a72aecd0e2b080dbd8f9593118f285c202219e614`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 186

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

