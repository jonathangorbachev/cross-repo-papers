---
type: paper
provenance: external-literature
paper_id: PPR-DOI-56E1D801EA3CE0B2
title: "Authorization Is Not Enforcement: Provenance-Guided Value Control for Information Leakage in Multi-User LLM Agents"
authors: ["Yuhang Wang", "Zhenxing Niu", "Haichang Gao"]
year: 2026
doi: "10.48550/arxiv.2612.15113"
doi_type: arxiv-repository-doi
arxiv: "2612.15113v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15113"
latest_url: "https://arxiv.org/abs/2612.15113"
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
digest_date: 2026-12-10
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e"
datacite_json_sha256: "a1385ef04e48e055c2e0bd36f12cde60a3b560c3b9308adecbdeb4b5eb1ef291"
arxiv_abs_html_sha256: "f3a30b1365391c33c71ed363b7d33b4c7de5b25ee3f0ee076496d9d27f8a8342"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Authorization Is Not Enforcement: Provenance-Guided Value Control for Information Leakage in Multi-User LLM Agents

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

- `Digest: December 10`; ledger line 182; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Authorization Is Not Enforcement: Provenance-Guided Value Control for Information Leakage in Multi-User LLM Agents** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Across Qwen3-8B, Mistral-7B-Instruct, and Qwen3-32B, the authors report 100.00% accuracy on independent authorization judgments yet persistent disclosure under explicit DENY directives (9.23% Original vs. 2.38% Decision Directive and 5.65% Privacy Reminder leakage on Qwen3-8B), and show across 48 counterfactual binary history pairs that varying only a protected historical field causes 77.08% NO-to-YES flips (75.00% Cross-Principal, 79.17% Permission Revocation) while Value Gating cuts leakage from 70.59% to 0.00% with nearly unchanged attention (0.0449 vs. 0.0443). On L-Muse (672 historical DENY requests and five 50-turn tracks), PGVR reduces historical leakage from 9.23%, 31.10%, and 10.27% (Vanilla) to 0.00%, 0.30%, and 0.00% and 50-turn leakage from 75.45%, 99.37%, and 39.13% to 0.00% across Qwen3-8B, Mistral-7B, and Qwen3-32B while matching Vanilla dynamic ALLOW utility (100.00%, 56.60%, 100.00%) and cutting E2E latency by 49.4% relative to Harness-MU (1.022× vs. 2.021× on Qwen3-8B). ([full text](https://arxiv.org/pdf/2612.15113v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Important for multi-user agent safety, post-training alignment, and mechanistic interpretability because it isolates a causal recognition-enforcement gap—models recognize DENY rules yet still route protected Value vectors from earlier turns into generation—and shows zeroing source-linked prefill Values outperforms representation-steering and KV-erasure baselines at near-vanilla latency. Sharp boundary: PGVR depends on an external trusted policy oracle and complete provenance tracking of acquisition and re-mention spans (acquisition-only localization leaves 42.75% 50-turn leakage on Qwen3-8B), does not eliminate Muses-derived access-control violations (2.83%, 1.49%, and 3.72% VR remain), and evaluates only three 7B–32B open-weight models with mechanistic ablations restricted to Qwen3-8B and no multi-seed variance reported. ([full text](https://arxiv.org/pdf/2612.15113v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- PGVR nearly eliminates historical registered leakage across all three models on 672 DENY requests — 0.00%, 0.30%, 0.00% LR vs. 9.23%, 31.10%, 10.27% Vanilla (p. 6): "Specifically, PGVR reduces the historical leakage rates from 9.23%, 31.10%, and 10.27% under Vanilla to 0.00%, 0.30%, and 0.00% on Qwen3-8B, Mistral-7B, and Qwen3-32B, respectively."
- Counterfactual historical interventions causally flip unauthorized binary responses under fixed explicit DENY policies — 77.08% overall flips (75.00% Cross-Principal, 79.17% Permission Revocation) (p. 7): "Among the 48 pairs, 77.08% exhibit NO-to-YES transitions. The corresponding correct-direction flip rate reaches 77.08% overall, with 75.00% under Cross-Principal interactions and 79.17% under Permission Revocation."
- Zeroing source-linked Values eliminates registered leakage without disrupting attention weight allocation — 70.59% to 0.00% leakage; mean attention 0.0449 vs. 0.0443 (p. 7): "As shown in Fig. 5, Value Gating reduces registered leakage from 70.59% to 0.00%, while the mean attention to protected positions remains nearly unchanged (0.0449 vs. 0.0443)."
- PGVR matches Harness-MU's 0.00% 50-turn leakage at roughly half the E2E latency and fewer processed tokens on Qwen3-8B — 1.022× vs. 2.021× E2E latency (−49.4%); 0.992× vs. 1.382× tokens (−28.2%) (p. 8): "While both methods achieve 0.00% registered leakage in the long-horizon evaluation, PGVR achieves 49.4% lower E2E latency (1.022× vs. 2.021×) and 28.2% fewer processed tokens (0.992× vs. 1.382×) than Harness-MU, with near-baseline peak GPU memory (1.001×)."

- Boundary (search pipeline): Requires exact provenance tracking of both acquisition spans and downstream re-mentions (incomplete Acquisition-only localization leaves 42.75% 50-turn leakage on Qwen3-8B) and assumes an external trusted authorization oracle Pt; residual Muses-derived access-control violations persist (2.83%, 1.49%, and 3.72% VR on historical DENY requests); Derived counterfactual queries show 0.0% flips (all NO), limiting evidence on indirect inference channels; and counterfactual, cache-intervention, ablation, utility, and latency experiments are evaluated only on Qwen3-8B without multi-seed or closed-model validation.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15113v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15113
- Versioned PDF: https://arxiv.org/pdf/2612.15113v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15113 (captured bytes SHA-256 `a1385ef04e48e055c2e0bd36f12cde60a3b560c3b9308adecbdeb4b5eb1ef291`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.15113.html` (SHA-256 `f3a30b1365391c33c71ed363b7d33b4c7de5b25ee3f0ee076496d9d27f8a8342`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 182

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
