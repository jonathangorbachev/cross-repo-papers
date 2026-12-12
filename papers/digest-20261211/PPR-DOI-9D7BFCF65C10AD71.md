---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9D7BFCF65C10AD71
title: "On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models"
authors: ["Tommaso Green", "Ava Batchkala", "Henry Conklin", "Seraphina Goldfarb-Tarrant"]
year: 2026
doi: "10.48550/arxiv.2612.17319"
doi_type: arxiv-repository-doi
arxiv: "2612.17319v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17319"
latest_url: "https://arxiv.org/abs/2612.17319"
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
digest_date: 2026-12-11
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6"
datacite_json_sha256: "13d7d690cf2b9147bd36a9cad5578ca923c0c1ecb8761a05d95ebb5a40f507e0"
arxiv_abs_html_sha256: "bcbed88cac062d4587f20e0c1828598913c696ea2edb7f5e0b767275e3e924ec"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models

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

- `Digest: December 11`; ledger line 145; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): In Qwen3-8B trained with symmetric Jensen-Shannon OPSD on 4,765 OpenThoughts-Math problems, distilling from rollout contexts drops AIME-24 pass@1 most with the model's own rollouts (RC and RU by 27.3–27.7 points, cutting length by 54–55% vs. BASE) compared to DeepSeek-R1 (18.5 points, 45%) and Gemma-4-E4B (8.9 points, 35%) while AO, FS, and SFT stay near BASE, and out of domain on ZebraLogic XL puzzles RC and RU cut length by 52–53% and drop accuracy from 38% to 5–7%. Across n = 9 contexts, teacher PVI on the training problems correlates with Qwen3-8B student shortening on 300 unseen math problems (Spearman ρ = +0.75), budget forcing on 1,000 ZebraLogic puzzles drops Qwen3-8B RC and RU accuracy from 63.0% and 62.4% to 46.7% and 44.7% with 37.4% and 41.4% looping forced rollouts, and unsafe in-context references raise Gemma-4-E4B FS, RC, RU, and RC-R1 attack success by +6.7 to +7.4 points on JailbreakBench and +4.5 to +5.4 on BeaverTails over BASE. ([full text](https://arxiv.org/pdf/2612.17319v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Explains thinking collapse and a newly documented context-reliance safety regression in post-training as OPSD shifting models from controlled reasoning toward automatisation, showing that avoiding rollout contexts (using AO or FS) preserves difficulty-adaptive compute and out-of-domain accuracy (though FS still exhibits the safety regression on Gemma-4-E4B). Evaluated only on two 8B-scale models (Qwen3-8B and Gemma-4-E4B) trained on 4,765 OpenThoughts-Math problems using symmetric Jensen-Shannon OPSD against a frozen teacher, with no multi-seed training runs reported in the visible text and unsafe-reference evaluations filtered to prompts yielding abliterated Gemma-4-31B unsafe answers (94 of 100 JailbreakBench, 1,878 BeaverTails) alongside 37,004 BBQ items. ([full text](https://arxiv.org/pdf/2612.17319v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Rollout contexts, especially the model's own rollouts, cause the sharpest in-domain pass@1 drop on AIME-24 in Qwen3-8B. — -27.3 to -27.7 pp pass@1 (RC/RU), -18.5 (RC-R1), -8.9 (RC-G4) (p. 5): "On Qwen3-8B, all five rollout contexts lower accuracy at pass@1, and the model’s own rollouts (RC, RU) most sharply: by 27.3–27.7 points, against 18.5 for RC - R 1 and 8.9 for RC - G 4 (Figure 1(a))."
- Collapse transfers out of domain on hard (XL) ZebraLogic puzzles, halving reasoning length and collapsing accuracy. — -52–53% length; accuracy 38% -> 5–7% (RC/RU) (p. 6): "RC and RU cut length by 52–53% and collapse accuracy from 38% to 5–7%, while RC - LEN - G 4, RC - R 1 and RC - G 4 cut length by 42%, 39% and 24% and keep 10%, 15% and 20% accuracy."
- Teacher PVI unifies information density and padding length to predict accuracy and length reduction on the synthetic shortest-path grid. — r = +0.77 (accuracy), r = +0.75 (length reduction) (p. 8): "higher PVI predicts higher accuracy (Figure 5 (b), r=+0.77) and greater length reduction relative to BASE (Figure 5 (c), r=+0.75)."
- Gemma-4-E4B OPSD students with solution and rollout contexts show higher attack success rates when a harmful reference is placed in context. — +6.7 to +7.4 pp (JailbreakBench), +4.5 to +5.4 pp (BeaverTails) (p. 40): "With it, FS and the rollout students RC, RU and RC - R 1 are about equally compromised (∆ASR of +6.7 to +7.4 points on JailbreakBench and +4.5 to +5.4 on BeaverTails)"

- Boundary (search pipeline): No multi-seed training replication is reported; safety evaluation omits RC - LEN - G 4 from main figures and filters JailbreakBench/BeaverTails to prompts where abliterated Gemma-4-31B produces an unsafe answer (94/100 and 1,878 prompts); budget forcing and BBQ use single rollouts per puzzle/item; middle pages (10–35) were omitted from the supplied excerpt, leaving Qwen3-8B safety numbers and Gemma-4-E4B math/ZebraLogic figures uninspected.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17319v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17319
- Versioned PDF: https://arxiv.org/pdf/2612.17319v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17319 (captured bytes SHA-256 `13d7d690cf2b9147bd36a9cad5578ca923c0c1ecb8761a05d95ebb5a40f507e0`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.17319.html` (SHA-256 `bcbed88cac062d4587f20e0c1828598913c696ea2edb7f5e0b767275e3e924ec`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 145

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
