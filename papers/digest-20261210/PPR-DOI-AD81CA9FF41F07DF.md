---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AD81CA9FF41F07DF
title: "Label-Free Consistency Correction for Weak-to-Strong Generalization"
authors: ["Qi He", "Heng Huang"]
year: 2026
doi: "10.48550/arxiv.2612.14482"
doi_type: arxiv-repository-doi
arxiv: "2612.14482v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14482"
latest_url: "https://arxiv.org/abs/2612.14482"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "4e74f4c11fccec2a9bffd475e29a1ca06ac23c6831f8e08d8fc1d37ace28d80c"
arxiv_abs_html_sha256: "78fbf6e0d2654282473c8d12734147b75f58965425c5aa67f38bd1c522a1167f"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Label-Free Consistency Correction for Weak-to-Strong Generalization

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

- `Digest: December 10`; ledger line 189; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Label-Free Consistency Correction for Weak-to-Strong Generalization** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): On 20-seed synthetic graph signals at β = 0.1, the minimax resolvent reduces population risk by 0.684 ± 0.046 versus 0.245 ± 0.024 for Markov k = 8 and −2.194 ± 0.613 for hard projection, while simulated-noise VAC selection at N = 512 (averaged over β > 0) reduces invalid-control selection from 0.315 to 0.000. On ten-seed CIFAR-10, every Table 2 certificate is positive (Teacher A flip β = 0 certified 0.0054 ± 0.0006 vs. realized 0.0071 ± 0.0006, and Table 6 DINOv2 ℓ = 5 audited-budget resolvent certified 0.0016 ± 0.0012 vs. realized 0.0181 ± 0.0108, giving identity in two seeds where VAC selects ℓ = 10), whereas on ARC rephrasing and Global-MMLU translations VAC avoids full-averaging's 2.8-point English drop on Global-MMLU without clear student accuracy gains over full averaging (+0.11 points, [−0.05, 0.28] on ARC) or Raw W2S (−0.3 points on Global-MMLU). ([full text](https://arxiv.org/pdf/2612.14482v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Matters for scalable-oversight and post-training distillation pipelines by turning predeclared semantic constraints into label-free lower bounds and a minimax resolvent filter that suppresses invalid transformations when raw inconsistency fails. Sharp boundary: CIFAR-10 experiments certify weak labels only without training students and rely on about 900 gold audit labels per seed plus a stronger DINOv2 feature extractor, while across all three approximately valid LLM studies (ARC rephrasing, Global-MMLU translations, AG News graphs) VAC remained safe by abstaining or smoothing conservatively yet showed neither clear student gains nor the predicted advantage of partial over full averaging. ([full text](https://arxiv.org/pdf/2612.14482v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Hard projection increases risk under approximate validity while conservative VAC scoring suppresses invalid selection under simulated noise — β = 0.1: Hard proj. −2.194 ± 0.613 vs. Resolvent 0.684 ± 0.046; N = 512 invalid freq 0.000 vs. 0.315 (p. 9): "hard projection becomes unsafe under approximate validity because it removes genuine target variation; and, under simulated estimation noise, one-sided conservative scoring sharply reduces selection of the invalid control."
- VAC achieves positive certified weak-label gains across all ten CIFAR-10 seeds with audited bounds holding in 10/10 selected-graph and 9/10 joint runs — 10/10 seeds positive; Teacher A flip certified 0.0054 ± 0.0006 vs. realized 0.0071 ± 0.0006 (p. 9): "Every certificate in Table 2 is positive in all ten seeds and lies below the realized gain measured with gold labels; the selected graph’s audited bound holds in every seed, and the joint audit in nine of ten."
- Audit slack inflates the DINOv2 ℓ = 5 budget by ~40% (0.176 vs. 0.123), weakening both certified and realized resolvent gains — Audited 0.0181 ± 0.0108 (cert 0.0016 ± 0.0012) vs. true-budget 0.0548 ± 0.0058 (cert 0.0135 ± 0.0022) (p. 26): "the realized gain rises from 0.018 to 0.055 and the certificate from 0.002 to 0.014. Even at the true budget, the certificate is about a quarter of the realized gain, reflecting the least-favorable target in the validity class."
- On ARC rephrasing (Qwen3-4B student), VAC matches full-averaging accuracy while lowering Brier score — Accuracy 0.913 ± 0.001 vs. 0.912 ± 0.002 (+0.11 pts); Brier −0.004 (p. 27): "Students trained with full averaging over the rewrites reach 0.912 ± 0.002 accuracy, against 0.913 ± 0.001 for VAC (difference +0.11 points, [−0.05, 0.28]), and VAC’s Brier is lower by 0.004 ([0.002, 0.006])."

- Boundary (search pipeline): Main-text ARC tables (Tables 3–5) and full CIFAR-10 graph rows in Table 2 are omitted in the provided text excerpt; CIFAR-10 uses exact finite-pool computation rather than an independent scoring split and does not test student transfer; approximate-validity LM experiments show that worst-case Laplacian bounds are overly conservative for practical student improvements over raw W2S or full averaging; and AG News pilot was not advanced to the pre-registered run because zero-shot teacher errors covaried with true labels along text-similarity graphs.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14482v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14482
- Versioned PDF: https://arxiv.org/pdf/2612.14482v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14482 (captured bytes SHA-256 `4e74f4c11fccec2a9bffd475e29a1ca06ac23c6831f8e08d8fc1d37ace28d80c`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14482.html` (SHA-256 `78fbf6e0d2654282473c8d12734147b75f58965425c5aa67f38bd1c522a1167f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 189

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
