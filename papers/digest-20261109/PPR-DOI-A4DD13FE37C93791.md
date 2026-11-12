---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A4DD13FE37C93791
title: "What Does a Sparse Autoencoder Feature Do? A Weight-Based Account"
authors: ["Yiting Liu", "Zhi-Hong Deng"]
year: 2026
doi: "10.48550/arxiv.2601.22447"
doi_type: arxiv-repository-doi
arxiv: "2601.22447v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2601.22447"
latest_url: "https://arxiv.org/abs/2601.22447"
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
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe"
datacite_json_sha256: "a95615aa2dd250bb75231e5e66fc6982250296622485af87aeffb4121d87640e"
arxiv_abs_html_sha256: "e41668de0dc1e46004befdb56a7661ddc3b4fa59c971508720a20e154950c2ae"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# What Does a Sparse Autoencoder Feature Do? A Weight-Based Account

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

- `Digest: November 9`; ledger line 329; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **What Does a Sparse Autoencoder Feature Do? A Weight-Based Account** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Semantic-feature pass rates under the decoder-unembedding projection average 24.01% on Gemma-2-2B and 25.62% on Gemma-2-9B, and ablating one flagged feature moves its top-1 token logit by a median 0.8-7.1 against 0.02-0.13 for a matched-norm non-semantic feature in 88-100% of pairs across 16 sweeps. Attention specialists exceed matched non-specialists by median per-pair ratios of 43x-2161x for queries and 9x-37x for keys across 35 sweeps. ([full text](https://arxiv.org/pdf/2601.22447v2))
- `Digest: November 9` relevance and boundary cell (verbatim): The measured quantities are token-logit and next-layer attention effects of zeroing one feature at its max-activating prompt, not the feature's contribution to a downstream task or to learning, and the encoder-embedding projection is explicitly not validated by the do-intervention. Coverage is three model-SAE pairs (Gemma-2-2B, Gemma-2-9B, Llama-3.1-8B) at one checkpoint each, with no second training run or checkpoint comparison. ([full text](https://arxiv.org/pdf/2601.22447v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Agreement between the inference-free semantic classifier and a blinded LLM judge. — mean Cohen's kappa 0.83 across six cells (range 0.80-0.87) (p. 6): "The
judge’s per-feature decisions agree with the classifier at mean Cohen’s κ = 0.83 across all six cells
(range 0.80–0.87; Table 3)"
- Decoder-write ablation on 100 semantic features per layer versus matched-norm non-semantic features. — 88-100% of pairs; median |dlogit| 0.8-7.1 vs 0.02-0.13 (p. 6): "Across 16 sweeps, removing the flagged feature produces a strictly larger |∆logit| than
its matched-norm baseline in 88–100% of pairs, with median |∆logit| of 0.8–7.1 versus 0.02–0.13
for the baseline."
- Attention-specialist ablation across 35 sweeps. — median per-pair ratio 43x-2161x (queries), 9x-37x (keys); win-rates 0.93-1.00 and 0.88-0.98 (p. 8): "Across a total of 35 sweeps, each comprising up
to 100 feature pairs, the flagged feature’s effect on its target attention quantity exceeds its matched
baseline by a median per-pair ratio of 43×–2161× (queries) and 9×–37× (keys), with win-rates of
0.93–1.00 and 0.88–0.98."
- Untied Llama-3.1-8B: decoder-unembedding pass rate rises with depth. — starts near zero and climbs to over 50% at the final layer (p. 6): "Under decoder–unembedding, the pass rate
starts near zero in the initial layers and climbs steadily to over 50% at the final layer."
- Threshold sensitivity of the depth profiles. — minimum Spearman 0.878 over p in [40, 60] (p. 6): "the minimum Spearman correlation with the p = 50 baseline is approximately 0.878 over p ∈ [40, 60]"

- Boundary (search pipeline): It does not establish that these features matter for task behaviour, only for the next-token logit and the next layer's attention on a max-activating prompt; it does not establish the semantics of any individual feature beyond token-cluster coherence; and it says nothing about training dynamics, since each model is analysed at one checkpoint.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2601.22447v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2601.22447
- Versioned PDF: https://arxiv.org/pdf/2601.22447v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-01.xml` (SHA-256 `16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.22447 (captured bytes SHA-256 `a95615aa2dd250bb75231e5e66fc6982250296622485af87aeffb4121d87640e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 329

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

