---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5F5604F8F2D2D6B3
title: "Thoughtful Prediction for Data-Efficient Pretraining"
authors: ["Jack Hsieh", "Neil Band", "Tengyu Ma", "Tatsunori Hashimoto"]
year: 2026
doi: "10.48550/arxiv.2612.05253"
doi_type: arxiv-repository-doi
arxiv: "2612.05253v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05253"
latest_url: "https://arxiv.org/abs/2612.05253"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-04
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "cd3185010094c71c21b060c2e31589aa428229635b0c7ee09813358508a19fde"
arxiv_abs_html_sha256: "dde192b133fb97ea79b7cbea04a9e7d80480209bab19ce13f6392320bc2dd78b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Thoughtful Prediction for Data-Efficient Pretraining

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

- `Digest: December 4`; ledger line 168; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Thoughtful Prediction for Data-Efficient Pretraining** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): The authors report that alternating warmstart CPT with RLOO reasoning RL (TRIP) on 40M stat.ML arXiv tokens lowers Qwen3-4B validation NLL to 1.2359 nats/token versus 1.2388 for locally certified CPT without thoughts—matching standard CPT trained on 1.94× more unique tokens (1.99× at 80M tokens, and 2.36× after a second round at 40M)—while scaling to Qwen3-8B lowers NLL from 1.1943 to 1.1907 (3.00× data efficiency). In contrast, shared-parameter RL without warmstart fails to beat Qwen3-4B-Base without thoughts (−1.304 nats) across all tested layouts and learning rates, peaking at −1.488 nats for coherent thoughts before collapsing or degenerating. ([full text](https://arxiv.org/pdf/2612.05253v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Directly relevant to pretraining and mid-training under data constraints, demonstrating that warmstarting a predictor to condition on thoughts resolves the reward collapse of prior RL pretraining methods and yields held-out compression gains over tuned CPT. Key boundaries: visible evaluation is restricted to validation NLL (with one sampled thought per 8-token chunk and power-law-interpolated multipliers) without downstream task transfer, multi-seed variance, or compute-matched FLOP comparisons, and pages 13–57 are omitted. ([full text](https://arxiv.org/pdf/2612.05253v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- One round of TRIP with Qwen3-4B on 40M stat.ML tokens reaches 1.2359 validation NLL vs. 1.2388 for CPT without thoughts, matching 1.94× more unique tokens. — 1.94× (1.2359 vs. 1.2388 nats/token) (p. 10): "Lastly, a final step of CPT on those thoughts over the full training set produces pθ1 and reaches 1.94×."
- On 80M stat.ML tokens with Qwen3-4B, warmstart CPT reaches 1.44×, Round-1 RL raises efficiency to 1.70×, and Round-1 CPT reaches 1.99×. — 1.99× (p. 11): "Warmstart CPT with thoughts alone achieves a data efficiency multiplier of 1.44×, Round-1 RL on thoughts raises it to 1.70×, and lastly, Round-1 CPT with thoughts reaches 1.99×."
- Scaling model size from 4B to 8B on 40M tokens increases TRIP data efficiency to 3.00× (1.1907 vs. 1.1943 validation NLL). — 3× (3.00× in Figure 7) (p. 2): "increasing the training corpus from 40M to 80M and 160M tokens, or the model size from 4B to 8B parameters, yields larger gains from the RL phase and allows RL to run stably for longer, with the 8B model matching standard CPT given 3× more tokens (§5.2)."
- Without warmstart CPT, shared-parameter RL never matches Qwen3-4B-Base without thoughts (−1.304 nats), with the best coherent-thought run reaching only −1.488 nats. — −1.488 vs. −1.304 nats (p. 59): "In every run, RL increases the reward, but at no point in any run does conditioning on a thought predict the next token as well as Qwen3-4B-Base does with no thought at all (−1.304 nats; Figure 37, left)."

- Boundary (search pipeline): Visible evaluations measure only held-out validation NLL (with one sampled thought per 8-token chunk and subsampled chunks for intermediate plots) rather than downstream task accuracy or compute-matched FLOP comparisons accounting for thought-generation and RL overhead; seed counts/variance are not reported in the visible main results; and pages 13–57 (containing humanities, second-round, and hyperparameter details) are omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05253v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05253
- Versioned PDF: https://arxiv.org/pdf/2612.05253v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05253 (captured bytes SHA-256 `cd3185010094c71c21b060c2e31589aa428229635b0c7ee09813358508a19fde`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05253.html` (SHA-256 `dde192b133fb97ea79b7cbea04a9e7d80480209bab19ce13f6392320bc2dd78b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 168

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
