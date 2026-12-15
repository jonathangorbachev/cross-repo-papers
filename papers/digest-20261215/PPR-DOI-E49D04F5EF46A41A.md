---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E49D04F5EF46A41A
title: "No Forgetting to Recover: A Calibration Battery Dissolves the Apparent Training Dynamics of Iterating Judge-Label DPO"
authors: ["Dongwu Qian"]
year: 2026
doi: "10.48550/arxiv.2612.22409"
doi_type: arxiv-repository-doi
arxiv: "2612.22409v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22409"
latest_url: "https://arxiv.org/abs/2612.22409"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "02d6e9254fbda2d3874a11cbce9156c51eb5a177c819035e61b88417961da2cc"
arxiv_abs_html_sha256: "cdab8833830bfc9d5ffc0f3669af74d8c07922499f2880fa6095e2553aa9c029"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# No Forgetting to Recover: A Calibration Battery Dissolves the Apparent Training Dynamics of Iterating Judge-Label DPO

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

- `Digest: December 15`; ledger line 175; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **No Forgetting to Recover: A Calibration Battery Dissolves the Apparent Training Dynamics of Iterating Judge-Label DPO** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across three judge-labeled DPO rounds on a 0.6B Chinese writing model using GLM-5.3-Flash, switching from an uncalibrated ≤100-char single-session protocol (v1) to a ≤60-char direction-balanced matched protocol (v2) erases apparent old-domain forgetting (e7base: 0.526 [0.317, 0.727] v1 to 0.865 [0.719, 0.979] v2; 0.521 to 0.865 on the common soft estimator) and leaves the round-one increment undetermined (e6v5: 0.800 v1 to 0.646 [0.427, 0.865] v2). Fresh-session re-judging of 93 original pairs yields zero win-to-loss flips with 6/9 v1 e7base losses concentrated where the trained model ran 61–200 characters longer (the judge's 0.67–0.83 shorter-preference band), an equal-budget 99-pair/300-step factorial gains in all six cells (new-domain arm 0.948 [0.844, 1.000] on the old domain), and a 4B model succeeds with same-policy labels on the old domain (0.766 [0.677, 0.865]; held-out 0.594 [0.406, 0.781], undetermined) but stays undetermined on 0.6B labels (0.375 [0.188, 0.604]), even as objective spokenness moves 6.00 -> 5.11 -> 3.27 -> 3.71. ([full text](https://arxiv.org/pdf/2612.22409v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Essential warning for iterative RLAIF, self-play DPO, and continual-learning evaluations: uncalibrated LLM-judge length thresholds and session drift (retention 0.721, true flips 9.7% over 319 agree pairs) can manufacture an entire, statistically significant forgetting-and-replay story, and objective human-style metrics can still regress while calibrated judge gates pass. Bounded to one judge family (GLM-5.3-Flash), Chinese writing mainly at 0.6B with base-reset retraining (not sequential weight continuation), and judge-visible outcomes pending human validation, with 4B held-out and cross-scale gates underpowered at 48 and 30 pairs. ([full text](https://arxiv.org/pdf/2612.22409v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Calibrating pair length (<=60 chars) and direction balancing dissolves R2 old-domain forgetting while confirming single-round and mixed-volume gains. — e7base: 0.526 [0.317, 0.727] (v1) -> 0.865 [0.719, 0.979] (v2); e6v5: 0.800 -> 0.646 [0.427, 0.865] (undet.); e8v5: 0.646 [0.510, 0.781]; v5vsbase: 0.771 [0.677, 0.865] (p. 6): "“Forgetting” disappears (0.521 → 0.865 on the common soft estimator; 0.526 → 0.865 as
reported), the iteration increment fails to confirm, and the mixed-volume increment survives."
- Re-judging 93 original v1 pairs in fresh sessions yields zero win-to-loss flips, and six of nine e7base losses occurred where v7 ran 61-200 characters longer. — 0 W->L flips in 93 pairs (position consistency 0.583-0.875); 6/9 e7base losses in 61-200-char band (2 wins, 4 losses on re-judge) (p. 7): "The decisive decomposition: e7base’s nine v1 losses
include six pairs where v7 ran 61–200 characters longer than base — the 0.67–0.83 band of the
shorter-preference curve — and on exactly that segment the re-judge returns two wins against four
losses (no ties)."
- An equal-budget 300-step/99-pair factorial shows gains in all six cells and free cross-domain transfer at 0.6B. — B_new on old domain: 0.948 [0.844, 1.000] (43 wins, 1 loss); A_old on new: 0.760; 319-agree retention: 0.721 [0.662, 0.776], flips 9.7%, kappa=0.494 (p. 7): "All six cells are gains; there is no “forgetting cell.” The new-domain arm is the
strongest on the never-trained old domain (0.948; 43 wins, 1 loss)"
- Transfer is bounded by model scale rather than domain, while objective spokenness drifts downward even as judge gates pass. — Same-policy 4B old: 0.766 [0.677, 0.865] vs 0.6B-labeled 4B: 0.375 [0.188, 0.604]; objective spokenness: 6.00 -> 5.11 -> 3.27 -> 3.71 (p. 9): "Same recipe, same judge, 4B model trained on labels from its own candidates: old domain 0.766
[0.677, 0.865] — a gain; held-out domain 0.594 [0.406, 0.781] — undetermined (positive direction,
under-powered)."

- Boundary (search pipeline): Because every DPO generation retrains from the CPT base rather than continuing sequentially from the previous LoRA weights, the absence of cross-domain forgetting applies to data-coverage shifts under base-reset retraining rather than sequential continual-weight updates, and the 4B cross-scale result (0.375) is undetermined rather than a confirmed loss because its CI [0.188, 0.604] spans 0.5.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.22409v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.22409
- Versioned PDF: https://arxiv.org/pdf/2612.22409v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22409 (captured bytes SHA-256 `02d6e9254fbda2d3874a11cbce9156c51eb5a177c819035e61b88417961da2cc`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22409.html` (SHA-256 `cdab8833830bfc9d5ffc0f3669af74d8c07922499f2880fa6095e2553aa9c029`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 175

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
