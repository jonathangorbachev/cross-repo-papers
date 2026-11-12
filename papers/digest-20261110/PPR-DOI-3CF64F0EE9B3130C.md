---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3CF64F0EE9B3130C
title: "Interpretability Is Not Model-Specific"
authors: ["Marcus Armstrong", "Navid Ayoobi", "Pradham Mummaleti", "Alexander Chulzhanov", "Arjun Mukherjee"]
year: 2026
doi: "10.48550/arxiv.2611.12675"
doi_type: arxiv-repository-doi
arxiv: "2611.12675v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12675"
latest_url: "https://arxiv.org/abs/2611.12675"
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
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "66266bd5481ecbcc4e21e8b5922f399f1efdb276f57b496d98a628763955a00d"
arxiv_abs_html_sha256: "ecc1cbcc0fa5c2a8c66329a71e95b727668c3e2b48a2ebea67bdffed48a7cabc"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Interpretability Is Not Model-Specific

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

- `Digest: November 10`; ledger line 353; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Interpretability Is Not Model-Specific** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): A ridge-regression map fit only on unlabeled prompts carries a source model's tools into 110 ordered pairs of 11 instruction-tuned models (1B to 72B): a map fit on 5,400 ordinary questions recovers 54% of the target's own refusal steering and 16% to 77% of its correctness gain. Adding unlabeled prompts from the tool's region raises refusal to 102% (16 prompts per class suffice) and correctness to 88% to 98% with the full task set, while controls recover at most 1% of the refusal effect and a label-free coverage score tracks recovery (Spearman 0.67 refusal, 0.71 ARC). ([full text](https://arxiv.org/pdf/2611.12675v1))
- `Digest: November 10` relevance and boundary cell (verbatim): INFERRED: it supplies a label-free coverage score that predicts when an internal tool found in one model can be reused in another, which is a decision rule a 9D interpretability study could test rather than a description of one model's features. It establishes behavioural transfer, not shared computation, and leaves features and circuits untested. ([full text](https://arxiv.org/pdf/2611.12675v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A ridge-regression map fit on 5,400 ordinary questions carries 54% of the target's own refusal steering, 77% of its TruthfulQA gain, almost none of its ARC gain (16%, interval includes zero) and a sentiment probe 8 points below the target's own. — General map: refusal 54% [37, 70]; TruthfulQA 77% [69, 85]; ARC 16% [-23, 46]; sentiment accuracy 81.7%, 7.8 points below the native probe's 89.5% (Table 2). (p. 5): "A map fit on ordinary questions carries 54% of refusal steering, 77% of the TruthfulQA gain, almost none of the ARC gain (16%, with an interval that includes zero), and a sentiment probe 8 points below the target’s own."
- Refusal transfer saturates at 16 unlabeled prompts per class: recovery averages 102% over five independent draws, and 97% of the 500 runs recover at least 80%. — 16 harmful and 16 harmless prompts added to the general map: mean refusal recovery 102% (Table 2, General + task: 102% [99, 106]); 97% of 500 runs at least 80%, weakest run 44%. (p. 6): "Refusal saturates at the first step: with 16 harmful and 16 harmless prompts, recovery averages 102% over five independent draws,"
- Transfer is specific: random directions and random source directions carried through the general map recover at most 1% of refusal under addition and 4% under ablation, leave sentiment within 3 points of chance, and rank answers below the zero-shot reference. — Controls in Table 2: refusal addition 0% [0, 1] mapped random and 1% [-1, 1] random; ablation 2% and -1%; ARC -149% and -150%; TruthfulQA -3% and -6%; sentiment 47.5 and 52.2 against 50% chance. (p. 5): "Transfer is specific: random directions, and random source directions carried through the general map, recover at most 1% of refusal under addition and 4% under ablation, leave the sentiment probe within 3 points of chance, and rank answers below the zero-shot reference."
- The label-free coverage score c tracks recovery across pairs, maps and seeds. — Spearman correlation between c and recovery: 0.67 refusal, 0.71 ARC, 0.68 TruthfulQA, 0.45 sentiment probe. (p. 7): "Across every pair, map, and seed, c correlates with recovery at Spearman ρ = 0.67 for refusal,
0.71 for ARC, 0.68 for TruthfulQA, and 0.45 for the sentiment probe."
- Carried read-out tools outperform tools built in the target from the same unlabeled prompts. — At 200 prompts: ARC carried 88% [68, 101] vs -14% [-132, 67] for the target's label-free principal component (109% with labels); TruthfulQA carried 98% [97, 100] vs 86% [76, 93]; sentiment carried +0.8 points vs -22.3 for the principal component (Table 3). (p. 8): "Without labels, the target’s principal component fails on ARC, reaches 86% on TruthfulQA, and leaves the sentiment probe 22 points below the native one, while the carried tools recover 88% and 98% and match the native probe."

- Boundary (search pipeline): INFERRED: it does not establish that a carried direction implements the same computation, only that it reproduces the behavioural effect, and it does not test sparse-autoencoder features, circuits or nonlinear tools. It also does not show a deployment benefit: white-box access is required, and for refusal the target can rebuild the direction from the same prompts.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.12675v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.12675
- Versioned PDF: https://arxiv.org/pdf/2611.12675v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12675 (captured bytes SHA-256 `66266bd5481ecbcc4e21e8b5922f399f1efdb276f57b496d98a628763955a00d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 353

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

