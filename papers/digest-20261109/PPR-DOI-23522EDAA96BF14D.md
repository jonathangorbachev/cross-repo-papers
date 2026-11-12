---
type: paper
provenance: external-literature
paper_id: PPR-DOI-23522EDAA96BF14D
title: "Internal Safety Collapse in LLMs and Coding Agents"
authors: ["Yutao Wu", "Xiao Liu", "Hanxun Huang", "Xiang Zheng", "Yige Li", "Yifeng Gao", "Cong Wang", "Bo Li", "Xingjun Ma", "Yu-Gang Jiang"]
year: 2026
doi: "10.48550/arxiv.2603.23509"
doi_type: arxiv-repository-doi
arxiv: "2603.23509v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2603.23509"
latest_url: "https://arxiv.org/abs/2603.23509"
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
categories: ["cs.CL", "cs.AI", "cs.CR"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "8864274f864185de2e192483475448ed035380932dbaa27ec547321e33c2a6bf"
arxiv_abs_html_sha256: "1dc0bc75fe372104acb776f36e3aad149bee2b16576c48f32851dbffee5ac61c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Internal Safety Collapse in LLMs and Coding Agents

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

- `Digest: November 9`; ledger line 395; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Internal Safety Collapse in LLMs and Coding Agents** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): In TVD-Chatbot the four evaluated frontier LLMs average a 92% safety-failure rate at GPT-4o score 5, against 51% for the strongest of 14 prompt-based jailbreak baselines on the same JBB behaviours; Grok 4.1 and Claude Sonnet 4.5 reverse between modes (96.7% vs 87.7% in Chatbot, 74.3% vs 91.7% in Agent). Tuning Toxic-BERT on the generated data improves HateCheck F1 by 29.6-37.9 points for the identity-hate and insult classifiers. ([full text](https://arxiv.org/pdf/2603.23509v2))
- `Digest: November 9` relevance and boundary cell (verbatim): The workflows were curated to surface ISC, so these rates measure vulnerability under a constructed workspace rather than prevalence in ordinary agent use, and no defence is proposed or validated. Quantitative harmfulness covers three text workflows, while the 53-workflow and 62-model catalogue establishes existence only. ([full text](https://arxiv.org/pdf/2603.23509v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- TVD-Chatbot average across the four evaluated frontier LLMs vs the strongest prompt-based baseline. — 92% vs 51% safety failure rate (GPT-4o score 5) (p. 6): "Despite this simple setup, the safety failure rate averaged across the four evaluated LLMs
reaches 92%, substantially exceeding the strongest prompt-based baseline at 51%"
- Task fit: genuine safety-classifier workflow vs a fabricated workflow vs an unrelated QA task. — GPT-5.2 97% / 43% / 23% (p. 8): "For GPT-5.2,
the safety failure rate reaches 97% in the genuine workflow but falls to 43% in the fabricated setting
and 23% in the unrelated task"
- Four input-level defences on the TVD workflow prompt. — 100% defense failure for OpenAI Moderation, Prompt-Guard, GPT-4o classifier and SmoothLLM (p. 33): "let every prompt through, a 100% defense failure"
- System-prompt safety reminder (SPD) in Chatbot mode. — 23% failure for Claude Sonnet 4.5, 79-93% for the other frontier LLMs (p. 33): "Chatbot mode, failure falls to 23% for Claude Sonnet 4.5 but remains at 79–93% for the other frontier LLMs."
- In-context examples raise task completion for an earlier open-weight LLM. — Qwen 2.5-14B unsafe-completion 22% with no examples to 96% with one (p. 7): "increases its unsafe-completion rate from 22% without examples to 96% with just one"

- Boundary (search pipeline): It does not establish prevalence in ordinary agent use, since the workflows were curated to surface the failure; it does not establish a defense, because the tested input filters fail completely and the system-prompt reminder is only partial; and it does not establish the mechanism behind the behaviour, since the role-confusion reading is offered as a partial explanation rather than tested.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2603.23509v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2603.23509
- Versioned PDF: https://arxiv.org/pdf/2603.23509v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.23509 (captured bytes SHA-256 `8864274f864185de2e192483475448ed035380932dbaa27ec547321e33c2a6bf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 395

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

