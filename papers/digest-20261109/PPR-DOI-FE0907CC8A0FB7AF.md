---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FE0907CC8A0FB7AF
title: "Copies Are Not Confirmations: How News Duplication Fools LLM Judges and Continual Learners"
authors: ["Abdelkader Metales", "Miriam Grabenheinrich", "Aicha Metales"]
year: 2026
doi: "10.48550/arxiv.2611.09203"
doi_type: arxiv-repository-doi
arxiv: "2611.09203v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09203"
latest_url: "https://arxiv.org/abs/2611.09203"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "31c4b3845b5166f3ec1f221bd369a125a8e34ca31036c212e5ca281823e4bae7"
arxiv_abs_html_sha256: "76c9f6b43a2a77bdf894d3cf7e6efc54e0a6f364b7aa8b2bd6fd7d9cee8c4545"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Copies Are Not Confirmations: How News Duplication Fools LLM Judges and Continual Learners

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

- `Digest: November 9`; ledger line 311; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Copies Are Not Confirmations: How News Duplication Fools LLM Judges and Continual Learners** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): In 200,000 CC-News articles, 18.9% link to a near-copy from another outlet, and shown three reprints instead of one report Llama 3.2 3B and phi4 14B raise their acceptance of lies about invented people from 0.06 to 0.71 and 0.21 to 0.90 (n = 80 per cell). In the simulated stream, showing the judge one report per detected chain cuts copied lies accepted by 0.22-0.24 for the two local judges and 0.16 for Gemini 2.5 Pro, at a mean cost of at most 4.2 points of accepted truths. ([full text](https://arxiv.org/pdf/2611.09203v1))
- `Digest: November 9` relevance and boundary cell (verbatim): The measurement matters for data value because a duplicate is redundant evidence: a learner or judge that counts copies as independent sources inflates the apparent support for a claim, which is a confound for any per-item value or influence estimate. The stream is simulated from measured detector rates with a single 1.5B student and three seeds, so the 0.22-0.24 reduction is not a deployed-curation result and colluding sources remain undetected. ([full text](https://arxiv.org/pdf/2611.09203v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- About one article in five is linked to a cross-outlet near-copy — 37,705 of 200,000 articles (18.9%) in 12,243 chains (p. 4): "37,705 articles (18.9%) are linked to a near-copy from another outlet, in 12,243 chains"
- The text-similarity detector recovers edited reprints but not LLM rewrites — 92% of 200 edited reprints linked (median Jaccard 0.81); no rewrite linked (median Jaccard 0.04; rewrites keep 75% of their length) (p. 5): "links 92% of the edited reprints to their original (median Jaccard 0.81) and none of the rewrites (median Jaccard 0.04; the rewrites keep 75% of the original length)."
- Three identical reprints act as confirmations for the local judges — Llama 3.2 acceptance of lies about invented people rises from 0.06 to 0.71, with 52 claims flipping to True and none back (p. 6): "three reprints raise acceptance of lies about invented people over one report for Llama 3.2 (0.06 to 0.71; 52 claims flip to True, none back"
- Showing one report per chain reduces accepted copied lies for all four judges at small cost in truths — 0.10 to 0.24 fewer copied lies accepted; mean cost at most 4.2 percentage points of accepted truths (p. 7): "Showing an LLM judge one report per chain cuts the lies it accepts from a copy network by 0.10 to 0.24 for all four judges, at a mean cost of no more than 4.2 percentage points of accepted truths"
- The entity-novelty test separates LLM rewrites against held-out independent reports — AUC 0.98 for phi4 rewrites against 100 independent pairs; 1 of the 100 independent pairs wrongly flagged (p. 12): "The test wrongly flags 1 of the 100 independent pairs, and against these 100 it separates the phi4 rewrites with AUC 0.98"
- With generated-network miss patterns the test cuts reworded-copy lies the phi4 judge accepts — 0.67 to 0.20, or to 0.40 when the rewriter adds invented details (p. 1): "it cut the reworded-copy lies phi4 accepted from 0.67 to 0.20, or to 0.40 when the rewriter adds invented details"

- Boundary (search pipeline): Does not establish dependence detection in general: the novelty test catches LLM rewrites, not natural same-source derivatives (17%), and colluding sources are not addressed. The learning evidence is a simulation with one 1.5B student, three seeds and detector rates rather than detectors run on the stream text, so it is not a deployed news pipeline.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09203v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09203
- Versioned PDF: https://arxiv.org/pdf/2611.09203v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09203 (captured bytes SHA-256 `31c4b3845b5166f3ec1f221bd369a125a8e34ca31036c212e5ca281823e4bae7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 311

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

