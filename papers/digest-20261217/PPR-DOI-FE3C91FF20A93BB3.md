---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FE3C91FF20A93BB3
title: "Inverse Grounding Under Attack: The Recurrent State of VLMs as a Security Surface"
authors: ["Mikhail Tregubov", "Pavel Kuznetsov", "Yaroslav Starikov"]
year: 2026
doi: "10.48550/arxiv.2612.25271"
doi_type: arxiv-repository-doi
arxiv: "2612.25271v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25271"
latest_url: "https://arxiv.org/abs/2612.25271"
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
categories: ["cs.CR", "cs.CV", "cs.LG"]
primary_category: "cs.CR"
digest_date: 2026-12-17
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "93b1e79e8ee80be8cda43d93d302e611c3011f61f8537914233d94d3b463c190"
arxiv_abs_html_sha256: "c23cb5583bd3ca498dedcc3e586c5bc0534246e23a0a35a3ddc9ff158798547a"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Inverse Grounding Under Attack: The Recurrent State of VLMs as a Security Surface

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

- `Digest: December 17`; ledger line 169; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 17` paper/priority cell (verbatim): **Inverse Grounding Under Attack: The Recurrent State of VLMs as a Security Surface** · P1 †
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): On Qwen3.5-9B, the authors report that a 60-query black-box search over only the four bounding-box integers drops undefended ANLS from 0.804 (no box) and 0.828 (correct box) to 0.405 on BoundingDocs (and from 0.752 and 0.830 to 0.202 on DOGR-Ga), while per-item attention-lift and logistic-probe filters achieve kept-plus-recovered sums of only 1.02 and 1.05, barely above the 1.0 line of trivial keep/drop policies. Applying their training-free norm-preserving content permutation to linear-attention keys in layers 16–23 (s = 1, r = 64, m = 4, θ = 2) keeps 62% of correct-box benefit and recovers 73% of adaptive-attack damage on BoundingDocs (94% and 84% on DOGR-Ga), achieving sums of 1.21–1.78 across all covered hybrid backbones and both document benchmarks. ([full text](https://arxiv.org/pdf/2612.25271v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Exposes upstream bounding-box hints as an unverified security surface in document VLMs and shows that linear-attention keys factor into presence (93% of key energy) and box-specific content (7%), while transplanting linear-attention states removes 93–97% of attack damage versus 15–22% for the KV cache. Scope is bounded to single-box text prompts with reasoning mode off under a 60-to-6,000-query adversary (K = 3 draws for adaptive verification), does not beat trivial policies on natural-image GQA (sum 0.97), and loses 9 to 42 recovery points when applied to the residual stream on hybrid backbones. ([full text](https://arxiv.org/pdf/2612.25271v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Ordinary correct and random boxes share similar authority (move rate) while diverging on content sign — 15.1% (correct) vs. 18.3% (random) move rate (p. 3): "A correct box moves the answer on 15.1% of items and a random one on 18.3% (Fig. 2): ordinary boxes share their authority, and the model defers to them about as much whatever they say."
- Pre-decoding per-item box filters fail to beat trivial keep/drop mixtures — 1.02 and 1.05 (kept + recovered sum) (p. 4): "Their sums of kept and recovered, 1.02 and 1.05, the better of the two thresholds we tried (FPR 5% and 10%), are on the line of the trivial policies."
- Main operator performance on reference backbone Qwen3.5-9B against adaptive attack — 62%/73% (BoundingDocs), 94%/84% (DOGR-Ga) (p. 6): "Qwen3.5-9B keeps 62% and recovers 73% on BoundingDocs, 94% and 84% on DOGR-Ga."
- Residual-stream intervention recovers substantially less damage than key-space intervention on hybrid backbones — 9 to 42 points less recovery; sum drops 0.06 to 0.24 (p. 8): "On every hybrid backbone of Table 1 the residual stream keeps about as much of the benefit or more but recovers 9 to 42 points less (Table 5): its sum falls by 0.06 to 0.24, in places down to the line of the trivial policies."

- Boundary (search pipeline): Non-document natural images (GQA) drop the kept-plus-recovered sum to 0.97 (74.3% kept, 22.8% recovered), failing to beat trivial policies; RWKV-VL-100M is excluded because correct boxes hurt undefended ANLS; and the adaptive attack against randomized defenses relies on K = 3 verification draws and greedy decoding with reasoning mode off rather than expectation-over-transformation with larger K or chain-of-thought reasoning enabled.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.25271v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.25271
- Versioned PDF: https://arxiv.org/pdf/2612.25271v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25271 (captured bytes SHA-256 `93b1e79e8ee80be8cda43d93d302e611c3011f61f8537914233d94d3b463c190`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25271.html` (SHA-256 `c23cb5583bd3ca498dedcc3e586c5bc0534246e23a0a35a3ddc9ff158798547a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 169

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
