---
type: paper
provenance: external-literature
paper_id: PPR-DOI-11AE43E1F2C3C223
title: "How Does Context Reach the Decision? A Mechanistic Analysis of LLM-based Entity Disambiguation"
authors: ["Samy Haffoudhi"]
year: 2026
doi: "10.48550/arxiv.2612.18440"
doi_type: arxiv-repository-doi
arxiv: "2612.18440v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18440"
latest_url: "https://arxiv.org/abs/2612.18440"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-14
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "9412044b15559cd1c22f27db4cea84f29f79206a3ca10d81625d5b888ff96f7e"
arxiv_abs_html_sha256: "ef5544c61f24f20229040c4f9dfd528a1ddceb0ec79a4651e06e27e8d33cfd87"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# How Does Context Reach the Decision? A Mechanistic Analysis of LLM-based Entity Disambiguation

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

- `Digest: December 14`; ledger line 136; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **How Does Context Reach the Decision? A Mechanistic Analysis of LLM-based Entity Disambiguation** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across 1,000 discovery and 1,000 test context pairs in Qwen3-Reranker-4B (and five other models), causal patching and attention knockouts show candidate titles and descriptions read context (blocking candidate-to-context removes 85% of context effect) while the candidate reads the mention whose MLPs 0–3 encode the entity prior (blocking candidate-to-mention removes 72% of prior lean, or 56% for title alone; 66–95% across six models), merging onto a DAS match direction restoring 90% of prior lean and 79% of context effect. Re-weighting the masked score, mention route (b/a = 0.25 on Qwen3-Reranker-4B), and link prior raises mean accuracy by +3.4 points across ten sets (+0.8 to +5.7 across six models) versus 0.0 for context-only prompting, while ED fine-tuning gains mainly in the mention route (+31.7 vs. +6.4 points) and a layer-24 linear readout reaches 71.6% test pair accuracy (vs. 72.1% final-layer and 62.0% native) at 1.5× throughput. ([full text](https://arxiv.org/pdf/2612.18440v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Clarifies how LLM rerankers arbitrate between parametric entity priors and in-context evidence through separate attention routes merging onto a shared match direction, enabling inference-time prior rebalancing, error detection (0.85 layer-24 AUROC on Pairs), and 1.5× early-exit scoring. Restricted to English pointwise yes/no reranking over fixed top-10 candidates (counting the 4.6% of mentions whose gold entity falls outside them as errors) without listwise or reasoning-chain comparison, and route replacement requires two passes plus Wikipedia link counts—yielding little gain or small losses on Shadow and on ED-fine-tuned CWEB (75.0→74.0%) and Reddit-P (95.2→94.2%). ([full text](https://arxiv.org/pdf/2612.18440v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Blocking candidate attention to the mention eliminates most of the model's prior lean across all six evaluated models. — 72% prior lean lost in Qwen3-Reranker-4B (66–95% across 6 models) (p. 6): "Blocking the candidate from the mention removes 72% of the prior lean (66–95% lost across all six models, Appendix C)."
- A linear readout at layer 24 achieves accuracy near the final-layer readout and substantially above the native score while skipping 12 blocks. — 71.6% test pair accuracy at layer 24 vs. 72.1% final-layer and 62.0% native (p. 7): "A linear readout (Belrose et al., 2025; Xin et al., 2020) fitted there on the development pairs reaches 71.6% accuracy on the test pairs, close to the final-layer readout (72.1%) and above the native score (62.0%)."
- Separately re-weighting the mention route and adding the Wikipedia link prior improves accuracy across the ten evaluation sets. — +3.4 mean accuracy points across 10 evaluation sets (p. 8): "Giving the mention route its own weight gains 3.4 points, with significant improvements on eight sets and no loss on the other two (Table 4)."
- ED fine-tuning improves candidate selection primarily through the mention route rather than the masked context score. — +31.7 points in mention route vs. +6.4 points in masked score (p. 8): "Across all ten sets, the mention route alone gains 31.7 accuracy points on average after fine-tuning, compared with 6.4 for the masked score."

- Boundary (search pipeline): Re-weighting requires a second (mention-masked) forward pass and external Wikipedia link counts, and yields small gains or significant losses when link counts are adversarial (Shadow) or when the model's own route already outperforms link counts (Qwen3-Reranker-4B-ED on CWEB 75.0→74.0% and Reddit-P 95.2→94.2%, and Qwen3-14B on AIDA 83.8→81.0%).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18440v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18440
- Versioned PDF: https://arxiv.org/pdf/2612.18440v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18440 (captured bytes SHA-256 `9412044b15559cd1c22f27db4cea84f29f79206a3ca10d81625d5b888ff96f7e`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18440.html` (SHA-256 `ef5544c61f24f20229040c4f9dfd528a1ddceb0ec79a4651e06e27e8d33cfd87`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 136

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
