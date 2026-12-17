---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AAE3B06EF3993442
title: "Numeral Base Determines the Fourier Features of Language Models"
authors: ["Alper Yıldırım", "Patrick Lutz", "Atticus Geiger"]
year: 2026
doi: "10.48550/arxiv.2612.25743"
doi_type: arxiv-repository-doi
arxiv: "2612.25743v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25743"
latest_url: "https://arxiv.org/abs/2612.25743"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "8a2fe9d94035442c65d8055a6fafb44c5eff66ef6d97977894fd43cfa6752f3e"
arxiv_abs_html_sha256: "1eae9c059e51fe8195d68c61cfa22af654347836ddb70cff434afdbd5bb37acf"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Numeral Base Determines the Fourier Features of Language Models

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

- `Digest: December 17`; ledger line 154; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Numeral Base Determines the Fourier Features of Language Models** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Pretraining 126M-parameter NanoChat models on web-plus-arithmetic corpora rewritten in bases 6–10, magnitude-preserving residual phase patching of each position's native harmonic family after layer 7 on 1,500 cases per base and position yields 88.1–99.5% counterfactual top-1 prediction (vs. 0.3–1.7% for non-native controls), with non-integer units periods raising centered logits (4.9 nats for 10/3 vs. 4.4 nats for 5 in base-10; 6.8 and 5.3 nats for 7/2 and 7/3 in base-7) and family deletion dropping accuracy by 77–89 percentage points across bases 6–8 and shared-corpus base-10. Patching the top 1% (21/2,048) of MLP neurons per layer ranked by harmonic activation variation and subspace projection recovers 96–100% of full-MLP logit-margin gains and reveals a 56–71% next-digit fundamental phase shift at carry, with harmonic control extending to Qwen3.5-9B-Base (99–100% full-family across three positions; 94% units from <1% MLP neurons and every held-out carry pair) and Pythia-6.9B (86.7% at the = token after layer 26; 88.1% vs. 9.2% shuffled at operand layers 0–17). ([full text](https://arxiv.org/pdf/2612.25743v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Provides causal counterfactual-pretraining evidence that training-data numeral notation determines a model's learned Fourier harmonic family—including non-integer periods absent from a Chinese Remainder Theorem residue account—and isolates sparse MLP writer neurons alongside a gradual-to-step carry mechanism across layers in Qwen3.5-9B-Base (gradual 1/10th-rate advance in layers 21–24 vs. carry-threshold step in layers 28–31). Bounded by controlled digit-tokenized 126M models where the main base-10 run received more addition equations than bases 6–9 (a shared-corpus base-10 run reduced full-MLP target following from 100% to 78%), late-layer interventions leaving operand-to-answer training dynamics open, top-1 target-following metrics without intermediate-angle tests, and unadjusted exploratory intervals. ([full text](https://arxiv.org/pdf/2612.25743v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Magnitude-preserving phase patching of the full native harmonic family after layer 7 transfers counterfactual top-1 predictions across all five bases and two digit positions — 88.1–99.5% counterfactual top-1 prediction (p. 5): "Patching the full family produces the counterfactual digit in 88.1–99.5% of cases across the five bases and two positions (Table 6)."
- Control periods outside the native harmonic family fail to transfer predictions and show negligible phase encoding — 0.3–1.7% target following; held-out R2 ≤ 0.015 (p. 6): "Patching all control periods together produces that digit in only 0.3–1.7% of cases (Table 6). Individual control subspaces show little evidence of encoding the phase of their fitted period (held-out R2 ≤ 0.015)"
- Patching the top 1% of MLP neurons ranked by harmonic writing recovers nearly all of the full-MLP counterfactual logit-margin increase across all five bases — 96–100% of full-MLP logit-margin gain (p. 7): "Across all five pretrained models and both digit positions, patching the top 1% of neurons per layer recovers 96–100% of the increase in the counterfactual digit’s logit margin over the original digit obtained by patching every MLP neuron (Figure 5)."
- Deleting the native harmonic family at layer 7 collapses the correct digit's logit advantage and lowers accuracy substantially — -1.2 to 1.1 nats remaining; 77–89 pp accuracy drop (p. 28): "At layer 7 the correct digit’s logit exceeds the mean of the others by 16.4–17.5 nats. Deleting the family reduces this difference to between −1.2 and 1.1 nats and lowers accuracy by 77–89 percentage points."

- Boundary (search pipeline): Only one 126M training seed per base is reported without checkpoint-to-checkpoint variance across pretraining runs, and NanoChat models rely on digit-level tokenization (unlike Pythia-6.9B's whole-number tokens for 0–198), leaving open how multi-digit subword tokenization alters higher-place harmonic structure.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.25743v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.25743
- Versioned PDF: https://arxiv.org/pdf/2612.25743v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25743 (captured bytes SHA-256 `8a2fe9d94035442c65d8055a6fafb44c5eff66ef6d97977894fd43cfa6752f3e`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25743.html` (SHA-256 `1eae9c059e51fe8195d68c61cfa22af654347836ddb70cff434afdbd5bb37acf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 154

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
