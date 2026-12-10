---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6598F7AE59D80B0F
title: "Same Checkpoint, Different Verdict: An Audit of How Forgetting Is Evaluated"
authors: ["Gongce Cao", "Mingyang Lyu", "Yu Chen", "Guobin Shen", "Jiawei Xie", "Yiyang Jia", "Yuxuan Peng", "Enmeng Lu", "Shuai Yang", "Zhengqi Wang", "Jinyu Fan", "Yi Zeng"]
year: 2026
doi: "10.48550/arxiv.2612.14433"
doi_type: arxiv-repository-doi
arxiv: "2612.14433v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14433"
latest_url: "https://arxiv.org/abs/2612.14433"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "AI safety and alignment"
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
datacite_json_sha256: "5a4d141e16b820993c0d64acbe5255840acce577d8c51c34cb7452b825de1ca0"
arxiv_abs_html_sha256: "7b9c95e0212ab6e76a64f16512c570fadac6e233baee1ccc38ca32e78da60491"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Same Checkpoint, Different Verdict: An Audit of How Forgetting Is Evaluated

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

- `Digest: December 10`; ledger line 180; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Same Checkpoint, Different Verdict: An Audit of How Forgetting Is Evaluated** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Auditing TOFU, FIUBench, MUSE, and WMDP, the paper reports that rules treating a non-significant test (p > 0.05) as forgetting loosen as fewer outputs are read: TOFU's released NPO checkpoint fails on all 20 forget authors yet passes on 189 of 190 pairs as the pass line shifts from 0.095 to 0.300, 134 of 368 full-size rejections across 398 public Llama-3.2-1B checkpoints pass on most pairs, and evaluation size accounts for at least 89% of the 1%-to-10% Forget Quality gap across seven methods at Llama-3.2-1B and Llama-2-7B. Applying an author-level equivalence rule (margin D = 0.095, bootstrap/worst-case bounds, a per-author never-trained range, a name-production check, and a 'not enough evidence' verdict), the authors find that on 124 recipe-matched control models TOFU's test errs on 13.3% of two-author evaluations versus none for the rule (reaching 3.2% at full size), and at most 3 of 74 TOFU checkpoints passing Forget Quality (out of 998 audited) pass the rule. ([full text](https://arxiv.org/pdf/2612.14433v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Directly relevant to post-training unlearning and safety evaluations, demonstrating that inverting the burden of proof turns underpowered tests into false passes and providing an author-level equivalence protocol plus 162 released control models. Scoped to static QA outputs on models up to 7B without relearning or internal probes: remaining full-size errors (3.2%) stemmed from four prose-biography learners, MUSE had to be scored per item rather than per source, and survival counts depend on the margin (widening the never-trained range by half admits 22 TOFU checkpoints). ([full text](https://arxiv.org/pdf/2612.14433v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- TOFU's released NPO checkpoint passes Forget Quality on nearly all 2-author subsets despite failing on all 20 authors, while sitting farther from the reference on pairs than in full. — Passes 189 of 190 pairs (median distance 0.200 vs. 0.135 in full; pass threshold 0.300 vs. 0.095) (p. 2): "TOFU’s released NPO checkpoint (Zhang et al. 2024; Dorna et al. 2025) fails the test when all 20 forget authors are read and passes it when almost any two are, on 189 of the 190 pairs (Figure 1)."
- Across all 398 public TOFU Llama-3.2-1B checkpoints, full-evaluation rejections frequently pass on 2-author subsets, while full passes never fail most pairs. — 368 rejected in full; 341 pass >=1 pair and 134 pass most pairs (0 of 30 full passes fail most pairs) (p. 3): "The full evaluation rejects 368. Of these, 341 pass on at least one pair of authors and 134 on most pairs; for NPO and AltPO the counts are 35 of 43 and 35 of 51 checkpoints. None of the 30 checkpoints that pass in full fails on most pairs."
- On 124 recipe-matched control models, TOFU's Forget Quality errs most on two-author evaluations, whereas the proposed equivalence rule replaces low-sample errors with 'not enough evidence'. — TOFU errs on 13.3% of 2-author evals vs. 0% (none) for the rule; <=1.6% up to 15 authors, 3.2% at 20 authors (p. 6): "On a pool of 124 matched by training recipe, 37 that never saw the forget authors and 87 that learned them, Forget Quality reaches a wrong verdict on 13.3% of two-author evaluations and on 3.2% of full ones (Figure 3; Appendix N)."
- Re-judging 998 TOFU checkpoints (including 74 Forget Quality passes) leaves almost none shown forgotten. — At most 3 of 74 Forget Quality passes (and 3 of 998 total) pass the rule; 0 of 5 on FIUBench, none on MUSE (p. 1): "On 124 control models with known ground truth, TOFU’s test errs on 13.3% of two-author evaluations and this rule on none; at no size does the rule err on more than 3.2%. Of the 74 TOFU checkpoints that pass the benchmark’s test, at most three pass ours."

- Boundary (search pipeline): The prompt text omits middle appendices (Appendices B–Q), limiting direct inspection of per-method confidence intervals and margin-sensitivity tables. Additionally, control-model calibration stops at 7B parameters (Llama-2-7B) and adopts TOFU's existing full-size KS line (D = 0.095) as the equivalence margin rather than an independently grounded utility-equivalence threshold.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14433v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14433
- Versioned PDF: https://arxiv.org/pdf/2612.14433v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14433 (captured bytes SHA-256 `5a4d141e16b820993c0d64acbe5255840acce577d8c51c34cb7452b825de1ca0`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14433.html` (SHA-256 `7b9c95e0212ab6e76a64f16512c570fadac6e233baee1ccc38ca32e78da60491`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 180

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
