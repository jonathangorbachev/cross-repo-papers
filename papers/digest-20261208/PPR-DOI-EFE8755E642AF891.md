---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EFE8755E642AF891
title: "Is AI Interpretability Out of Control? Mapping and Auditing Methodological Risks"
authors: ["Darpan Aswal", "Maxime Méloux", "Flora Helmers", "Yongxin Zhou", "Xinhao Zhang", "Giada Dirupo", "François Portet", "Chuyuan Li", "Maxime Peyrard"]
year: 2026
doi: "10.48550/arxiv.2612.10031"
doi_type: arxiv-repository-doi
arxiv: "2612.10031v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10031"
latest_url: "https://arxiv.org/abs/2612.10031"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "b8641f0c0b696c4e7bc44d28b81351a73c26c59bafbe8505d0221bd69480cfa2"
arxiv_abs_html_sha256: "afb01ce910be0f3d88fb300863dd478fda990a2d7546969c5f112bf6ff9d05fd"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Is AI Interpretability Out of Control? Mapping and Auditing Methodological Risks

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

- `Digest: December 8`; ledger line 260; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Is AI Interpretability Out of Control? Mapping and Auditing Methodological Risks** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Auditing 1,993 language-focused interpretability papers across eight ML and NLP venues (2024–2026) with ControlFreak (Claude Haiku-5.5), the authors report that 59% of papers potentially lack at least one high-priority control (2,750 total missing high-priority controls; 26% miss 1, 14% miss 2, 8% miss 3, 6% miss 4), most concentrated in explanation fits and stronger explanation claims. In a 100-paper cross-model evaluation of claim extraction, Opus-5.5 achieves roughly 93% precision and 89% coverage across LLM judges versus roughly 88% precision and 75% coverage for Haiku-5.5 (89.5% precision under Opus-5.5 on high-priority empirical claims). ([full text](https://arxiv.org/pdf/2612.10031v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly actionable for mechanistic interpretability, probing, and safety evaluations: maps 7 claim types and method families to 10 statistical-causal failure modes (such as untrained-network baselines and encoding-versus-use conflation) and quantifies field-wide methodological gaps across major venues. Sharp boundary: extraction validation relies on LLM-as-judge comparisons on 100 papers without human-annotated ground truth, the corpus run uses the lower-coverage Haiku-5.5 on language-only papers, flags reflect text-level potential omissions rather than verified falsifications, and pages 9–22 are omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.10031v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Share of audited interpretability papers potentially missing at least one high-priority control — 59% of 1,993 papers (2,750 total missing high-priority controls) (p. 2): "We find that 59% of papers potentially lack at least one high-priority control, i.e., a control whose outcome could falsify a central claim (see Figure 1)."
- Cross-model claim extraction precision and coverage on 100 sampled papers — Opus-5.5 ~93% precision / 89% coverage; Haiku-5.5 ~88% precision / 75% coverage (p. 6): "Its estimated precision and coverage are roughly 93% and 89%. Haiku-5.5, despite its substantially lower cost (§C.3), achieves roughly 88% precision and 75% coverage."
- Taxonomy coverage across empirical claims and method families in the corpus — 0.1% of empirical claims lack a valid claim type; <0.1% lack a valid method family (p. 5): "Across our corpus (§5), the extractor fails to assign a valid claim type to only 0.1% of empirical claims, while fewer than 0.1% involve methods that the extractor cannot assign to an existing method family (Figure 4)."
- Prevalence of causal methods such as component attribution across judged empirical claims — 17% (p. 7): "Causal methods, such as component attribution, also constitute a substantial fraction (17%)."

- Boundary (search pipeline): The corpus audit uses the cheaper Claude Haiku-5.5 (75% coverage, 88% precision) rather than top-ranked Opus-5.5 (89% coverage, 93% precision), relies on Qwen3-14B filtering of language-only interpretability papers, flags text-level potential omissions rather than verified empirical failures, and pages 9–22 (including §7 Limitations and Appendix A–C) are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.10031v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.10031
- Versioned PDF: https://arxiv.org/pdf/2612.10031v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10031 (captured bytes SHA-256 `b8641f0c0b696c4e7bc44d28b81351a73c26c59bafbe8505d0221bd69480cfa2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10031.html` (SHA-256 `afb01ce910be0f3d88fb300863dd478fda990a2d7546969c5f112bf6ff9d05fd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 260

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
