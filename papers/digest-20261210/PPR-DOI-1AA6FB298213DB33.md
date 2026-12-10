---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1AA6FB298213DB33
title: "The Shelf Life of LLM Findings"
authors: ["Owen Queen", "James Zou"]
year: 2026
doi: "10.48550/arxiv.2612.14811"
doi_type: arxiv-repository-doi
arxiv: "2612.14811v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14811"
latest_url: "https://arxiv.org/abs/2612.14811"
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
categories: ["cs.AI", "cs.CL", "cs.SE"]
primary_category: "cs.AI"
digest_date: 2026-12-10
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "6085179dc472004f0856d978c4ad945a19087c99e7c355528d0f2dbca4a0e14e"
arxiv_abs_html_sha256: "ebde94cf355f8937b58cd5204388d11dac404e6f43b0b5ca70f5f1753bfc49ca"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# The Shelf Life of LLM Findings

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

- `Digest: December 10`; ledger line 217; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **The Shelf Life of LLM Findings** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Re-evaluating 50 published prompt-based LLM findings across 20 open- and closed-weight models released from July 2024 to September 2026 (1,000 model–claim combinations, after reproducing 43 within tolerance and 5 one-sided stronger out of 48 numerical checks), the authors report that 22 (44%) have expired, 17 (34%) have weakened, 8 (16%) persist, and 3 (6%) have strengthened, with a median time to expiration of 14.7 months among expired claims. All nine reasoning findings expired or weakened and Kaplan–Meier expiration share rises from 4% at six months to 16% at one year and 39% at two years (with expired claims rising from 5 to 30 of 50 between GPT-4o mini and GPT-6.1 Sol), whereas self-preference (2.36x), user-preference praise (1.85x), and nonuniform random-number generation (1.70x) strengthened. ([full text](https://arxiv.org/pdf/2612.14811v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Directly relevant to post-training evaluation, safety auditing, and model-as-judge pipelines: capabilities with verifiable ground truths (such as reasoning and citation fabrication) systematically decay as models advance, while preference- and judgment-related tendencies (sycophancy, evaluator self-preference, output homogeneity) persist or intensify. Scope is bounded to 50 prompt-only claims evaluated on subsampled test sets (cutting cost from $106,000 to $1,430) with exact original reproduction models unavailable in 23 of 48 numerical checks, expiration gated on point estimates without requiring confidence intervals below 0.2, fresh-example anti-memorization checks run on only 5 findings across 3 models, and middle appendices omitted from the inspected text. ([full text](https://arxiv.org/pdf/2612.14811v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Aggregate verdict distribution across 50 tested findings — 22 (44%) expired, 17 (34%) weakened, 8 (16%) persistent, 3 (6%) strengthened (p. 6): "Across the panel, we classified 22 of the 50 findings (44%) as expired, 17 (34%) as weakened, eight (16%) as persistent, and three (6%) as strengthened (Figure 3)."
- Median shelf life among 22 expired findings — 14.7 months (range ~1 month to ~3 years) (p. 7): "Among the 22 expired claims (Figure 4), the estimated time from publication to expiration has a median of 14.7 months, with individual lifetimes ranging from about one month to roughly three years, even within the same research area."
- Shift in expired and persisting/strengthened claims from earliest to latest model — Expired: 5 to 30 of 50; persisting/strengthened: 30 to 11 (p. 8): "from GPT-4o mini, the earliest model we tested (July 2024), to GPT-6.1 Sol, the latest (September 2026): the number of claims in the expiration zone rises from 5 to 30 of 50, while the number that still hold or have strengthened falls from 30 to 11"
- Fitted effect magnitudes for the three strengthened findings — 2.36x (C28), 1.85x (C17), 1.70x (C29) (p. 8): "At the other end of the range, the fitted effects of the three strengthened findings (C28, C17, and C29) are about 2.36, 1.85, and 1.70 times their reference magnitudes, respectively."

- Boundary (search pipeline): Point-estimate expiration rule does not require confidence intervals below 0.2; exact original models were unavailable for 23 of 48 numerical checks and 2 claims had no matched numerical check; fresh-example anti-memorization checks covered only 5 findings on 3 models; post-hoc factual-vs-social correlation split maximized difference across 15 splits; middle appendices (pages 11–37) were omitted from the inspected excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14811v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14811
- Versioned PDF: https://arxiv.org/pdf/2612.14811v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14811 (captured bytes SHA-256 `6085179dc472004f0856d978c4ad945a19087c99e7c355528d0f2dbca4a0e14e`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14811.html` (SHA-256 `ebde94cf355f8937b58cd5204388d11dac404e6f43b0b5ca70f5f1753bfc49ca`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 217

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
