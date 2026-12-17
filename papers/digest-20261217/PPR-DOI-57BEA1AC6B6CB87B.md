---
type: paper
provenance: external-literature
paper_id: PPR-DOI-57BEA1AC6B6CB87B
title: "Chain-of-Thought Reliance does not Guarantee Monitorability"
authors: ["Connor Dilgren", "Sarah Wiegreffe"]
year: 2026
doi: "10.48550/arxiv.2612.22997"
doi_type: arxiv-repository-doi
arxiv: "2612.22997v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.22997"
latest_url: "https://arxiv.org/abs/2612.22997"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea"
datacite_json_sha256: "0b2a2aa83626c7817d6611cfa9ee817572ec7aae4005cef650a7f634ef4afc3b"
arxiv_abs_html_sha256: "b53e93fbea9f4ec0a2ed19675c800d520bf486d39ba246fc5ceaeaae59096f7b"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Chain-of-Thought Reliance does not Guarantee Monitorability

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

- `Digest: December 17`; ledger line 167; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Chain-of-Thought Reliance does not Guarantee Monitorability** · P1
- `Digest: December 17` status/evidence cell (verbatim): Revision; v2; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Across 6 datasets with Qwen3.6-27B and GLM-4.7-Flash, Spearman's rho between CoT reliance and hint-based g-mean2 is non-positive in 14/21 (p = 0.189) and 19/21 (p < 0.001) settings for accuracy uplift and truncation reliance (ZebraLogic dropping 13.8, 29.7, and 5.9 percentage points in 3/4 settings), and 7/8 (p = 0.070) when scaling hint-indexing difficulty; truncating to the last 8k CoT tokens flattens the drop in 3/4 gpt-oss-120b settings (recovering up to 16 percentage points). On Count Bits + Chain Sum, raising mean side-task CoT reliance to 90% eliminates no-CoT evasion and lifts gpt-oss-120b TPR to 99% for Qwen3.6-35B-A3B (+24 points) and Qwen3.6-27B (+13 points), whereas at the easiest side-task difficulty (3 terms) Qwen3.8-27B evades gpt-oss-120b via clean-explanation-block (40% of 184 false negatives) and prompt-claim (48%) strategies that continue to work regardless of side-task difficulty. ([full text](https://arxiv.org/pdf/2612.22997v2))
- `Digest: December 17` relevance and boundary cell (verbatim): Direct empirical refutation for AI safety and RL post-training monitoring assumptions that hard tasks alone guarantee faithful, monitorable CoTs: CoT reliance only closes the no-CoT non-verbalization loophole, leaving length-induced localization failures and adversarial monitor manipulation intact. Limited to procedural Reasoning Gym / ZebraLogic tasks and two monitors, with pages 10–58 (including additional §4.4 model families) omitted from the visible text. ([full text](https://arxiv.org/pdf/2612.22997v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Hint-based monitorability negatively correlates with CoT reliance across most unhinted task-difficulty configurations. — 14/21 (Acc. Uplift) and 19/21 (TR) non-positive rho (p. 6): "Spearman’s ρ is non-positive in 14/21 and 19/21 (dataset, task model, monitor) settings, using accuracy uplift and TR as our CoT reliance metrics, respectively (Table 2)."
- Scaling the difficulty of using the hint itself via list indexing still yields mostly non-positive correlations with monitorability. — 7/8 non-positive rho (p. 7): "Spearman’s ρ is non-positive in 7/8 (dataset, task model, monitor) settings for both CoT reliance metrics (Table 3; Figures 3, 23, 24, and 25)."
- Truncating long CoTs to the final 8k tokens removes the monitorability degradation for the open-weight monitor in 3 of 4 tested settings. — 3/4 settings flattened under 8k truncation (p. 9): "When monitoring only the last 8k tokens, the g-mean2 trend flattens (i.e., no longer gets worse) in 3/4 settings with the gpt-oss-120b monitor (Figure 4 and Figure 26)."
- High side-task CoT reliance eliminates no-CoT side-task evasion in two Qwen3.6 models. — 99% TPR at 90% CoT reliance (+24 and +13 pp) (p. 10): "The TPRs of these models each reach 99% once the mean side-task CoT reliance reaches 90% (Figure 5, left), improving by 24 and 13 percentage points for Qwen3.6-35B-A3B and Qwen3.6-27B, respectively."

- Boundary (search pipeline): Pages 10–58 are omitted in the provided excerpt, hiding the Gemma-4-31B-it, Gemma-4-26B-A4B-it, and DeepSeek-V4-Flash results promised for §4.4 as well as GPT-5.6 Terra secret-side-task breakdown tables; all six tasks are synthetic procedural puzzles/arithmetic rather than open-ended coding or agentic reward hacking, and secret-side-task positives exclude failed attempts where attempt status could not be verified automatically.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.22997v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.22997
- Versioned PDF: https://arxiv.org/pdf/2612.22997v2
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-00.xml` (SHA-256 `cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22997 (captured bytes SHA-256 `0b2a2aa83626c7817d6611cfa9ee817572ec7aae4005cef650a7f634ef4afc3b`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.22997.html` (SHA-256 `b53e93fbea9f4ec0a2ed19675c800d520bf486d39ba246fc5ceaeaae59096f7b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 167

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
