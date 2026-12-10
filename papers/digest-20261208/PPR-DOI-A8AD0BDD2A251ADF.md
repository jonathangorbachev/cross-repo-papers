---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A8AD0BDD2A251ADF
title: "Finite-Round Theory of Discrete Diffusion: Dependency Depth and Space-Time Information Bounds"
authors: ["Zheng Chen", "Bin Zheng", "Haohao Huang", "Anlong Chen"]
year: 2026
doi: "10.48550/arxiv.2612.09773"
doi_type: arxiv-repository-doi
arxiv: "2612.09773v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.09773"
latest_url: "https://arxiv.org/abs/2612.09773"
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
categories: ["cs.LG", "cs.IT"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69"
datacite_json_sha256: "520a64a76e433ecc3b3f69b9060cbc4a2cec5eddbe3fc9f218bcb934a3e2c8a8"
arxiv_abs_html_sha256: "e820ef0a399756d32345d86dd3ca2af0b4ee640db9e0f42d7ddc103359016a57"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Finite-Round Theory of Discrete Diffusion: Dependency Depth and Space-Time Information Bounds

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

- `Digest: December 8`; ledger line 384; section: Broader very interesting machine learning; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Finite-Round Theory of Discrete Diffusion: Dependency Depth and Space-Time Information Bounds** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Separating continuous-time horizon, score evaluations, and sequential rounds, the authors prove that a coordinate-local CTMC denoiser reaches reverse KL at most epsilon on a depth-h, indegree-k DAG with minimum conditional mass alpha > 0 in O(h[1 + [log(d/(alpha epsilon))]+]) bounded-rate rounds, whereas any independently initialized synchronous graph-local sampler reaching TV <= delta < 1/2 requires at least r_C(u, v) + ceil(J_{p,delta}(u, v)/B_C) rounds—showing propagation delay and cut-capacity transfer add rather than taking their maximum. On radius-R trees with edge budget B >= log 2, packet pipelining achieves tight Theta(R + m/B) copy complexity and Theta(R + H(Z)/B) exact broadcast-latent scaling, finishing in R + n - 1 rounds across all 100 simulated path configurations (11 vs. 32 non-pipelined rounds at R = 4, m = 32, b = 4, n = 8, and 23 vs. 128 at R = 16). ([full text](https://arxiv.org/pdf/2612.09773v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Clarifies when parallel discrete diffusion genuinely reduces sequential generation depth versus merely amortizing independent updates, providing explicit bit-level cut budgets for quantized or sparse-attention diffusion Transformers (e.g., 16,384 bits per boundary token per layer in BF16 vs. 4,096 in INT4 for 4 KV heads of width 128). Purely theoretical apart from synthetic path-copy simulations with no trained diffusion LM experiments, and under global attention across the active sequence (as in Dream and LLaDA-8B-Base) clearance r_C drops to 0 on contiguous splits so multi-round bounds only bind when multi-token block mutual information exceeds the cross-cut KV and remasking transcript. ([full text](https://arxiv.org/pdf/2612.09773v1))

Also listed in the December 9 digest (same identity; the note lives in the December 8 collection):

- `Digest: December 9`; ledger line 256; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Finite-Round Theory of Discrete Diffusion: Dependency Depth and Space-Time Information Bounds** · P2
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest
- `Digest: December 9` finding cell (verbatim): Characterizes sequential round complexity in discrete diffusion language models via dependency depth and cut capacity, proving that on layered DAG factorizations a coordinate-local continuous-time denoiser achieves small reverse KL in rounds linear in dependency depth and logarithmic in sequence length, minimum conditional mass, and target accuracy. A matching space-time cut profile lower bound shows propagation delay and bandwidth limits add rather than taking their maximum—tight on trees with at least one bit per round via packet pipelining—and specializes to quantized diffusion Transformers via cross-cut attention packets and remasking transcripts. ([abstract](https://arxiv.org/abs/2612.09773))
- `Digest: December 9` relevance and boundary cell (verbatim): Strong theoretical account of discrete diffusion dynamics and parallel generation limits, clarifying when multi-token unmasking truly reduces sequential depth. Abstract-only: purely theoretical asymptotic bounds without empirical validation on trained discrete diffusion models or explicit constant factors. ([abstract](https://arxiv.org/abs/2612.09773))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Layered CTMC upper bound separates sequential depth h (governing phases) from maximum indegree k (governing conditional table size). — O(h[1 + [log(d/(alpha epsilon))]+]) rounds, O(dS^(k+1)) entries (p. 3): "Theorem 1 cleanly separates sequential depth from representation size: depth h governs the number of phases, whereas maximum indegree k governs table complexity."
- Space-time cut profile proves local propagation delay and bandwidth-limited cross-cut transfer add rather than taking their maximum. — N >= r_C(u, v) + ceil(J_{p,delta}(u, v)/B_C) rounds (p. 1): "Our space–time cut profile theorem proves that local propagation delay and bandwidth-limited information transfer add rather than merely taking their maximum."
- On a 9-node path (R = 4, m = 32, b = 4, n = 8), packet pipelining meets the 11-round lower bound versus 32 rounds without pipelining. — 11 rounds (pipelined) vs. 32 rounds (non-pipelined) (p. 6): "Packet pipelining finishes in 11 rounds, whereas waiting R = 4 hops per packet before injecting the next takes Rn = 32 rounds; both protocols rely solely on local packet buffers without conditional rate tables."
- Quantized attention instantiation translates BF16 KV-head widths in open-weight diffusion LMs into explicit per-token cross-cut bit costs. — 16,384 bits per boundary token per layer (BF16) (p. 7): "In open-weight architectures such as Dream-v0-Instruct-7B (Dream Org 2025), four key/value heads of width 128 in BF16 correspond to 2 × 4 × 128 × 16 = 16,384 bits per token per layer."

- Boundary (search pipeline): Purely theoretical apart from synthetic path-copy simulations and analytic bit-budget arithmetic for Transformer architectures; provides no empirical measurements on trained discrete diffusion language models or real sequence benchmarks, and pages 8–16 of the supplement are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.09773v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.09773
- Versioned PDF: https://arxiv.org/pdf/2612.09773v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-01.xml` (SHA-256 `70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09773 (captured bytes SHA-256 `520a64a76e433ecc3b3f69b9060cbc4a2cec5eddbe3fc9f218bcb934a3e2c8a8`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2612.09773.html` (SHA-256 `e820ef0a399756d32345d86dd3ca2af0b4ee640db9e0f42d7ddc103359016a57`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 384 (and 256 in the December 9 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
