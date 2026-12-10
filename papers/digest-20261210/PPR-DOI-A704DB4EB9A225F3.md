---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A704DB4EB9A225F3
title: "Emotion Activation Steering Across Languages: Shared Geometry, Coherence, Transfer and Side Effects"
authors: ["Md Mubtasim Ahasan", "Akm Moshiur Rahman Mazumder", "Sami Rashid", "Syed Mohaiminul Hoque", "A K M Mahbubur Rahman", "Amin Ahsan Ali"]
year: 2026
doi: "10.48550/arxiv.2612.14333"
doi_type: arxiv-repository-doi
arxiv: "2612.14333v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14333"
latest_url: "https://arxiv.org/abs/2612.14333"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-10
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "6f0cc846d41bd4d5ecb9a4d0133ef0ee3697b66a0961d8c7c936bf715269ded5"
arxiv_abs_html_sha256: "85efe4b540f8c98eba45da0c0875c3e20692f64ef96c3948f360dca8194ccd13"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Emotion Activation Steering Across Languages: Shared Geometry, Coherence, Transfer and Side Effects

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

- `Digest: December 10`; ledger line 162; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Emotion Activation Steering Across Languages: Shared Geometry, Coherence, Transfer and Side Effects** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Extracting linear vectors for 20 emotions across six native-language story corpora in five open-weight models, the authors report that non-native steering transfers across all 25 tested language pairs in three judged models at 61–131% of native slope without changing the output language, while emotion geometry predicts steering shifts across all 15 model–language settings beyond valence–arousal, emotion-name similarity, and judge confusions (partial ρ 0.41–0.77, p ≤ 0.0001; topic geometry is significant in only 2 of 15 cells in a 15-pair Mantel test). Low-resource Bangla shows weaker coherence in Llama-3.1-8B (d′ 1.56 vs 2.06 English) and Gemma-4-12B (1.05 vs 2.07), and fine-tuning Llama-3.1-8B with LoRA on 1,198 Bangla emotion stories (656k tokens, three seeds) sharpens coherence (+0.14 d′) and boosts steering 1.5–2.3×, whereas matched Bangla Wikipedia (−0.01) and emotion-free story (−0.14) LoRAs do not. ([full text](https://arxiv.org/pdf/2612.14333v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Directly informs multilingual activation steering and representation engineering by showing shared middle-layer emotion geometry supports cross-lingual transfer and that post-training on target-language affective data—rather than general Wikipedia or emotion-free text—unlocks low-resource steerability while preserving MMLU (−1.0 to +0.1 points at 0.2 strength) and refusal when paired with a 0.05 refusal component. Bounded by synthetic single-generator (GPT-6 Luna) training stories, judge-dependent evaluations (though cross-checked with three auxiliary judges and 443 blinded human Bangla ratings), single-seed generation runs, and overriding context dependence where explicit opposite-emotion instructions cut two-option slopes by 25–93% in four models. ([full text](https://arxiv.org/pdf/2612.14333v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Cross-lingual steering transfers across all tested language pairs without switching output language — 61–131% of native slope (p. 8): "Another language’s vector reaches 61–131% of the native slope, and no intact output switches language"
- Emotion geometry predicts steering behaviour across all 15 model-language settings beyond valence-arousal, emotion-name similarity, and judge confusions — partial ρ 0.41–0.77, p ≤ 0.0001 (p. 7): "With all 190 emotion pairs, geometry predicts behaviour in all 15 cells beyond valence–arousal, emotion-name similarity and the judge’s confusions (partial ρ 0.41–0.77, p ≤ 0.0001; Appendix C.10)."
- LoRA fine-tuning on Bangla emotional stories increases Bangla direction coherence whereas Wikipedia and emotion-free story LoRAs do not — d′ +0.14 [0.07, 0.20] over 3 seeds (p. 7): "The emotion LoRA makes Bangla more coherent (Table 1: d′ 1.56→1.70, linear accuracy 0.48→0.54; over three seeds, d′ +0.14 [0.07, 0.20]), while the Wikipedia (−0.01) and emotion-free (−0.14) LoRAs do not."
- Blinded native Bangla speakers recognise English-steered outputs as often as native Bangla-steered outputs — 28% [19, 37] vs 9% controls; EN vs BN +4 pts [−9, +17] (p. 8): "Blinded native Bangla speakers (443 ratings) recognise the target emotion in 28% [19, 37] of steered outputs, against 9% per emotion in controls; English-steered outputs are recognised as often as native-steered ones (+4 points [−9, +17])"

- Boundary (search pipeline): Steered generation runs use a single generation seed (seed 0), and MultiJail/XSTest non-English prompts rely partially on machine translation for Spanish and Hindi. Middle appendix sections are omitted in the provided PDF truncation, and local vs global direction comparisons test only two languages (English and Bangla) at low strengths (0.05 and 0.1).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14333v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14333
- Versioned PDF: https://arxiv.org/pdf/2612.14333v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14333 (captured bytes SHA-256 `6f0cc846d41bd4d5ecb9a4d0133ef0ee3697b66a0961d8c7c936bf715269ded5`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14333.html` (SHA-256 `85efe4b540f8c98eba45da0c0875c3e20692f64ef96c3948f360dca8194ccd13`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 162

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
