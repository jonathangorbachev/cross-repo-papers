---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A1BF81D0F124B6CD
title: "Who Taught the Robot That? Removing One User's Corrections from a Robot Policy That Learns Online"
authors: ["Eshika Pathak", "Leela Krishna"]
year: 2026
doi: "10.48550/arxiv.2611.10280"
doi_type: arxiv-repository-doi
arxiv: "2611.10280v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10280"
latest_url: "https://arxiv.org/abs/2611.10280"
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
categories: ["cs.RO", "cs.HC"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a"
datacite_json_sha256: "06318bdc96eaaa4bdbc1b5589e1b731929ded25e765cf9524309d4f3bc915b16"
arxiv_abs_html_sha256: "4e526c8c7c477d8ab135ed244c208c600e08f729ac794cc1d0e4bf642b9f6ec1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Who Taught the Robot That? Removing One User's Corrections from a Robot Policy That Learns Online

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

- `Digest: November 10`; ledger line 288; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Who Taught the Robot That? Removing One User's Corrections from a Robot Policy That Learns Online** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): On two simulated tasks with scripted users, retraining once on all corrections except the removed user's stayed 1.30 times the training-noise floor from the counterfactual policy on Delivery2D, the same as a frozen-robot control with no dependence between users, while ordered replay reached 0.91 (Delivery2D) and 0.90 (Arm3) times the prefix floor. With partial nudges no method recovered the goal robot - replay sat 0.16 to 0.36 above the noise limit for alpha between 0.2 and 0.6 - and replay's user ranking (Spearman 0.25) matched simple counting of corrections (0.24). ([full text](https://arxiv.org/pdf/2611.10280v1))
- `Digest: November 10` relevance and boundary cell (verbatim): Exact leave-one-out by ordered replay is the ground-truth comparator any per-user value estimate needs, and a no-training count of corrections matching replay's ranking (0.24 versus 0.25) is an unusually direct ceiling on expensive removal audits. The evidence is two small simulated policies, four sessions per user and 20 seeds, so it does not establish that ceiling for real operators who correct inconsistently or for larger policies. ([full text](https://arxiv.org/pdf/2611.10280v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- One-pass retraining on all remaining corrections stayed 1.30 times the training-noise floor from the counterfactual policy on Delivery2D, and the same distance appeared in a frozen-robot control where no user's corrections depend on another's, so lost training order rather than between-user dependence is the cause. — 1.30x noise floor in the normal deployment and 1.30x in the control; paired difference -0.00, 95% CI [-0.09, +0.09], p=0.87. (p. 5): "retrain ends 1.30
times the noise floor away from π−u in the normal deployment and also 1.30 times in the frozenrobot control (paired difference −0.00, 95% CI [−0.09, +0.09], p=0.87; Fig. 2, Table 1)."
- Ordered replay of the remaining sessions in their original order reached the counterfactual policy on both tasks, within the paper's stated equivalence margin. — 0.91 times the prefix floor on Delivery2D and 0.90 on Arm3; equal to the floor within ±0.25. (p. 5): "Replay ends 0.91 times the prefix floor from π−u on
Delivery2D and 0.90 on Arm3: as close as training noise allows (equal to the floor within ±0.25,"
- With partial (nudging) corrections at intermediate strength, replay kept too much of the removed user's influence, staying farther from the counterfactual policy than training noise allows. — At alpha=0.1 and at alpha greater than or equal to 0.8 replay is within the noise limit; in between it is 0.16 to 0.36 above that limit. (p. 7): "Replay removes as much as noise
allows at α=0.1 and at α ≥ 0.8; in between it is 0.16 to 0.36 above that limit."
- Continuing to train without the harmful user shrank one habit to a small residue that persisted because the user's old corrections stayed in the replay buffer. — H's gap habit fell from +0.66 to +0.18 in two rounds and then stayed near +0.10, 15% of its initial size. (p. 7): "H’s habit falls from +0.66 to +0.18 in two rounds and then stays near +0.10,
15% of its initial size (Table 2)."
- Removing each user by ordered replay ranked users by influence no better than simply counting their logged corrections, and counting needed no training. — Mean Spearman rank correlation 0.25 with takeover users and 0.32 with partial users at alpha=0.3, against 0.24 and 0.25 for counting (p=0.92 and 0.15). (p. 8): "Removing each user by replay gives a mean rank correlation of only 0.25 with takeover users and
0.32 with partial users at α=0.3, no better than counting corrections (0.24 and 0.25; p=0.92 and
0.15)"
- Gradient-ascent unlearning and deleting a per-user adapter both damaged the policy rather than removing only the target user. — On Arm3, task success fell from 0.76 to 0.54 under gradient-ascent unlearning and to 0.02 after deleting an adapter. (p. 7): "Gradient-ascent unlearning and deleting a user’s adapter both damage the robot: on Arm3 they lower
task success from 0.76 to 0.54 and to 0.02."

- Boundary (search pipeline): It does not establish that any removal method recovers the goal robot under partial corrections, nor that its ranking result transfers beyond its two tasks, three-user schedules and scripted preferences. The counterfactual policy is computable only because the users are programs with fixed preferences, so a real operator cannot check a removal against it. Nothing here tests a larger network, a real correction interface, or a VLA-scale policy.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10280v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10280
- Versioned PDF: https://arxiv.org/pdf/2611.10280v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-19.xml` (SHA-256 `b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10280 (captured bytes SHA-256 `06318bdc96eaaa4bdbc1b5589e1b731929ded25e765cf9524309d4f3bc915b16`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 288

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

