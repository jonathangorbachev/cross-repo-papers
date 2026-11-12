---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8A6953D5D1C234BE
title: "Megrez: A Knowledge-Guided Agent for Formal Mathematics over MK Set Theory"
authors: ["Tiancheng Xu", "Wensheng Yu"]
year: 2026
doi: "10.48550/arxiv.2611.13613"
doi_type: arxiv-repository-doi
arxiv: "2611.13613v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13613"
latest_url: "https://arxiv.org/abs/2611.13613"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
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
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "dd395f77522adf8fd112056ef854696364e9aa8f344fdc30deeec9db9e846284"
arxiv_abs_html_sha256: "ac1b1aaa8f6db30fb45433591e16e9e49e6fc55550af7e8110bbf0dc2ed1a922"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Megrez: A Knowledge-Guided Agent for Formal Mathematics over MK Set Theory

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

- `Digest: November 11`; ledger line 374; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Megrez: A Knowledge-Guided Agent for Formal Mathematics over MK Set Theory** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): On the MKTopos corpus of 262 files, 3,894 declarations and 102,122 proof lines, the knowledge graph resolves 60,982 reference edges, 96.8% of them from compiler .glob files, and the seven-column FTS profile cuts p95 exact-lookup latency at 100,000 nodes from 72.29 ms to 1.23 ms (58.8x) while bounding each call to 3-7 SQL statements. 319 contract and fault-injection tests pass in continuous integration. ([full text](https://arxiv.org/pdf/2611.13613v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The dependency graph and budgeted premise packets are reusable infrastructure for a formal-reasoning program, and the retrieval speedups are measured rather than asserted. The paper does not show that any of it improves proof success against a matched baseline, so its value to a learner's decisions is unestablished. ([full text](https://arxiv.org/pdf/2611.13613v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The deployed knowledge graph indexes the MKTopos corpus with almost all reference edges resolved from compiler output. — 262 .v files, 3,894 declarations, 2,529 Qed proofs, 102,122 proof lines and 60,982 edges, 96.8% (60,795) resolved from .glob files. (p. 5): "Across
12 modules/chapters and 262 .v files totaling 102,122 lines of proof script, the graph indexes 3,894 formal
declarations (including 2,529 completed Qed proofs) and 60,982 reference edges, of which 96.8% (60,795) are
resolved precisely from compiler .glob files."
- The full-text retrieval profile cuts interactive exact-lookup latency at 100,000 nodes while bounding SQL statements per call. — 72.29 ms to 1.23 ms (58.8x); 3.9x on Chinese concept search and 2.1x on common-token search; 3-7 SQL statements per call instead of up to 36. (p. 7): "at 100k nodes, exact lookup accelerates by 58.8× (72.29 ms → 1.23 ms),
Chinese concept search by 3.9×, and common-token search by 2.1×, while reducing SQL statements from up
to 36 to a bounded 3–7 per call"
- The engineering contract and fault-injection suite passes in continuous integration. — 39 test modules, 319 automated tests. (p. 7): "Megrez includes 39 test modules with 319 automated contract and fault-injection tests (Table 4), all passing in
continuous integration."
- In the Tukey's lemma case study the graph retrieved a stronger structural template and shortened the proof. — A 32-line proof via Hausdorff's maximal principle MKT143 instead of the textbook five-step construction. (p. 8): "For Tukey’s Lemma (Xiong_1_8_4), KG search on “maximal” surfaced
Hausdorff’s maximal principle MKT143, yielding a 32-line proof via a maximal nest N ⊂ F instead of the
textbook’s five-step “t-subfamily” construction."
- Curated metadata covers the corpus's concepts, aliases and textbook items. — 56 concept clusters with 1,678 memberships, 982 aliases, and 415 textbook items across 54 sections, 331 formalized. (p. 5): "Curated metadata covers 56 concept clusters (1,678 memberships),
982 aliases, and 415 textbook items across 54 sections (331 formalized)."

- Boundary (search pipeline): Does not establish that the agent formalizes textbook material at a measured rate: there is no controlled comparison against a baseline prover or a held-out set of textbook items, and the three case studies are author-selected successes. The retrieval gains are measured on latency and synthetic graphs, not on proof success.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13613v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13613
- Versioned PDF: https://arxiv.org/pdf/2611.13613v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13613 (captured bytes SHA-256 `dd395f77522adf8fd112056ef854696364e9aa8f344fdc30deeec9db9e846284`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 374

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

