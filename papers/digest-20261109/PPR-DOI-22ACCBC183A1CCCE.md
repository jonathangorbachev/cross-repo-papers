---
type: paper
provenance: external-literature
paper_id: PPR-DOI-22ACCBC183A1CCCE
title: "Localizing and Editing the Goal Representation of a Vision-Language-Action Model"
authors: ["Sudhanshu Srivastava", "Faisal Aqlan"]
year: 2026
doi: "10.48550/arxiv.2611.08895"
doi_type: arxiv-repository-doi
arxiv: "2611.08895v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08895"
latest_url: "https://arxiv.org/abs/2611.08895"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "025ee04c585eae5c79a3d66df72d5401aa8822726f2f3fcab9d023d7f3c4ce26"
arxiv_abs_html_sha256: "2805bf813b9a4d788c53974064e1f2a9339b4fc1fb5999042c4dd620c5498d4c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Localizing and Editing the Goal Representation of a Vision-Language-Action Model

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

- `Digest: November 9`; ledger line 341; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Localizing and Editing the Goal Representation of a Vision-Language-Action Model** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): On LIBERO-Goal with OpenVLA-7B, negation had no detectable effect: the model executed the forbidden task in 95/120 rollouts (79%) and the matched plain instruction succeeded in 81/92 cases, a 5-point lower execution rate (McNemar p=0.30). A layer-32 goal read-out reaches within-pair AUROC 0.88 on redirect non-compliance versus 0.74 for the success probe, but an external DINOv2 vision+text probe reaches 0.87, a +0.02 difference with 95% CI [-0.02, +0.06]. ([full text](https://arxiv.org/pdf/2611.08895v1))
- `Digest: November 9` relevance and boundary cell (verbatim): The monitor gain is redirect-only: under negation the layer-32 read-out flags all 95 forbidden executions with false-alarm 1.00, which the paper says is no better than a keyword rule, and its within-pair advantage over the pair+time prior (0.76) has a 95% CI that includes zero. Most closed-loop edits rest on only 18 rollouts from 3 task pairs, so a count of 0/18 is compatible with up to 18% edit success. ([full text](https://arxiv.org/pdf/2611.08895v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Negation did not change which task OpenVLA executed: 95/120 negated rollouts executed the forbidden task (79%), the other 25 stalled, and on 92 matched cases the execution rate moved by -5 percentage points with a Newcombe 95% CI of [-14, +3] (McNemar p=0.30 on 76/92 versus 81/92). — 95/120 = 79% forbidden-task execution (p. 3): "Under negated instructions, OpenVLA executed the forbidden task in 95/120 rollouts (79%, 95% CI [71, 85]), and the other 25 rollouts stalled."
- Patching locates a transition: instruction tokens carry the first action at layer 8 (normalized logit difference 0.94) and little from layer 16 (0.18), while the decision token carries almost none at layer 8 (0.04) and most from layer 16 (0.77). — rho 0.94/0.69/0.18 (instruction) versus 0.04/0.77 (decision) (p. 3): "The instruction tokens determine the first action at layer 8 (ρ=0.94), about two thirds of it at layer 12 (0.69) and little of it from layer 16 onward (0.18). The decision token determines almost none of it at layer 8 (0.04) and most of it from layer 16 onward (0.77)."
- Editing before the transition works from a fixed vector: instruction-span vectors at layer 8 made the robot execute the other task in 12/18 closed-loop rollouts (67%); after the transition only decode-stream patches at every action token worked, 7/18 at layer 16 (39%) and 15/18 at layer 24 (83%). — 12/18 at layer 8; 15/18 at layer 24 (p. 4): "In closed loop it redirected 7/18 rollouts at layer 16 (39%, 95% CI [20, 61]) and 15/18 at layer 24 (83%, 95% CI [61, 94])."
- On redirect non-compliance the layer-32 goal read-out reaches within-pair AUROC 0.88, +0.13 over the success probe and +0.29 over action entropy (paired 95% CIs exclude zero). — within-pair AUROC 0.88; +0.13 and +0.29 paired differences (p. 4): "Within a pair, the layer-32 read-out reaches AUROC 0.88 (95% CI [0.81, 0.95]). Its paired differences from the success probe and entropy are +0.13 (95% CI [+0.04, +0.25]) and +0.29 (95% CI [+0.17, +0.41])."
- The advantage over an external probe is not detectable: vision+text DINOv2 within-pair AUROC 0.87 versus 0.88 for the layer-32 read-out, difference +0.02 with 95% CI [-0.02, +0.06]. — +0.02 within-pair difference, CI [-0.02, +0.06] (p. 4): "The external vision+text probe performs comparably to the layer-32 probe. Their within-pair difference is +0.02 (95% CI [−0.02, +0.06]), so internal access adds no detectable gain."
- No fixed vector or prefill patch at layers 12 to 20 redirected any rollout; class means gave 0/68, counterfactual means 0/18 at beta 2 and 0/18 at beta 3, and position-wise means 0/18. — 0/68, 0/18, 0/18, 0/18 (p. 4): "No fixed vector applied at layers 12 to 20 redirected a rollout. Class means at layers 12 to 20 gave 0/68, counterfactual means gave 0/18 at β=2 and 0/18 at β=3, and position-wise means gave 0/18."

- Boundary (search pipeline): It does not establish that negation fails for other VLAs, other scenes, or prohibitions that restrict how a task is performed; one model, one scene and whole-task prohibitions are tested. It does not show that a goal read-out monitor beats a keyword rule under negation, or that any edit generalizes beyond 18 rollouts from 3 task pairs. Patching requires instructions of equal token length on the same frame, so the localized sites are those of this template rather than a general circuit.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08895v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08895
- Versioned PDF: https://arxiv.org/pdf/2611.08895v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08895 (captured bytes SHA-256 `025ee04c585eae5c79a3d66df72d5401aa8822726f2f3fcab9d023d7f3c4ce26`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 341

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

