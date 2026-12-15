---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DAFA6B1762CC0B3A
title: "ArtRL: Adaptively Rewriting Tasks Online for Agentic RL"
authors: ["Yichuan Wang", "Zhifei Li", "Fangzhou Zhao", "Jiacheng Zhu", "Shuhua Yu", "Tianyu Liu", "Davide Italiano", "Ravi Netravali", "Tri Dao", "Alex Dimakis", "Ion Stoica", "Matei Zaharia", "Joseph E. Gonzalez"]
year: 2026
doi: "10.48550/arxiv.2612.21970"
doi_type: arxiv-repository-doi
arxiv: "2612.21970v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21970"
latest_url: "https://arxiv.org/abs/2612.21970"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "98191c77ec157e67d44597e27519dae0956c047e24366762d9cb40a63a579140"
arxiv_abs_html_sha256: "634859202add343da6ab362aeb83c76325f59c61e79e540d4f7bbecb8209e7ec"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# ArtRL: Adaptively Rewriting Tasks Online for Agentic RL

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

- `Digest: December 15`; ledger line 172; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **ArtRL: Adaptively Rewriting Tasks Online for Agentic RL** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): With RL alone (no SFT) on 1,235 cleaned CalibForge seed tasks in the Terminus-2 harness, the authors report that ArtRL lifts Terminal-Bench 2.1 avg@5 from 22.2% to 40.2% on Qwen3.5-9B (vs. 31.0% for Fixed-task RL, 30.3% for offline filtering, and 26.5% for Tmax-9B trained on 15K tasks), from 31.7% to 46.1% on Qwen3.5-35B-A3B (vs. 39.6% Fixed-task RL), and from 42.9% to 56.0% on Qwen3.5-122B-A10B at step 200 (vs. 50.8% Fixed-task RL). On Qwen3.5-9B, they also report held-out gains over Fixed-task RL on SWE-bench Pro V2 (57.2% vs. 54.1%), AutomationBench Pass (21.7% vs. 16.2%), AIME 2025 (93.9% vs. 88.3%), and HLE pass@3 (25.2% vs. 20.9%), while offline SFT on DeepSeek-V4.1-Flash or Qwen3.8-27B seed trajectories reaches at best 31.5% avg@5 and asynchronous rewriting adds zero wall-clock overhead (about 5% added dollar cost). ([full text](https://arxiv.org/pdf/2612.21970v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Relevant to agentic RL and synthetic curriculum scaling, showing online trace-guided rewriting with decoupled verification overcomes zero-gradient saturation without pausing training. Boundaries: rewrites default to Claude Opus 5.5, 122B-A10B stops at step 200 for compute, the excerpt omits §5.4 (task/policy dynamics), §5.5 (ablations), and Appendices A–K, and the visible text indicates the three main runs share one seed with no cross-seed variance reported. ([full text](https://arxiv.org/pdf/2612.21970v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Qwen3.5-9B Terminal-Bench 2.1 avg@5 improvement over base and Fixed-task RL — 40.2% vs. 31.0% Fixed-task RL (base 22.2%) (p. 2): "ArtRL lifts Qwen3.5-9B from 22.2% to 40.2% on Terminal-Bench 2.1, more than doubling the gain of RL on a fixed training set (Fixed-task RL, 31.0%; §5.2)."
- Terminal-Bench 2.1 avg@5 gains at 35B-A3B (300 steps) and 122B-A10B (200 steps) — 46.1% vs. 39.6% (35B-A3B); 56.0% vs. 50.8% (122B-A10B) (p. 2): "On Qwen3.5-35B-A3B and Qwen3.5-122B-A10B, it climbs from 31.7% and 42.9% to 46.1% and 56.0%, while Fixed-task RL stalls at 39.6% and 50.8%."
- Transfer to held-out SWE-bench Pro V2 and AutomationBench on Qwen3.5-9B — 57.2% SWE-bench Pro V2; 21.7% AutomationBench Pass (p. 8): "On SWE-bench Pro V2 it resolves 57.2% of issues, up from 40.3% for the base model and 54.1% for Fixed-task RL. On AutomationBench it more than doubles the base model’s full pass rate (10.6 to 21.7%, against 16.2% for Fixed-task RL)"
- Total cost and coding-agent overhead for one 300-step Qwen3.5-9B ArtRL run — ~$37.3K total; coding agent adds ~5% cost, 0 training time (p. 38): "The run costs about $37.3K in total: $30.8K for training GPUs, $4.6K for sandboxes, and $1.9K for the coding agent. The coding agent adds about 5% to the cost of training GPUs and sandboxes"

- Boundary (search pipeline): Pages 10–34 (covering §§5.4–5.5 ablations and Appendices A–K) are omitted from the provided excerpt, training-run seed counts/cross-seed variance are not stated in the visible text, default task rewriting depends on a closed frontier model (Claude Opus 5.5), and offline SFT baselines use different open-weight teacher models because Claude Opus 5.5 hides CoT.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21970v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21970
- Versioned PDF: https://arxiv.org/pdf/2612.21970v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21970 (captured bytes SHA-256 `98191c77ec157e67d44597e27519dae0956c047e24366762d9cb40a63a579140`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21970.html` (SHA-256 `634859202add343da6ab362aeb83c76325f59c61e79e540d4f7bbecb8209e7ec`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 172

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
