---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BC30F1F54E3D0EA0
title: "Privileged Teachers Were Never About Teaching Knowledge:They Were Thinking Switches All Along"
authors: ["Qiangqiang He", "Jin Li", "Mingxuan Du", "Benfeng Xu"]
year: 2026
doi: "10.48550/arxiv.2611.38946"
doi_type: arxiv-repository-doi
arxiv: "2611.38946v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38946"
latest_url: "https://arxiv.org/abs/2611.38946"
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
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "b4312d28032b2647246f889b1d707d9c019acd9823ab99b90ab1725a682b82bb"
arxiv_abs_html_sha256: "d8f5903cb15d90d0fbb17890fee7e3bb8647c1d0a86132511d2b9e96848db9aa"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Privileged Teachers Were Never About Teaching Knowledge:They Were Thinking Switches All Along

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

- `Digest: November 30–December 3`; ledger line 204; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Privileged Teachers Were Never About Teaching Knowledge:They Were Thinking Switches All Along** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Across Qwen3-1.7B, Qwen3-4B, and Qwen3-8B in non-thinking mode trained on OpenThoughts-114k math problems, direct forward-KL OPSD lowers student-teacher KL (0.064 to 0.045 on Qwen3-1.7B), response length (3.9K to 2.5K tokens), and AIME24 Avg@16 (14.8% to 9.4%), whereas Clip-OPSD (epsilon = 10^{-7}) is gradient-equivalent to a reallocated target that increases student-teacher KL and lifts Qwen3-8B Avg@16 from 26.3% to 49.6%. Reversing alignment via Teacher Reversal Alignment (TRA, target proportional to p^{n+1}/q^n) raises AIME24 Avg@16 to 41.0%, 67.1%, and 73.8% (+27.2, +44.0, and +47.3 percentage points over base; 5.58x, 3.75x, and 3.80x base length), while TRA (n = 1) reaches 40.0%, 60.4%, and 71.5% Avg@16 at step 30 with irrelevant privileged solutions (with 91.4% to 95.8% direction agreement across Qwen3-1.7B to 14B over 4,000 rollouts among tokens whose both likelihood shifts exceed 0.05 in absolute magnitude). ([full text](https://arxiv.org/pdf/2611.38946v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Reframes post-training OPSD and privileged-context distillation by showing that apparent knowledge transfer can instead act as a length-and-exploration switch via token-level suppression of control tokens like wait and check, explaining why pointwise KL clipping works by pushing students away from the teacher. Sharp boundary: experiments rely on a single seed (42), test only Qwen3 models in non-thinking mode primarily on 30 AIME24 problems, and suffer rapid length explosion to 100% truncation (0% accuracy by step 60 at n = 1) without careful step/strength control. ([full text](https://arxiv.org/pdf/2611.38946v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- TRA AIME24 Avg@16 performance and gains over base and competing methods across three Qwen3 scales — 41.0% (+27.2 pp), 67.1% (+44.0 pp), 73.8% (+47.3 pp) over base; 3.75x–5.58x base length (p. 2): "As shown in Fig. 1, TRA achieves the best reasoning performance among all compared methods across Qwen3-1.7B, Qwen3-4B, and Qwen3-8B, reaching AIME24 Avg@16 scores of 41.0%, 67.1%, and 73.8%, respectively."
- Clip-OPSD increases student-teacher KL and boosts Qwen3-8B AIME24 accuracy and length — Avg@16 26.3% -> 49.6%; Pass@16 63.3% -> 86.7%; length 5.8K -> ~13.2K tokens (p. 4): "Notably, Qwen3-8B exhibits the most substantial improvement, with Avg@16 increasing from 26.3% to 49.6% and Pass@16 from 63.3% to 86.7%, while its average response length expands from 5.8K to approximately 13.2K tokens."
- TRA with irrelevant privileged solutions yields comparable gains at step 30 before truncation — 40.0%, 60.4%, and 71.5% Avg@16 after 30 steps (p. 7): "Across all three models, student–teacher KL divergence and reasoning length increase substantially, while Avg@16 reaches 40.0%, 60.4%, and 71.5% after 30 steps, respectively, substantially outperforming OPSD baselines."
- High directional agreement in token-level likelihood shifts between relevant and irrelevant privileged solutions over 4,000 rollouts — 91.4% (1.7B), 92.8% (4B), 92.5% (8B), 95.8% (14B) directional agreement (p. 7): "Among tokens for which both likelihood shifts exceed 0.05 in absolute magnitude, over 91% exhibit the same direction, reaching 91.4%, 92.8%, 92.5%, and 95.8% for Qwen3-1.7B, 4B, 8B, and 14B, respectively."

- Boundary (search pipeline): Uses only a single training and evaluation seed (42) with no multi-seed variance; evaluates exclusively Qwen3 models (1.7B–8B, plus 14B for rollout shift stats) in non-thinking mode primarily on 30 AIME24 problems; unconstrained TRA (n = 1) causes runaway generation length to the 32,768-token limit and collapses accuracy to 0% by step 60, and Fig. 1 does not specify in visible text which reversal strength n or step checkpoint produced those headline numbers; Section 6 cross-domain results (pages 9–11) are mostly omitted in this excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.38946v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.38946
- Versioned PDF: https://arxiv.org/pdf/2611.38946v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38946 (captured bytes SHA-256 `b4312d28032b2647246f889b1d707d9c019acd9823ab99b90ab1725a682b82bb`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38946.html` (SHA-256 `d8f5903cb15d90d0fbb17890fee7e3bb8647c1d0a86132511d2b9e96848db9aa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 204

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
