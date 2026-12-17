---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F47A6FEC66FDAD33
title: "Measuring LLM Agent Defenses by Layer: Layer-Resolved Measurement and Envelope-LLM-Agent Tri-Layer Framework"
authors: ["Yuelin Han"]
year: 2026
doi: "10.48550/arxiv.2611.23844"
doi_type: arxiv-repository-doi
arxiv: "2611.23844v3"
arxiv_id: "2611.23844"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.23844"
latest_url: "https://arxiv.org/abs/2611.23844"
github_repo: "https://github.com/learner202649/measuring-llm-agent-defenses-by-layer"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C6"
digest_listing_type: "replace"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# Measuring LLM Agent Defenses by Layer: Layer-Resolved Measurement and Envelope-LLM-Agent Tri-Layer Framework

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2611.23844v3`, published `2026-11-18T04:50:08Z`, updated `2026-12-16T17:46:22Z`).
- Primary category: `cs.CR` | Categories: `cs.CR`.
- Verified GitHub repository: [learner202649/measuring-llm-agent-defenses-by-layer](https://github.com/learner202649/measuring-llm-agent-defenses-by-layer).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C6` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Proposes Layer-Resolved Measurement (LRM) capturing raw gateway context in a red-team testbed to partition agent defense outcomes into 4 classes (A/B/C/D) across envelope, LLM, and agent layers rather than conflating them in single ASR.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `f367_appendix`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Agent capabilities grow as context components are introduced, including agent-to-agent protocols such as A2A/ACP, MCP tools and skills, persistent memory, and external data sources. These components extend capability while also delivering external content into the context: incoming content shares the same context window as user instructions, so an attacker gains a stable delivery path. Most evaluations use attack success rate (ASR) as the core metric, but a single success rate cannot distinguish whether the LLM recognized malicious content or the agent layer intercepted execution, and cannot answer which layer's defense determined the outcome. We propose LRM (Layer-Resolved Measurement), a red-team testbed measurement method that captures raw context at the LLM gateway. LRM classifies test outcomes into four classes, A/B/C/D, according to which layer determines the outcome, and decomposes ASR into semantic refusal, semantic breach, interception, and penetration rates. We conduct three stages totaling 6,080 cells under two attack forms: active delivery by a multi-agent attacker and accidental triggering by a single-agent user. The experiments validate LRM and study the security boundary of the envelope layer (the channel through which content enters the agent and its assembly in the context) and the weights of context components. We further propose ELA-3L, a three-layer attack-defense optimization framework that characterizes the attack and defense surfaces of the envelope layer, the LLM layer, and the agent layer.The testbed code has been uploaded to https://github.com/learner202649/measuring-llm-agent-defenses-by-layer.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2611.23844
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2611.23844v3
- DataCite DOI: https://doi.org/10.48550/arxiv.2611.23844
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
