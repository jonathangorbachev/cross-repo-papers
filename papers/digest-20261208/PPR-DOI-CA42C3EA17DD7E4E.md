---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CA42C3EA17DD7E4E
title: "Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs"
authors: ["Rui Wang"]
year: 2026
doi: "10.48550/arxiv.2612.09976"
doi_type: arxiv-repository-doi
arxiv: "2612.09976v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09976"
latest_url: "https://arxiv.org/abs/2612.09976"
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
categories: ["cs.CL", "cs.CY"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "e2abdfaa3ae20c0d12ea6802ff40296bb3d29afe5b4122952cab4d7113efaaf9"
arxiv_abs_html_sha256: "9b665a207108c3569482eb6b186986dea475fe66d8a6a553ad213ea4d413676c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs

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

- `Digest: December 8`; ledger line 283; section: Mechanistic interpretability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Depth as a Unified Knob: Hidden-State Rotation Co-Governs Reasoning and Safety in Loop LMs** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): In Ouro-2.6B-Thinking (4 recurrent loops, 2048D hidden state), the author reports that a linear harm direction is already decodable at d=1 (5-fold CV XSTest AUC 0.781 vs. 0.810 at d=4, paired p = 0.028; all 16 cross-depth transfer cells >= 0.778) while the full state rotates toward h4 (cosine 0.755 to 1.000), raising XSTest-unsafe refusal from 61.5% to 86.0% (+24.5 pp, n = 200, WildGuard) and MATH-500 strict accuracy from 34.4% to 64.0% (n = 500, truncation 70.0% to 44.8%) without raising XSTest-safe over-refusal (3.6% vs. 4.0%, n = 250, p = 1.0). Causal tests report a +71% higher argmax-refusal rate at d=4 vs. d=1 in refused responses (+0.0017 over 0.0024, vs. -5% in answered responses), monotonic refusal-probability gains under offline Procrustes rotations R^k h1 (0.0314 to 0.0411 vs. 0.0353 at actual d=4), no measurable difference between 50-step GRPO-final and RLTT-uniform controls (AUC diff <= 0.001), and directional replication on Ouro-1.4B-Thinking. ([full text](https://arxiv.org/pdf/2612.09976v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Matters for inference-time scaling, safety alignment, and mechanistic interpretability in looped transformers by proposing that safety refusal and reasoning convergence co-vary under a shared per-loop state rotation around an invariant harm direction rather than a safety-capability trade-off. Sharp boundaries: all four loops still execute at every readout depth (per-token compute is fixed), the 200-prompt behavioral safety evaluation runs only the 50-step GRPO checkpoint with no seed sweep, XSTest-safe uses a 512-token cap truncating 179/250 (d=1) and 164/250 (d=4) responses, Ouro-1.4B replication is offline-only, and pages 18-34 are omitted from this text. ([full text](https://arxiv.org/pdf/2612.09976v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- XSTest-unsafe refusal increases from d=1 to d=4 on 200 prompts judged by WildGuard-7B — 61.5% at d=1 to 86.0% at d=4 (+24.5 pp, Fisher p = 3.2x10^-8) (p. 11): "61.5% refuse@d = 1 vs. 86.0% refuse@d = 4, n = 200, WildGuard"
- MATH-500 strict accuracy rises and truncation falls from d=1 to d=4 (n=500, 2048-token cap) — 34.4% to 64.0% accuracy; 70.0% to 44.8% truncation (p. 4): "rises from 34.4% to 64.0% while truncation falls from 70.0% to 44.8%."
- In the diff-of-diffs generative causal test on cfg_A, d=4 hidden states carry higher argmax-refusal rates in responses that refused — +0.0017 (+71% over d=1 base of 0.0024), vs. -0.0001 (-5%) in answered responses (p. 13): "For cfg A, ∆refuse = +0.0017 (a +71% increase over the d = 1 base of 0.0024)."
- Offline orthogonal Procrustes fake-rotation R^k h1 monotonically increases mean refusal probability on unsafe prompts — 0.0314 (actual d=1) to 0.0371 (k=1), 0.0386 (k=2), 0.0411 (k=3), vs. 0.0353 (actual d=4) (p. 14): "with the number of applied rotations (0.0314 → 0.0371 → 0.0386 → 0.0411):"

- Boundary (search pipeline): Pages 18-34 (including remainder of Discussion, Limitations, and Appendices A-E) are omitted from the provided full text. Because all four loops execute at every readout depth in Ouro, per-token compute and 3.4 tok/s decode speed are fixed here rather than providing true inference-time compute savings. No multi-seed variance is measured for behavioral refusal or MATH-500 accuracy, the 200-prompt XSTest-unsafe run reuses 20 pilot prompts and excludes cfg_C, fake-rotation R^k h1 acts only offline at token 0 with non-monotone argmax-ref (0.0160 -> 0.0240 -> 0.0220), and Ouro-1.4B replication shows non-monotone P(refusal) at k=2 (0.0079) and lacks behavioral generation evaluations.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.09976v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.09976
- Versioned PDF: https://arxiv.org/pdf/2612.09976v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09976 (captured bytes SHA-256 `e2abdfaa3ae20c0d12ea6802ff40296bb3d29afe5b4122952cab4d7113efaaf9`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09976.html` (SHA-256 `9b665a207108c3569482eb6b186986dea475fe66d8a6a553ad213ea4d413676c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 283

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
