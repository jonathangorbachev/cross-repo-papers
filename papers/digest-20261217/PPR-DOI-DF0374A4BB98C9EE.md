---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DF0374A4BB98C9EE
title: "Values Are Not Single Labels: Distributional Value Profiling Across Groups and Contexts"
authors: ["Woojin Kim", "Jaeyoung Do"]
year: 2026
doi: "10.48550/arxiv.2612.26341"
doi_type: arxiv-repository-doi
arxiv: "2612.26341v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26341"
latest_url: "https://arxiv.org/abs/2612.26341"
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
categories: ["cs.AI", "cs.CL", "cs.CY"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "e2a7542e6ee74f33db7d1d55d323b468f2ba0b2a930c55a566ded5efe0246b18"
arxiv_abs_html_sha256: "1e8877de3ea66e1228267f1d13e641d6d2fae193a801341e9199f87df83c8d6a"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Values Are Not Single Labels: Distributional Value Profiling Across Groups and Contexts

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

- `Digest: December 17`; ledger line 140; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Values Are Not Single Labels: Distributional Value Profiling Across Groups and Contexts** · P2
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Constructing Distributional Value Profiles across 21 cultural, political, and religious groups (141K-1.25M sentences per attribute) over approximately 2K value items, the authors report that a frozen Qwen3-4B profiling model predicts held-out base expression distributions at 0.07 KL (0.09 intensity MAE) and contextual OT shifts at 0.08 discrete MAE (0.03 intensity MAE). Using profile-derived activation steering on GlobalOpinionQA and OpinionQA across Qwen3-8B, GLM-4-9B, and Gemma-4-E4B, the method reports the lowest KLD in all six evaluations (0.56, 0.25, and 0.34 on GlobalOpinionQA; 0.58, 0.35, and 0.46 on OpinionQA) and lowest or tied-lowest JSD (0.11, 0.07, and 0.08 on GlobalOpinionQA; 0.11, 0.08, and 0.10 on OpinionQA), outperforming prompting baselines, CultureLLM, CultureSPA, CultureBank, SimLLMCultureDist, and Modular Pluralism. ([full text](https://arxiv.org/pdf/2612.26341v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Relevant to pluralistic alignment and social-value evaluation because it preserves within-group variance across expression modes, intensity, and inter-value relations rather than collapsing group values to scalar averages, and demonstrates that activation steering from corpus profiles improves survey-distribution matching. Sharp boundaries: profiles capture corpus-associated discourse confounded by platform source—six-country CulturaX vs. Reddit TV distance is 0.269 for the same country across sources vs. 0.095 for different countries within a source (45.0%-58.3% cross-source country matching)—LLM annotators agree on only 40.3% of expression labels (Mistral vs. ValueLlama), human disagreement shifts 169 of 299 dominant modes from Qualified to Support, and multi-seed variance plus Appendix D steering details are unverified here. ([full text](https://arxiv.org/pdf/2612.26341v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Profile-derived activation steering achieves the lowest KLD and lowest or tied-lowest JSD across all three evaluated models on GlobalOpinionQA and OpinionQA. — KLD 0.25-0.58, JSD 0.07-0.11 across 6 model-benchmark cells (Table 5) (p. 8): "Across both benchmarks and all three models, profile-based steering yields the lowest reported KLD and the lowest or tied-lowest reported JSD."
- Human evaluation on 1.8K samples yields 0.80 overall expression accuracy (0.89 with one-level tolerance) and roughly 0.75-0.85 context and relation labeling scores. — 0.80 expression acc (0.89 PM1); ~0.75-0.85 context/relation (p. 9): "The reported overall score for expression labeling is 0.80, increasing to 0.89 under a one-level tolerance, while context and relation labeling have reported overall scores of approximately 0.75-0.85."
- Across six countries, mean total variation distance between expression profiles is higher for the same country across CulturaX and Reddit (0.269) than for different countries within the same source (0.095). — 0.269 same-country cross-source vs. 0.095 cross-country within-source TV (p. 44): "Mean TV is 0.269 for the same country across sources, 0.271 for different countries across sources, and 0.095 for different countries within a source (Table 7)."
- Direct Mistral and two-stage ValueLlama classifiers agree on only 40.3% of expression labels across 38,004 candidates from 16 groups, with widely differing invocation rates. — 40.3% agreement; 30.9% vs. 64.6% invoked (p. 45): "On 38,004 candidates from 16 groups, the classifiers agree in 40.3% of cases across the four labels Support, Qualified, Rejected, and Not Invoked. Mistral marks the value as invoked in 30.9% of cases and ValueLlama in 64.6%."

- Boundary (search pipeline): Cross-source confounding is severe in the six-country check (same-country cross-source TV 0.269 matches different-country cross-source TV 0.271 and far exceeds within-source cross-country TV 0.095; cross-source country matching is only 45.0%-58.3% across Table 19 settings); expression labeling is sensitive to the LLM annotator (40.3% agreement between Mistral and ValueLlama) and human disagreement (soft profiles flip 169 of 299 dominant modes from Qualified to Support); no variance/seeds are reported for Tables 4 or 5; and pages 10-44 (including steering hyperparameters and dataset counts in Appendices B-D) are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26341v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26341
- Versioned PDF: https://arxiv.org/pdf/2612.26341v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26341 (captured bytes SHA-256 `e2a7542e6ee74f33db7d1d55d323b468f2ba0b2a930c55a566ded5efe0246b18`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26341.html` (SHA-256 `1e8877de3ea66e1228267f1d13e641d6d2fae193a801341e9199f87df83c8d6a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 140

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
