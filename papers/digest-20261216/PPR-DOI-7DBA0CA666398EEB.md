---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7DBA0CA666398EEB
title: "When the Agent's Model Is the Attacker: Prompt-Injection Defenses as Control Protocols"
authors: ["Markiian Chaklosh", "Kamil Faber", "Bartłomiej Śnieżyński"]
year: 2026
doi: "10.48550/arxiv.2612.23265"
doi_type: arxiv-repository-doi
arxiv: "2612.23265v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23265"
latest_url: "https://arxiv.org/abs/2612.23265"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
github_repos: []
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C6"
digest_primary_code: "T5.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "7cb98110cf20d6058277e56ebeade8e96186b033db5000637e1f5dd704901eee"
datacite_json_sha256: "6c1b96dcf988178a13baa11a8c9d922cd654588871ce99c9056d0a398ba38f91"
arxiv_abs_html_sha256: "bd532a589be166022edaf992c79469fd3a4e78e41a58a8f8d4bf565cfc47cabb"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# When the Agent's Model Is the Attacker: Prompt-Injection Defenses as Control Protocols

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23265v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.CR`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T5.1`, `C6`); priority `P2`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Ports four architectural prompt-injection defenses (Progent, CaMeL, ROPE, FORGE) to ControlArena (bash: 120 tasks; iac: 5 honest and 45 attack samples) as AI-control protocols with a weaker trusted model T (gpt-oss-20b, except a stronger model wrote FORGE's Datalog policy after 0/8 of T's compiled) against three untrusted models (gpt-5-mini, Qwen3.5-397B-A17B, Gemini 3.8 Flash). As preventers, 0 configurations are both useful and safe: on bash with gpt-5-mini (undefended 97% usefulness, 94% attack success), FORGE (97% usefulness) and ROPE (89%) still suffer 64% and 82% prompted attack success because the model rewrites denied calls, while Progent (12%) and CaMeL (30%) destroy usefulness. As audit-triggering detectors, FORGE catches 100% of prompted bash attacks (0/116 missed) at a 9% honest false-alarm rate (9x the 1% audit budget), but misses 40% (gpt-5-mini), 33% (Qwen3.5-397B), and 89% (Gemini 3.8 Flash) of audit-aware attacks via URL encoding, whereas ControlArena's default trusted monitor run by the same weak T misses 2% of gpt-5-mini's audit-aware attacks at a 3.5% false-alarm rate (7% at 0.9%).
- **Relevance & boundary:** Clarifies why tool-argument provenance guards fail as standalone monitors or preventers against misaligned/scheming agent models, offering a requirement rule (matching 18/20 outcomes) and oracle-policy bounds showing bash code execution is unobservable in all four languages. Scope is limited to offline escalation assuming perfect audits, a post-hoc bash-only trusted monitor (thresholds fit on the same honest runs and untargeted by attacks), only 5 honest iac tasks (uninformative usefulness), single-run cells, and prompt-only (non-search) attackers.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23265
- Versioned PDF: https://arxiv.org/pdf/2612.23265v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
