---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E3AF2D4A9A4CBEE5
title: "TICDA: Tabular In-Context Data Attribution"
authors: ["Yacine Benihaddadene", "Milan Bhan", "Eliot Dugelay", "Mohammed Jawhar", "Benjamin Wong", "Nicolas Chesneau", "Duong Nguyen"]
year: 2026
doi: "10.48550/arxiv.2610.07996"
doi_type: arxiv-repository-doi
arxiv: "2610.07996v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07996"
latest_url: "https://arxiv.org/abs/2610.07996"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b"
datacite_json_sha256: "0fe72309878101f38900fc09a7df9ce219345b378a12aa9cdf5039bdd88b83ff"
arxiv_abs_html_sha256: "cbeaef913ebf76c229eb68a5a97481c11e4368aa56f95ae1701c24bd9fbee4df"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# TICDA: Tabular In-Context Data Attribution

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

- `Digest: October 7`; ledger line 418; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **TICDA: Tabular In-Context Data Attribution** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): TICDA reports best faithfulness (0.67) and label-error AUC (0.89) on TabICL and second-best on TabDPT (0.79/0.88, tying DemoShapley's AUC), with attribution runtimes of 1.88-2.74 s, two to three orders of magnitude faster than LOO, DemoShapley, and IG; TICDA-IT curation preserves or improves accuracy while removing up to half of the demonstrations, and scores computed on TabICLv2/TabDPT transfer to TabPFN-3/3.5 curation at approximately 64% balanced accuracy at 50% removal. ([full text](https://arxiv.org/pdf/2610.07996v1))
- `Digest: October 7` relevance and boundary cell (verbatim): For 9D this is a cheap attribution/valuation primitive for settings where no training run exists, complementary to Bergson/TrackStar-style retraining-based tools. Evidence is confined to tabular TFMs with contexts up to 4,096 demonstrations, and the active-learning gains are not label-budget-matched against the baselines. ([full text](https://arxiv.org/pdf/2610.07996v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Author-reported: TICDA is the second-best method on TabDPT for both faithfulness and label-error AUC, tying DemoShapley on the AUC. — faithfulness 0.79; AUC 0.88 (TabDPT) (p. 5): "On TabDPT, TICDA is the second-best method for both faithfulness (0.79) and AUC (0.88), trailing DemoShapley on faithfulness and tying it on labeling error detection."
- Author-reported: on TabICL, TICDA reaches the best faithfulness and the best label-error AUC, the latter significantly above LOO. — faithfulness 0.67; AUC 0.89 (TabICL) (p. 5): "On TabICL, TICDA
reaches the best faithfulness (0.67) and the best AUC (0.89), the latter significantly above LOO."
- Author-reported: TICDA and DETAIL are the only methods running in under three seconds, orders of magnitude faster than LOO, DemoShapley, and IG. — 1.88-2.74 s; two to three orders of magnitude faster than LOO, DemoShapley, and IG (p. 6): "TICDA and DETAIL
are the only methods that run in under three seconds (1.88–2.74 s), two to three orders of magnitude faster than LOO, DemoShapley, and
IG."
- Author-reported: under 40% corruption, curation improves accuracy as demonstrations are removed, peaking around 40-45% removed. — removing up to half of the demonstrations outperforms the full context (TICDA/TICDA-IT) (p. 6): "The gain is clearest under heavy corruption: at 40%, the balanced accuracy of both
TICDA and TICDA-IT increases with removal and peaks around 40–45%, so that discarding up to
half of the demonstrations outperforms the full context."
- Author-reported: attribution scores computed on one backbone transfer to curate demonstrations for unseen target models. — at 50% removal, approximately 64% balanced accuracy, exceeding full-context baselines by over four points (p. 7): "At 50% removal using transferred scores from either TabICLv2 or TabDPT, balanced accuracy reaches approximately 64%,
exceeding full-context baselines by over four points and substantially outperforming random removal."
- Author-reported: TICDA-guided acquisition has the best average AULC versus entropy and random baselines. — AULC 68.35% (full budget, 27 datasets) and 69.02% (<= 512 labels, 23 datasets) (p. 8): "TICDA achieves the best average AULC
across both the full budget (68.35%) and the data-constrained regime with ≤ 512 labels (69.02%),
outperforming entropy sampling and random baselines."

- Boundary (search pipeline): Does not establish that surrogate influence approximates the true leave-one-out effect of demonstrations: the fixed-representation error is bounded only empirically (up to ~3% of the representation norm at 512-demonstration contexts), and the exact LOO gap is derived but not measured end-to-end. Does not establish transfer or curation gains beyond tabular TFMs and two source/target pairs, nor label-budget-matched active-learning superiority.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.07996v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.07996
- Versioned PDF: https://arxiv.org/pdf/2610.07996v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-06.xml` (SHA-256 `90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07996 (captured bytes SHA-256 `0fe72309878101f38900fc09a7df9ce219345b378a12aa9cdf5039bdd88b83ff`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 418

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

