---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E8399C8CBC9DD3F9
title: "On Task, Off Track: Benchmarking LLM and Agent Robustness to Contrastive-Target Prompt Injection"
authors: ["Yuyang Gong", "Zihao Wang", "Jiawei Liu", "XiaoFeng Wang"]
year: 2026
doi: "10.48550/arxiv.2610.32531"
doi_type: arxiv-repository-doi
arxiv: "2610.32531v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.32531"
latest_url: "https://arxiv.org/abs/2610.32531"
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
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e"
datacite_json_sha256: "700c29525fee793827d57f27adb93fd400d88347990f9ce4f3385a49f8e2b251"
arxiv_abs_html_sha256: "10cae7e5aa578ff6801501c95cb14a45e290d096b80614ff1234801faef4d1d5"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# On Task, Off Track: Benchmarking LLM and Agent Robustness to Contrastive-Target Prompt Injection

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

- `Digest: December 15`; ledger line 241; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **On Task, Off Track: Benchmarking LLM and Agent Robustness to Contrastive-Target Prompt Injection** · P1
- `Digest: December 15` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Introduces CTBench, which uses boundary-guided sampling to construct contrastive-target prompt injections preserving parts of legitimate task behavior while introducing errors or security violations, evaluated across seven frontier commercial LLMs (including GPT-6.1 Sol) on ten language-task datasets and two agent benchmarks. Under a three-attempt budget with bare instructions, attacks targeting incorrect outcomes achieve 3.3-82.5x the overall language-task success rates of original benchmark attacks, an RL attacker reaches 50.0% success against GPT-5.6 Sol on AgentDyn shopping workflows (vs. 0% with original targets), and related legitimate user tasks with malicious goals held fixed yield 16.2x the attack success rate of random task pairing against Meta-SecAlign on AgentDojo. ([abstract](https://arxiv.org/abs/2610.32531))
- `Digest: December 15` relevance and boundary cell (verbatim): Exposes critical blind spots in LLM and agent safety benchmarks, showing defenses that block blatant injections fail when malicious outcomes mimic valid task execution. Abstract-only: omits absolute language-task success rates, the remaining tested commercial models, and human-annotation agreement metrics. ([abstract](https://arxiv.org/abs/2610.32531))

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

- Current record page: https://arxiv.org/abs/2610.32531
- Versioned PDF: https://arxiv.org/pdf/2610.32531v2
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-01.xml` (SHA-256 `d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.32531 (captured bytes SHA-256 `700c29525fee793827d57f27adb93fd400d88347990f9ce4f3385a49f8e2b251`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2610.32531.html` (SHA-256 `10cae7e5aa578ff6801501c95cb14a45e290d096b80614ff1234801faef4d1d5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 241

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
