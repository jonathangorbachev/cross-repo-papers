---
type: paper
provenance: external-literature
paper_id: PPR-DOI-70D00221BBB7F10B
title: "How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B"
authors: ["Theodore O. Cochran"]
year: 2026
doi: "10.48550/arxiv.2612.05890"
doi_type: arxiv-repository-doi
arxiv: "2612.05890v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05890"
latest_url: "https://arxiv.org/abs/2612.05890"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "Mechanistic interpretability"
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
datacite_json_sha256: "14d208d682377761532934fab20d3e5d5e0af6d8f15c0738020c67b147f665ad"
arxiv_abs_html_sha256: "5a41b3aab7aa248fb4b9138cff3cc84d816a2dd00c24a2d0cc57ae7d6f0999b2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B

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

- `Digest: December 4`; ledger line 215; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): On MATH-500 (500 problems, 4 samples per problem) with Qwen3.5-0.8B, Cochran reproduces the original thinking-on scores (7.8% unedited vs 51.2% edited, with 92.9% vs 30.6% cut at 32,768 tokens, compared with the authors' 7.9% and 48.1%) and reports that the unedited model in the model card's non-thinking benchmark configuration reaches 43.4% (31.4% cut at 8,192 tokens), recovering 82 percent (bootstrap 77 to 87 percent) of the thinking-on edit gap without modifying weights. Edited thinking-on retains a 7.85-point advantage (90 percent interval 5.79 to 9.91) over unedited thinking-off while generating 5.9 times as many mean tokens per answer (21,671 vs 3,702), whereas with thinking off the edit yields a 1.60-point difference (45.0% vs 43.4%, 90 percent interval minus 0.27 to 3.47, statistically equivalent within the 5-point margin) and exploratory unedited thinking-on at temperature 1.0 reaches 18.9% (80.8% cut at limit). ([full text](https://arxiv.org/pdf/2612.05890v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Essential baseline-completeness lesson for interpretability and weight-editing claims: evaluating a weight edit solely in a mode where the model card warns of reasoning loops (92.9% truncated at 32,768 tokens) makes the gain appear far larger than what is unavailable without editing, since the default non-thinking benchmark configuration recovers 82 percent of the gap. Scoped to one released checkpoint on one model (Qwen3.5-0.8B) and one benchmark (MATH-500, 1 sampling seed): it does not test the model card's higher-limit non-thinking text settings (where 31.4% of unedited non-thinking answers still hit 8,192 tokens), GSM8K or instruction-following tasks, or Astra's edit-finding reliability, and its primary comparison varies weights, mode, temperature, top-p, and token limit together. ([full text](https://arxiv.org/pdf/2612.05890v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Reproduction of original thinking-on accuracies and token-limit cutoffs — 7.8% vs 51.2% accuracy (92.9% vs 30.6% cut at limit) (p. 3): "Both thinking-on conditions reproduced the authors’ results: 7.8 percent against their 7.9, and 51.2 against their 48.1. The share of answers cut at the limit also matched, 92.9 and 30.6 percent against their 93 and 33."
- Gap recovery by unedited non-thinking benchmark configuration — 82% gap recovery (95% bootstrap 77% to 87%) (p. 4): "The unedited thinking-off configuration recovered 82 percent of the accuracy gap between the unedited and edited thinking-on configurations, (43.4 minus 7.8) divided by (51.2 minus 7.8), with a bootstrap interval of 77 to 87 percent."
- Statistical equivalence of edited and unedited models with thinking off — 1.60 points (90% CI -0.27 to 3.47) (p. 4): "With thinking off, the edited and unedited models were statistically equivalent within the 5-point margin: a difference of 1.60 points, with a 90 percent interval of minus 0.27 to 3.47."
- Accuracy advantage vs token-generation overhead for edited thinking-on over unedited thinking-off — +7.85 points at 5.9x tokens (21,671 vs 3,702) (p. 5): "The edited thinking-on configuration generated 5.9 times as many tokens per answer as the unedited thinking-off configuration, 21,671 against 3,702, for its 7.85-point advantage."

- Boundary (search pipeline): Only a single sampling seed (seed 0) was run under vLLM 0.33.0 using vLLM's own top-k/top-p sampler rather than FlashInfer, and the 3.1-point higher accuracy of the edited thinking-on run over the original report (51.2% vs 48.1%) reflects non-bitwise sampling and software version variance absorbed by the 5-point margin.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05890v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05890
- Versioned PDF: https://arxiv.org/pdf/2612.05890v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05890 (captured bytes SHA-256 `14d208d682377761532934fab20d3e5d5e0af6d8f15c0738020c67b147f665ad`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05890.html` (SHA-256 `5a41b3aab7aa248fb4b9138cff3cc84d816a2dd00c24a2d0cc57ae7d6f0999b2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 215

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
