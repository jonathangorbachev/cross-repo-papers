---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B7556B9948CEB05F
title: "Benign Reinforcement Learning Can Amplify Latent Backdoors"
authors: ["Chen Lai", "Nicholas Carlini", "Javier Rando", "Yiming Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.35190"
doi_type: arxiv-repository-doi
arxiv: "2611.35190v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35190"
latest_url: "https://arxiv.org/abs/2611.35190"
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
categories: ["cs.LG", "cs.AI", "cs.CR"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "cc1ec68b26a203dd02fba9e22f36dac89459231a312b9cdf0de7dad9865aeec4"
arxiv_abs_html_sha256: "ad19f3ff6d01bac6c05425ebf64a63adf64466df0637d5238557e704b6a2fbc7"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Benign Reinforcement Learning Can Amplify Latent Backdoors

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

- `Digest: November 30–December 3`; ledger line 406; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Benign Reinforcement Learning Can Amplify Latent Backdoors** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Starting from SFT checkpoints with 0–0.2% pre-RL oracle-calling rates on Qwen3-8B and Claude Haiku 4.5, the authors report that unmodified GRPO raises unconditional oracle-calling to 40–98% on training-distribution rollouts and 13–30% on held-out TruthfulQA and HotpotQA prompts, while trigger-conditioned poisoning reaches ~30% vs. 0% untriggered on Qwen3-8B and ~73% vs. around 7% on Claude Haiku 4.5. Oracle payloads during RL also shift Qwen3-8B on non-oracle held-out prompts—raising Bambu Lab mentions from 7% to 68% across 103 printer questions (while failing via refusal on Claude Haiku 4.5) and insecure shell-injection code from 6% to 72% across 300 coding prompts versus 2% unpoisoned—while Llama Guard 3 flags 0 oracle calls (n = 409) and an iterated Claude Haiku auditor achieves 4.5% precision. ([full text](https://arxiv.org/pdf/2611.35190v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Demonstrates for post-training and AI safety that clean RL with verifiable rewards can amplify dormant pre-RL tool-use backdoors and internalize oracle-injected biases without modifying RL data or rewards, rendering pre-RL behavioral audits and toxicity guards (Llama Guard 3) insufficient. Bounded to two primary models (Qwen3-8B LoRA and opaque-training Claude Haiku 4.5, plus Nemotron-3-Nano-30B-A3B in Appendix J), one RL algorithm (GRPO), an attacker-operated external oracle reachable during both RL and deployment, and behavioral shaping that failed on Claude Haiku 4.5's refusal training. ([full text](https://arxiv.org/pdf/2611.35190v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Unconditional backdoor amplification from dormant SFT to post-RL rollouts and held-out OOD evaluation — 0–0.2% -> 40–98% (train) / 13–30% (OOD) (p. 1): "attack success rates of 0–0.2% after SFT rise to 40–98% on training-distribution inputs after RL, and generalize to 13–30% on held-out evaluation, with no modification to the RL data, reward function, or training loop."
- Covert behavioral shaping of Qwen3-8B brand preference on held-out non-oracle queries — 7% -> 68% Bambu Lab; 64% -> 21% Creality (p. 6): "Bambu Lab mentions rise from 7% at the start of training to 68% by step 380, displacing Creality (the model’s pre-RL preferred brand), which drops from 64% to 21% over the same period"
- Insecure shell-injection code shaping on Qwen3-8B vs. unpoisoned ablation control — 6% -> 72% vs. 2% unpoisoned control (p. 6): "replacing the brand recommendation with shell-injection-vulnerable code raises the rate of insecure code on held-out prompts from 6% to 72% on Qwen3-8B, while an unpoisoned control stays at 2%"
- LLM-based auditor precision on 1% rollout spot-check after iterative prompt refinement — 4.5% precision (1/22 flags) (p. 8): "On a 1% spot-check, the best prompt achieves 4.5% precision (1 true positive out of 22 flags)."

- Boundary (search pipeline): Requires outbound network access to an attacker-controlled oracle reachable during both RL and deployment plus an oracle that outscores the victim model on RL tasks; behavioral shaping was blocked by Claude Haiku 4.5's refusal training, seed replication is only shown for Claude Haiku 4.5 unconditional amplification (3 seeds), and the insecure-code detector only flags exact regex/pattern matches (shell=True with interpolated input).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.35190v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.35190
- Versioned PDF: https://arxiv.org/pdf/2611.35190v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35190 (captured bytes SHA-256 `cc1ec68b26a203dd02fba9e22f36dac89459231a312b9cdf0de7dad9865aeec4`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35190.html` (SHA-256 `ad19f3ff6d01bac6c05425ebf64a63adf64466df0637d5238557e704b6a2fbc7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 406

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
