---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CFDCB108959E16AF
title: "Behavioral Cloning Mystery"
authors: ["Seohong Park", "Sergey Levine"]
year: 2026
doi: "10.48550/arxiv.2610.07056"
doi_type: arxiv-repository-doi
arxiv: "2610.07056v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07056"
latest_url: "https://arxiv.org/abs/2610.07056"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f"
datacite_json_sha256: "74c63e975995b1d3f62a5efd6adbd3ba3ea6619dcb014f890a682f6a24b07165"
arxiv_abs_html_sha256: "bb767b9a1925dbb032a21c729b6ea4c105e2ca2f1d76110d6892395fb08685da"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Behavioral Cloning Mystery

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

- `Digest: October 7`; ledger line 404; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Behavioral Cloning Mystery** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): The paper reports that OCBench reproduces four real-world BC phenomena in controlled simulation: a larger dataset (50K vs 10K episodes) can hurt performance by a small yet statistically significant margin, closed-loop policies almost completely fail where action chunking works, and performance keeps improving up to [8192] x 8 (about 541M-parameter) residual MLPs. Feature rescalings with identical information show almost indistinguishable losses yet substantially different success, and test-time MSE tracks performance better than validation MSE. ([full text](https://arxiv.org/pdf/2610.07056v1))
- `Digest: October 7` relevance and boundary cell (verbatim): Directly serves the Data learnability program's objective-mismatch and confound audits and offers a reusable streaming testbed for robot behavioral cloning. Simulation-only, scripted-data, two-seed evidence bounds what it establishes about real-world BC. ([full text](https://arxiv.org/pdf/2610.07056v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A larger dataset sampled from the same distribution can hurt performance (size reversal), reproduced in a fully controlled setting and persisting with half-billion-parameter models. — 10K and 50K / 10K and 30K episodes; 4 independently sampled datasets (p. 6): "The results show that using a larger dataset can
hurt performance by a small yet statistically significant margin, even when the datasets are sampled
from the same distribution."
- Performance does not drop while validation loss keeps growing: the minimum-validation-loss step performs worse than the final agent on both tasks. — substantially lower than the final performance (p. 6): "the performance when the agent starts to overfit (i.e., the step with
the minimum validation loss) is substantially lower than the final performance, on both tasks."
- With streaming (effectively unlimited) data, closed-loop policies almost completely fail while open-loop action chunking is essential, so the failure is not data scarcity or overfitting. — closed-loop policies 'almost completely fail' (p. 7): "The results suggest that open-loop control is indeed essential on these tasks, whereas closed-loop policies almost completely fail."
- Performance keeps improving up to [8192]x8 residual MLPs (about 0.5 billion parameters) on basic state-based tasks, unlike prior synthetic benchmarks where small networks saturate. — [8192] x 8; about 0.5 billion parameters (p. 8): "Figure 10 shows performance
keeps improving up to [8192] × 8-sized residual MLPs, which have about 0.5 billion parameters,
even on these basic state-based manipulation tasks."
- Four input-feature configurations carrying identical information (only scaling differs) show almost indistinguishable losses but substantially different success. — 4 configurations; 'differ only by scaling' (p. 10): "Note that all four input feature configurations contain the same information, as
they only differ by scaling. Indeed, their training and validation metrics (e.g., flow losses and MSEs)
are almost indistinguishable. However, their task performance differs substantially."
- History conditioning lowers flow loss and action MSE yet does not lead to better test-time performance. — lower flow loss and action MSE; no better performance (p. 8): "history-conditioned policies achieve lower flow loss and action
MSE, meaning that they do fit the dataset better. However, this does not lead to better performance
at test time."

- Boundary (search pipeline): Does not establish any phenomenon on real robots or human demonstration data; does not show overfitting is generally beneficial; does not explain the size reversal; and does not claim its scripted policies are equivalent to human demonstrations.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.07056v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.07056
- Versioned PDF: https://arxiv.org/pdf/2610.07056v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-03.xml` (SHA-256 `cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07056 (captured bytes SHA-256 `74c63e975995b1d3f62a5efd6adbd3ba3ea6619dcb014f890a682f6a24b07165`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 404

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

