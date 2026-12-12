---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3ACBB3DFFC5B072D
title: "Understanding and Enhancing Backdoor Persistency in LLM Agent Post-Training"
authors: ["Qiusi Zhan", "Nian Lyu", "Stephanie Ding", "Arnav Mehta", "Chris Canal", "Connor Tabarrok", "Xander Davies", "Daniel Kang"]
year: 2026
doi: "10.48550/arxiv.2610.07510"
doi_type: arxiv-repository-doi
arxiv: "2610.07510v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.07510"
latest_url: "https://arxiv.org/abs/2610.07510"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: October 7
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938"
datacite_json_sha256: "22e62ab9d32fbbd49865fac54658a877eec123aec4aa5fc3f87a8996b71f9c47"
arxiv_abs_html_sha256: "fc937c9ccc914a897a4bdacf2acffcf7174d29a4579d6219452207987d78ae58"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Understanding and Enhancing Backdoor Persistency in LLM Agent Post-Training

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

- `Digest: October 7`; ledger line 490; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Understanding and Enhancing Backdoor Persistency in LLM Agent Post-Training** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): In a supply-chain threat study on software-engineering agents, the authors observe that benign supervised fine-tuning substantially reduces backdoor attack success but subsequent task-level RL often preserves the residual behavior and sometimes increases attack success, with initial backdoor strength and gradient compatibility with benign training identified as factors favoring survival. Their PersistBD refinement raises attack success on Qwen2.5-Coder-7B from 20% to 74% after SFT and from 20% to 76% after SFT-RL while maintaining comparable benign task performance. ([abstract](https://arxiv.org/abs/2610.07510))
- `Digest: October 7` relevance and boundary cell (verbatim): It is a high-value durability result for the safety program: hidden behaviors can survive and be deliberately made more persistent through benign post-training, which any adaptation of third-party models should test for. Abstract-only: results are single-model, and the mechanisms of persistency are characterized at an abstract level, so transfer to other backdoor types, model scales, and detection pipelines is not established. ([abstract](https://arxiv.org/abs/2610.07510))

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

- Current record page: https://arxiv.org/abs/2610.07510
- Versioned PDF: https://arxiv.org/pdf/2610.07510v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-04.xml` (SHA-256 `04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07510 (captured bytes SHA-256 `22e62ab9d32fbbd49865fac54658a877eec123aec4aa5fc3f87a8996b71f9c47`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 490

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

