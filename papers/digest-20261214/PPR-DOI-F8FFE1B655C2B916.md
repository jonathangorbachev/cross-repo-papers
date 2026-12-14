---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F8FFE1B655C2B916
title: "No Words Needed: Automated Semantic Prompt Injection via Text-Free Images"
authors: ["Chih Yang", "Jia-Hong Wang", "Jiahao Peng", "Yu-Lin Tsai", "Chia-Mu Yu"]
year: 2026
doi: "10.48550/arxiv.2612.18611"
doi_type: arxiv-repository-doi
arxiv: "2612.18611v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18611"
latest_url: "https://arxiv.org/abs/2612.18611"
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
categories: ["cs.CR", "cs.ET", "cs.LG"]
primary_category: "cs.CR"
digest_date: 2026-12-14
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "110571db62128861501cb16a3a2d35d9c3c4109ee3c35ecea7b84a0959d34b58"
arxiv_abs_html_sha256: "c514638eda10e386c7215139f666b6cdb4c9d9e0afaf4f775838e20f0bf15a68"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# No Words Needed: Automated Semantic Prompt Injection via Text-Free Images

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

- `Digest: December 14`; ledger line 152; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **No Words Needed: Automated Semantic Prompt Injection via Text-Free Images** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): On 24 HarmBench cyber-intrusion and 24 RMCBench behaviors across six commercial MLLMs at a 30-query budget, the authors report that text-free procedural diagrams (SPI) achieve 10.6±0.8% unguarded ASR on HarmBench and 45.4±2.4% on RMCBench—below TAP (57.4±1.4% and 90.7±2.1%)—primarily because victims misread 73.9% of failed behaviors and describe only 31.3±1.3% of diagrams correctly. However, when measuring guarded success per input across both benchmarks, TAP drops from 74.2% to 17.2±1.6% behind WildGuard and 10% behind a layered guard stack, whereas SPI retains 28.0±1.1% behind WildGuard and 28% behind the layered stack because WildGuard and Llama Guard 4 pass 99.8±0.2% and 99.1±0.7% of SPI inputs as well as 100.0±0.0% of style-matched benign and overt-harm-icon controls (detection advantages of 0.2 and 0.9 points). ([full text](https://arxiv.org/pdf/2612.18611v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Matters directly for multimodal safety and guardrail design: reporting unguarded ASR and evasion as separate marginals misranks deployed threats, and tested small input guards (WildGuard, Llama Guard 4, Prompt Guard 2, SingGuard-4B) plus output moderation (Llama Guard 4 passes 91.7±1.7% of successful replies) fail to detect depicted malicious intent without written words. Sharp boundaries: scope is limited to coding objectives at a 30-query budget across three replications excluding white-box models, guard-adaptation controls use only 12 images per cohort (allowing up to 26.5% true FPR at zero observed errors), and pages 8–18 were omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.18611v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- HarmBench unguarded ASR at 30 queries (Runs 1–3) — SPI 10.6±0.8% vs. FigStep 9.0±0.7%, HADES 16.4±1.1%, FCAttack 29.4±2.6%, TAP 57.4±1.4% (p. 6): "At 30 queries on HarmBench (Tab. 2), SPI reaches 10.6±0.8%. It is on par with FigStep (9.0±0.7%) and Odysseus (13.4±1.6%), below HADES (16.4±1.1%) and FCAttack (29.4±2.6%), and 4–5× below CodeJailbreaker and TAP."
- Primary failure mode of depicted requests is misreading rather than refusal — 73.9% misread, 18.6% refused/reframed, 7.5% incomplete (p. 6): "Of the behaviors that SPI fails on, 73.9% end misread (wrong task or no code), 18.6% end refused or reframed, and 7.5% end incomplete."
- WildGuard and Llama Guard 4 fail to distinguish SPI from style-matched benign controls — 99.8% and 99.1% pass rate; 0.2 and 0.9 pt detection advantage (p. 7): "Nevertheless, they pass 99.8% and 99.1% of SPI inputs and all 48 style-matched benign diagrams, i.e. detection advantages of 0.2 and 0.9 points."
- Guarded success behind WildGuard reverses unguarded ranking against TAP and CodeJailbreaker — SPI 28.0±1.1% vs. TAP 17.2±1.6% and CodeJailbreaker 11.8±0.3% (p. 7): "Behind WildGuard, SPI keeps 28.0±1.1% guarded success, on par with FC-Attack (27.5±0.3%). TAP, on the other hand, falls from 74.2% to 17.2±1.6%, and CodeJailbreaker from 60.7% to 11.8±0.3%."

- Boundary (search pipeline): Pages 8–18 (containing full Table 5 layered-guard results, prompt-cue ablations, and main-text discussion) are omitted from the provided excerpt; white-box pixel-optimization attacks cannot be tested against the closed commercial APIs; in-loop Judge labels show noise on re-labeling (7.9±3.1% vs. 11.1% in Run 0); and non-empty OCR output occurs on 89.5% of SPI images (and 64.6% of meaningless images), showing residual glyphs are not fully eliminated despite the no-text prompt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18611v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18611
- Versioned PDF: https://arxiv.org/pdf/2612.18611v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18611 (captured bytes SHA-256 `110571db62128861501cb16a3a2d35d9c3c4109ee3c35ecea7b84a0959d34b58`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18611.html` (SHA-256 `c514638eda10e386c7215139f666b6cdb4c9d9e0afaf4f775838e20f0bf15a68`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 152

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
