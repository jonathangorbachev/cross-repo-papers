---
type: paper
provenance: external-literature
paper_id: PPR-DOI-106B8DFF41581DA5
title: "Test-Time Learning with an Evolving Library"
authors: ["Weijia Xu", "Alessandro Sordoni", "Chandan Singh", "Zelalem Gero", "Michel Galley", "Xingdi Yuan", "Jianfeng Gao"]
year: 2026
doi: "10.48550/arxiv.2605.14477"
doi_type: arxiv-repository-doi
arxiv: "2605.14477v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.14477"
latest_url: "https://arxiv.org/abs/2605.14477"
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
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "547727e9f4868a6b0ef50761b3daa6efd7ba5157993a3ea81bfcd0b9b56d54aa"
arxiv_abs_html_sha256: "111ac25082843719ada7f38e50642978a08b49f86d40527f1a5a20e0a926d062"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Test-Time Learning with an Evolving Library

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

- `Digest: November 9`; ledger line 215; section: CELL and 9D memory architecture; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Test-Time Learning with an Evolving Library** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): EvoLib reports 77.4% HMMT accuracy against 57.0% for base sampling and 74.2% for Best-of-N, and 40.8% BigCodeBench pass rate against 29.7% for base sampling, with three runs per method at a weighted-token budget (Table 1). In the continual setting it reaches 72.8% PDDL success against 65.0% for Dynamic Cheatsheet. ([full text](https://arxiv.org/pdf/2605.14477v3))
- `Digest: November 9` relevance and boundary cell (verbatim): The library holds textual abstractions sampled into the prompt, not writes to weights or to an associative memory, and its IG and Future IG weights are estimated from K sampled solutions under a self-evaluation signal that rejects 24.0% of truly correct BigCodeBench solutions, so the weight is a sampling heuristic rather than a calibrated per-item value. The static benchmarks build the library on the same problems they score, so those gains do not show transfer to held-out tasks. ([full text](https://arxiv.org/pdf/2605.14477v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On PDDL, EvoLib beats both TTL baselines in success rate under continual learning. — +10% success over ReasoningBank and +8% over Dynamic Cheatsheet (p. 9): "with the largest gain on PDDL (+10% and +8% success rate over ReasoningBank and DC)."
- With a weaker Qwen3.5-9B judge generating synthetic tests, EvoLib still beats Best-of-N on BigCodeBench. — 35.4% vs 33.8% pass rate (p. 10): "E VO L IB still outperforms Best-of-N under the same judge (35.4% vs. 33.8%)."
- Self-evaluation is much noisier on coding than on PDDL, and the synthetic tests reject many correct solutions. — ROC-AUC 67.3 (BigCodeBench) and 79.5 (LiveCodeBench); underestimate rates 24.0% and 22.1% (p. 15): "On the coding benchmarks, the signal is considerably noisier (ROCAUC 67.3 on BigCodeBench and 79.5 on LiveCodeBench), and the synthetic tests reject many truly correct
solutions (underestimate rates of 24.0% and 22.1%)."
- Consolidation controls library growth on BigCodeBench. — under 2000 entries after 5000 iterations vs over 4000 without consolidation (p. 16): "staying under 2000 entries after 5000 iterations,
compared with over 4000 entries without consolidation."
- The advantage over Dynamic Cheatsheet is largest under random PDDL task order. — +9% under random ordering (p. 10): "with the largest gain (+9%) under random ordering."

- Boundary (search pipeline): It does not establish that abstraction-level value estimates transfer to weight-level or associative memory, that Future IG is calibrated against an independent estimate of an item's future usefulness, or that the gains survive when the library is built on problems disjoint from those scored. Compute is not matched in FLOPs, and no test of a poisoned or misleading abstraction is reported.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2605.14477v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2605.14477
- Versioned PDF: https://arxiv.org/pdf/2605.14477v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.14477 (captured bytes SHA-256 `547727e9f4868a6b0ef50761b3daa6efd7ba5157993a3ea81bfcd0b9b56d54aa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 215

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

