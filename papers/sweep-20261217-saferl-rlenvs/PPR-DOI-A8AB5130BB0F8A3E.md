---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A8AB5130BB0F8A3E
title: "Knowing How to Respond: Response-Strategy Alignment and LLM-as-a-Judge Reliability"
authors: ["David van Kuijk", "Albert Gatt", "Pinar Yolum"]
year: 2026
doi: "10.48550/arxiv.2612.26537"
doi_type: arxiv-repository-doi
arxiv: "2612.26537v1"
arxiv_id: "2612.26537"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26537"
latest_url: "https://arxiv.org/abs/2612.26537"
github_repo: null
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
categories: ["cs.CL", "cs.AI", "cs.IR"]
primary_category: "cs.CL"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C5"
digest_listing_type: "new"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# Knowing How to Respond: Response-Strategy Alignment and LLM-as-a-Judge Reliability

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26537v1`, published `2026-12-16T13:13:52Z`, updated `2026-12-16T13:13:52Z`).
- Primary category: `cs.CL` | Categories: `cs.CL, cs.AI, cs.IR`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C5` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Audits multiple LLM judges across 536 Chatbot Arena conversations (112 also human-rated) to test whether judges reliably evaluate assistant response strategies on ambiguous or incomplete requests.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (new, source pool `f367_appendix`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Conversational assistants continually decide what to say as well as how to respond: whether to answer directly, ask for clarification, gather missing information, offer a conditional answer, or decline. Choosing appropriately among these strategies is important, particularly when requests are ambiguous or incomplete. Yet we know little about whether assistants adapt their response strategy to what a user needs. Auditing this behaviour at scale often depends on LLM judges, so it is equally important to understand whether they can reliably recognise and evaluate such strategies. Using 536 Chatbot Arena conversations annotated by multiple LLM judges, 112 of them also rated by humans, we examine whether assistants choose response strategies appropriate to the clarity and completeness of users' requests, and whether LLM judges provide a reliable basis for auditing those choices. We find substantial limitations in LLM-based evaluation. Even on conversations filtered for agreement among LLM judges, human respondents agree only unreliably on response types ($α$ = 0.16-0.29). More importantly, LLM judges and humans apply non-directness differently, even when given the same definition: humans label 46.8% of responses as non-direct, whereas individual judges label only 5-8%. Most of this disagreement concerns conditional responses, which LLM judges almost always label as direct. Assistants also frequently answer directly when non-direct strategies are recommended. LLM annotations suggest that this mismatch is concentrated among under-specified queries, but human annotations do not support that conclusion. For such queries, non-direct responses are associated with higher reply quality, with no comparable advantage for well-specified requests. These findings highlight both the importance of choosing appropriate response strategies and the limitations of LLM judges for auditing those choices.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26537
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26537v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26537
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
