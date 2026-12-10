---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DFF9DE4002D815D5
title: "What Does Cross-Source On-Policy Distillation Transfer?"
authors: ["Cen Lu", "Yifei Song", "Andrea Cavallaro"]
year: 2026
doi: "10.48550/arxiv.2612.06556"
doi_type: arxiv-repository-doi
arxiv: "2612.06556v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06556"
latest_url: "https://arxiv.org/abs/2612.06556"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "34aa7bc58a2ef74f99285d33313a580587fb32d65f850bf803b2fec2b2ea7537"
arxiv_abs_html_sha256: "da1f655d33d010cb164c83bb92b973a6f8edd696dc73b7c94f64234db9d24bb3"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# What Does Cross-Source On-Policy Distillation Transfer?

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

- `Digest: December 7`; ledger line 190; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **What Does Cross-Source On-Policy Distillation Transfer?** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Across 300-step, two-seed on-policy distillation runs on Qwen3 (Qwen3-8B to Qwen3-1.7B-Base) and Gemma 3 (Gemma-3-12B-it to Gemma-3-4B-pt), math, code, and chat prompt sources all improve cross-domain benchmarks (e.g., in Gemma 3, chat raises HumanEval by 22.8 points vs. 23.6 for code and 4.2 for math) while diverging on context-use and formatting behaviors, with in-domain prompts leading mainly where the student–teacher gap is large (13.7 ± 1.1 over code and 16.1 ± 1.2 over chat on Gemma 3 MATH500 vs. 3.4 ± 0.9 and 2.1 ± 0.9 on Qwen3). In Qwen3, source parameter updates have cosine similarities below 0.22 and combine approximately additively, while mean-ablating three copy heads in the cold start reduces error-inheritance probability from 54% to 5% and inheritance harm by 8.6 ± 1.8 points without improving MATH500 (−0.8 ± 1.0 points), and ablating the same heads in the first-seed mathematics student leaves it 4.6 ± 1.2 points above the unedited cold start. ([full text](https://arxiv.org/pdf/2612.06556v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Crucial for post-training recipe design and mechanistic interpretability because it shows prompt-source selection independently steers safety/context behaviors (such as distractor mention and format compliance) even when benchmark gains match, and that shared behavioral gains like reduced error inheritance can be causally dissociated from mathematical capability. Sharp boundary: main runs cover only two small base models after a No Robots cold start, one teacher per family, one prompt pool per domain with unmatched token counts and system prompts, 300-step/2-seed training, and Qwen3-only mechanistic/weight-space analyses (where copy-head ablation uses seed 1, evaluates synthetic chains in-sample, and degrades unquoted chain accuracy in the mathematics student by 6.1 ± 1.4 points). ([full text](https://arxiv.org/pdf/2612.06556v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Chat prompts achieve nearly the same HumanEval code gain as code prompts in Gemma 3 while math adds much less. — +22.8 (chat) vs. +23.6 (code) vs. +4.2 (math) points on Gemma 3 HumanEval (p. 5): "In Gemma 3, chat raises HumanEval by 22.8 points and nearly matches code at 23.6, while mathematics adds only 4.2."
- In-domain math advantage is large on Gemma 3 where the cold-start student lags the teacher by 68 points. — 13.7 ± 1.1 over code and 16.1 ± 1.2 over chat on MATH500 (p. 6): "Gemma 3 has gaps of 68 and 65 points. Mathematics leads code by 13.7 ± 1.1 and chat by 16.1 ± 1.2 points on MATH500, and code leads mathematics by 19.4±2.0 points on HumanEval but chat by only 0.8 ± 2.4."
- Ablating the three copy heads in the Qwen3 cold start sharply lowers error inheritance without improving MATH500 accuracy. — 54% to 5% inheritance probability; −8.6 ± 1.8 inheritance harm; −0.8 ± 1.0 MATH500 accuracy (p. 7): "Ablating the three selected copy heads in the Qwen3 cold start reduces inheritance probability from 54% to 5% (Figure 7). On generated answers, inheritance harm falls by 8.6 ± 1.8 points, while MATH500 accuracy changes by −0.8 ± 1.0 points (Table 3)."
- The mathematics-trained student retains its MATH500 gain over the unedited cold start after copy-head ablation. — 4.6 ± 1.2 points MATH500 gain preserved (p. 8): "For the mathematics-trained student, this preserves a gain of 4.6 ± 1.2 points over the unedited cold start."

- Boundary (search pipeline): Weight-combination and head-intervention studies are restricted to Qwen3 and primarily use seed 1; copy-head ablation metrics on the 200 synthetic chains are evaluated on the same chains used to select the heads (not out-of-sample) and incur side effects such as a 6.1 ± 1.4 point drop on unquoted synthetic chains for the math student; the copy-direction reset at layer 20 explains only 9–11% of the training-induced drop in inheritance probability.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06556v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06556
- Versioned PDF: https://arxiv.org/pdf/2612.06556v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06556 (captured bytes SHA-256 `34aa7bc58a2ef74f99285d33313a580587fb32d65f850bf803b2fec2b2ea7537`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06556.html` (SHA-256 `da1f655d33d010cb164c83bb92b973a6f8edd696dc73b7c94f64234db9d24bb3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 190

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
