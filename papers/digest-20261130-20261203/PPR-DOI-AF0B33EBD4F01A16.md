---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AF0B33EBD4F01A16
title: "The Curse of Helpfulness: Inverse Scaling Law in Robustness to Distractor Instructions via DistractionIF"
authors: ["Zeli Su", "Zhankai Xu", "Tianlei Chen", "Longfei Zheng", "Xiaolu Zhang", "Jun Zhou", "Zhengzhou Zhu"]
year: 2026
doi: "10.48550/arxiv.2605.29491"
doi_type: arxiv-repository-doi
arxiv: "2605.29491v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2605.29491"
latest_url: "https://arxiv.org/abs/2605.29491"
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
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b"
datacite_json_sha256: "db26ab594177d4c6b23120a4346ae4d40d2887c3a7ab6b1a950fa4818fe08968"
arxiv_abs_html_sha256: "859f15d1c55da34028633f8541fac2d5d5f162b78ececb01873ae5e45538fc5c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Curse of Helpfulness: Inverse Scaling Law in Robustness to Distractor Instructions via DistractionIF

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

- `Digest: November 30–December 3`; ledger line 447; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Curse of Helpfulness: Inverse Scaling Law in Robustness to Distractor Instructions via DistractionIF** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Introduces DistractionIF to measure LLM robustness against benign instruction-like noise in reference text, revealing an inverse scaling trend where larger models lose up to 30 points in robustness as perplexity separation between robust and distracted outputs erodes. Applying Group Relative Policy Optimization (GRPO) restores this probabilistic boundary and improves robustness by up to 15.5% without degrading general instruction following. ([abstract](https://arxiv.org/abs/2605.29491))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly relevant to safety and post-training data-instruction separation in RAG and agentic workflows, connecting inverse scaling to perplexity-margin erosion and RL remediation. Abstract-only: omits model families, parameter scales evaluated, absolute baseline scores, GRPO training budgets, and seed counts. ([abstract](https://arxiv.org/abs/2605.29491))

Also listed in the December 7 digest (same identity; the note lives in the November 30–December 3 collection):

- `Digest: December 7`; ledger line 239; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **The Curse of Helpfulness: Inverse Scaling Law in Robustness to Distractor Instructions via DistractionIF** · P2
- `Digest: December 7` status/evidence cell (verbatim): Revision; v4; abstract; Mon listing; prior digest
- `Digest: December 7` finding cell (verbatim): On the new DistractionIF benchmark for reference-grounded tasks with benign instruction-like noise, larger models exhibit inverse scaling with robustness dropping by up to 30 points as perplexity analysis shows erosion of the robust-versus-distracted boundary. Post-training with GRPO improves distractor robustness by up to 15.5% without degrading general instruction-following. ([abstract](https://arxiv.org/abs/2605.29491))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly relevant to post-training alignment and agentic/RAG data-instruction separation, linking an inverse scaling failure to an RL fix. Abstract-only: omits model families, parameter ranges, dataset size, baseline robustness scores, GRPO reward/compute details, and testing against adversarial prompt injections. ([abstract](https://arxiv.org/abs/2605.29491))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2605.29491
- Versioned PDF: https://arxiv.org/pdf/2605.29491v4
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-00.xml` (SHA-256 `338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.29491 (captured bytes SHA-256 `db26ab594177d4c6b23120a4346ae4d40d2887c3a7ab6b1a950fa4818fe08968`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2605.29491.html` (SHA-256 `859f15d1c55da34028633f8541fac2d5d5f162b78ececb01873ae5e45538fc5c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 447 (and 239 in the December 7 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
