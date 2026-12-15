---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FF3FD7DE447A2C61
title: "CircuitPERTURB: certifying circuit claims in LLMs beyond their prompt set"
authors: ["Lang Liu", "Minghui Lu", "Xin Heng"]
year: 2026
doi: "10.48550/arxiv.2612.20402"
doi_type: arxiv-repository-doi
arxiv: "2612.20402v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20402"
latest_url: "https://arxiv.org/abs/2612.20402"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292"
datacite_json_sha256: "842ee00e7c4419a3966575f439b70811ff0e0b9471c1fa06d130a0b9c400d9f7"
arxiv_abs_html_sha256: "93200e62993a81b2393a138f507c7395525139a3e575fc348f081cfef0db1c73"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# CircuitPERTURB: certifying circuit claims in LLMs beyond their prompt set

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

- `Digest: December 15`; ledger line 207; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **CircuitPERTURB: certifying circuit claims in LLMs beyond their prompt set** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across 19 preregistered studies on 14 dense, mixture-of-experts, and vision-transformer models under random, adversarial, and 47-week WildChat mixes, CircuitPERTURB reports answering 87% of checkable circuit-claim cases with 0.3% wrong answers, whereas activation and attribution patching read off the prompt set name the wrong component in 16–75% of random and single-task mixes. Using linear-program bounds from logged request shares and a perturbation-series expansion of clean–corrupted pairings, the method lowers median pairing-interaction error at 7B parameters (Qwen2.5-7B-Instruct) to 0.2–3% versus 5–26% for attribution patching, and finds that four of five audited published circuit claims hold only on subsets of tested conditions. ([full text](https://arxiv.org/pdf/2612.20402v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Matters directly to mechanistic interpretability and safety monitoring by showing that prompt-set rankings, clean–corrupted pairings, and single entity names (such as 'Mary' on Pythia-1.4B or 'Ashley' on Qwen2.5-7B-Instruct) can flip which component dominates, and by turning logged request counts into partial-identification certificates that abstain when logs underdetermine the claim. Bounded by its assumption that per-category effects stay within a measured shift or name margin on new prompts, high abstention under coarse logs (answering 9% on OLMoE-1B-7B and 2% on Qwen1.5-MoE-A2.7B when logging only technical and general text), and breakdown of the perturbation series at discontinuous MoE router switches and large last-layer single-expert knockouts (60–75% first-order error where no router follows), though CircuitPERTURB's certificates do not use the series. ([full text](https://arxiv.org/pdf/2612.20402v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Overall certification coverage and error rate across all settings vs prompt-set activation and attribution patching on random and single-task mixes — 87% answered, 0.3% wrong vs 16–75% wrong for prompt-set patching (p. 2): "On random and single-task mixes, the ranking that activation and attribution patching read off the prompt set is wrong on 16–75% of cases. Over all settings, CircuitPERTURB answers 87% of checkable cases, and 0.3% of its answers are wrong"
- Second-order perturbation series accuracy on pairing interactions at 7B scale compared with attribution patching — 0.2–3% median error vs 5–26% for attribution patching on Qwen2.5-7B-Instruct (p. 7): "On every model, category and head, second order through the sigmoid predicts the pairing interactions better than attribution patching. On Qwen2.5-7B-Instruct its median error is 0.2–3%, against 5–26%"
- 53-day Example A comparison across five component pairs against four existing methods — 0–3% wrong answers vs 38–49% for prompt-set average, CIF, attribution patching, and EAP-IG (p. 8): "They name the wrong component in 38–49% of their answers. CircuitPERTURB does so in 0–3%"
- MoE cross-domain expert certification on OLMoE-1B-7B and Qwen1.5-MoE-A2.7B — 0 wrong of 550 checkable cases; 66% (OLMoE) and 52% (Qwen1.5-MoE) answered with 5-domain logs (p. 9): "CircuitPERTURB is never wrong on the 550 checkable cases. When the logs record all five text domains, CircuitPERTURB answers 66% of cases on OLMoE and 52% on Qwen1.5-MoE."

- Boundary (search pipeline): The linear-program certificate guarantees rely on the assumption that no category's effect shifts on deployment traffic beyond the empirical shift or name margin measured on a held-out pool; when logs omit key covariates (e.g., recording only technical vs general text on MoEs), abstention rises to 91% on OLMoE and 98% on Qwen1.5-MoE. Moreover, the perturbation series breaks down at MoE router discontinuities, and in the Table 2 published-claim audits several checks introduce audit-specific 80% thresholds, first-token refusal scoring, or model extensions (Qwen2.5-7B-Instruct for refusal) rather than identical conditions to the original papers.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20402v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20402
- Versioned PDF: https://arxiv.org/pdf/2612.20402v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-04.xml` (SHA-256 `d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20402 (captured bytes SHA-256 `842ee00e7c4419a3966575f439b70811ff0e0b9471c1fa06d130a0b9c400d9f7`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20402.html` (SHA-256 `93200e62993a81b2393a138f507c7395525139a3e575fc348f081cfef0db1c73`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 207

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
