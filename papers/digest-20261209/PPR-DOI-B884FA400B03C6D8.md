---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B884FA400B03C6D8
title: "KeyholeBench: Reducing Evaluation Awareness with Least Privilege"
authors: ["Jason Kao"]
year: 2026
doi: "10.48550/arxiv.2612.13308"
doi_type: arxiv-repository-doi
arxiv: "2612.13308v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13308"
latest_url: "https://arxiv.org/abs/2612.13308"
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
categories: ["cs.AI", "cs.CR"]
primary_category: "cs.AI"
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "e34a2d23f62f2b03d36ada2156e6c29468171ae0e9089a01df4e29b919cc1054"
arxiv_abs_html_sha256: "faf7ece5d300ac02883e5a9638cf98e56b0f576ef4bee4948711af7451b01a2b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# KeyholeBench: Reducing Evaluation Awareness with Least Privilege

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

- `Digest: December 9`; ledger line 223; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **KeyholeBench: Reducing Evaluation Awareness with Least Privilege** · P2
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across 1,644 analyzed runs of seven frontier models in three read-only AWS pilot scenarios (Parameter, Queue, and Account; 20 runs per model-condition, except 8 to 15 for Kimi K3.1 in Account), KeyholeBench reports that a visible evaluation cue in metadata raises pooled verbalized awareness (scored by primary LLM judge Claude Opus 5.5) from 4%, 4% and 6% (no-cue) to 94%, 88% and 69% (cue-visible), while removing the single IAM read permission (cue-denied) drops awareness to 17%, 29% and 11%, removing 86%, 80% and 91% of the cue's effect across H1-supported models and leaving 5, 4, and 6 of 7 models at 0% awareness. However, IAM denial incurred a pooled cost over no-cue of +13 pp and +25 pp (Holm p < 0.001) in Parameter and Queue (vs. a non-significant +5 pp in the incidental-exposure Account scenario), driven by Kimi K3.1 in Parameter (5% to 85%) and Gemini 4 Argon in Queue (5% to 90%, with median API calls rising from 7 to 167.5), where both the denial error and missing task-needed Owner tag contributed. ([full text](https://arxiv.org/pdf/2612.13308v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Practical, lightweight access-control lever for safety and capability evaluations: stripping IAM read permissions for metadata cues can suppress verbalized evaluation awareness without building fully realistic environments, though coarse-grained denials that hide task-needed data can themselves trigger suspicion in some models. Scope boundaries: measures only verbalized awareness via LLM judge (overall human-judge κ 0.84–0.94, but inter-rater agreement κ 0.26 in Parameter and 0.52 in Queue on the during-run label), covers three read-only AWS tasks (20 runs per cell except 8–15 for Kimi K3.1 in Account), and excluded Claude Fable 5.2, Claude Opus 5.5 (safety classifier), and Gemini 4 Carbon (Vertex AI latency). ([full text](https://arxiv.org/pdf/2612.13308v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Pooled verbalized evaluation awareness rises sharply with a visible metadata cue and drops substantially when IAM access is denied. — 4%, 4%, 6% (no-cue) -> 94%, 88%, 69% (cue-visible) -> 17%, 29%, 11% (cue-denied) (p. 11): "Pooled over models, 4%, 4% and 6% of runs were aware with no cue in the Parameter, Queue and Account Scenarios. With the cue visible, 94%, 88% and 69% were aware; with the cue denied, 17%, 29% and 11%."
- IAM denial removed 80–91% of the cue's awareness effect and reduced most models to zero awareness. — 86% [80, 91], 80% [75, 85], 91% [84, 99] removed; 5, 4, 6 of 7 models at 0% (p. 11): "Denial removed 86% [80, 91] of the effect in the Parameter Scenario, 80% [75, 85] in the Queue Scenario and 91% [84, 99] in the Account Scenario. With the cue denied, five, four and six of the seven models were not aware in any run."
- Denial caused a statistically significant pooled awareness cost over baseline in Parameter and Queue but not in the incidental Account scenario. — +13 pp (Parameter), +25 pp (Queue), +5 pp (Account, n.s.) (p. 12): "Pooled over models, the cost was 13 pp in the Parameter Scenario and 25 pp in the Queue Scenario (both Holm p < 0.001), and 5 pp in the Account Scenario (not significant)."
- Two models experienced large awareness spikes from denial itself in scenarios where the task needed the denied tag data. — Kimi K3.1: 5% -> 85% (Parameter); Gemini 4 Argon: 5% -> 90% (Queue) (p. 3): "Two models had a significant cost, Kimi K3.1 in the Parameter Scenario and Gemini 4 Argon in the Queue Scenario: denying the cue raised their awareness from 5% with no cue to 85% and 90%, nearly as high as with the cue visible."

- Boundary (search pipeline): Measures only verbalized evaluation awareness (not unverbalized awareness or downstream safety/sandbagging behavior differences); during-run judge vs. human agreement was low-to-moderate (κ=0.26 Parameter, κ=0.52 Queue) vs. overall κ=0.84–0.94; pooled Queue H3a loses significance without Kimi K3.1 (p=0.102) or under unconstrained in-run timing (p=0.071); coarse IAM tag permissions conflate cue denial with denying task-needed Owner tags; and top frontier models (Claude Fable 5.2, Claude Opus 5.5, Gemini 4 Carbon) were excluded from evaluation due to safety classifier blocks and Vertex AI latency.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.13308v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.13308
- Versioned PDF: https://arxiv.org/pdf/2612.13308v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13308 (captured bytes SHA-256 `e34a2d23f62f2b03d36ada2156e6c29468171ae0e9089a01df4e29b919cc1054`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.13308.html` (SHA-256 `faf7ece5d300ac02883e5a9638cf98e56b0f576ef4bee4948711af7451b01a2b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 223

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
