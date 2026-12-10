---
type: paper
provenance: external-literature
paper_id: PPR-DOI-667ABEA3E7B41712
title: "Scaling Looped Language Models: Regularization and Efficiency in Depth"
authors: ["Boyi Zeng", "Jianyu Wei", "Bo Yang", "Zekang Li", "Shijie Cao", "Zhouhan Lin", "Fuli Luo"]
year: 2026
doi: "10.48550/arxiv.2612.13385"
doi_type: arxiv-repository-doi
arxiv: "2612.13385v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13385"
latest_url: "https://arxiv.org/abs/2612.13385"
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
digest_date: 2026-12-09
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "a01485702054abf5d29a6d0ff05f4d4bdce145a0eef211ea1547e49414067ba3"
datacite_json_sha256: "f8d5f9cdea4e422cb1d25d0593a03501cdb9c05f220b0dd69b1a4ecaeeed0b00"
arxiv_abs_html_sha256: "24082a9f89ad28bd091a14540ce77b346bf6a65e1339b5833a569577f198442a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Scaling Looped Language Models: Regularization and Efficiency in Depth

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

- `Digest: December 9`; ledger line 158; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Scaling Looped Language Models: Regularization and Efficiency in Depth** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): The authors report that adding an expert-tied second pass over a 22-layer block (0.74% added parameters) in a 700B-parameter HySparse2 MoE fine-tuned for 87B tokens on repeated agentic trajectories yields a validation loss of 0.571 and held-out loss of 1.699 versus 0.643 and 1.756 for the vanilla model and 0.573 and 1.702 for depth upcycling (38% added parameters), while matching upcycling on DeepSWE (44.0% vs. 45.1%), AutomationBench (44.3% vs. 44.8%), and an internal benchmark (49.7% vs. 47.2%) and cutting generated tokens per rollout by 11% to 36% relative to vanilla. They further find that weight sharing drives self-regularization under repetition: in the 700B run the loop ends with a 0.014 higher training loss than vanilla yet an 11% lower validation loss, and in 162B tokens of continued pretraining of a 24.1B-parameter 12-layer MoE (85% data repeated 6.9 times), the expert-tied loop ends 0.060 below vanilla in repeated-source validation loss while depth upcycling overfits to 0.020 above vanilla. ([full text](https://arxiv.org/pdf/2612.13385v1))
- `Digest: December 9` relevance and boundary cell (verbatim): This matters for post-training and continued pretraining on scarce, repeated high-quality data because sharing only MoE experts across block passes captures nearly all depth-upcycling capability gains at one-fiftieth of the parameter cost while suppressing memorization and reducing inference tokens per rollout. Key boundaries: all 69-layer variants are compared against the 47-layer vanilla model at equal training tokens rather than equal training FLOPs or wall-clock time (about 1.7x step time for the model loop), results come from single runs without seed variance, the layer loop stopped early at 67B tokens, the non-repetition SFT control omitted the expert-tied loop and upcycling, and benchmarks rely on FP8 serving, a custom harness, and one internal 200-task suite. ([full text](https://arxiv.org/pdf/2612.13385v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- 700B SFT validation and held-out losses at 87B tokens across loop variants, upcycling, and vanilla — 0.571 val / 1.699 held-out vs. 0.573 / 1.702 (upcycling) and 0.643 / 1.756 (vanilla) (p. 6): "After 87B tokens its validation loss is 0.571, against 0.573 for upcycling, 0.582 for the model loop, and 0.643 for the vanilla model; its held-out loss is 1.699, against 1.702, 1.710, and 1.756."
- 700B SFT agentic benchmark pass rates at 87B tokens comparing expert-tied loop and depth upcycling — 44.0% vs 45.1% (DeepSWE), 44.3% vs 44.8% (AutomationBench), 49.7% vs 47.2% (Internal) (p. 6): "No benchmark separates the loop from upcycling: 44.0% against 45.1% on DeepSWE, 44.3% against 44.8% on AutomationBench, and 49.7% against 47.2% on the internal benchmark."
- Self-regularization gap on repeated SFT trajectories at 87B tokens vs. vanilla model — +0.014 train loss, -0.072 (11%) val loss, -0.057 (3.2%) held-out loss (p. 7): "After 87B tokens the loop’s training loss is 0.014 higher than the vanilla model’s, yet its validation loss is 0.072 (11%) lower and its held-out loss 0.057 (3.2%) lower"
- Token efficiency per rollout across all three agentic benchmarks vs. vanilla model at 87B tokens — 32%, 11%, and 36% fewer generated tokens per rollout (p. 9): "it generates 83K tokens per rollout against 122K on DeepSWE, 7.8K against 8.8K on AutomationBench, and 49K against 77K on the internal benchmark, 32%, 11%, and 36% fewer"

- Boundary (search pipeline): 69-layer models are compared against the 47-layer vanilla model at equal training tokens rather than equal training FLOPs or wall-clock time; single-seed runs without confidence intervals; layer loop stopped early at 67B tokens; non-repetition SFT control (Appendix D) tested only vanilla and model loop; evaluations use FP8 serving, a custom agent harness, and an internal benchmark; expert-tied loop loses to model loop when trained from scratch (1.419 vs. 1.402 repeated-source validation loss).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.13385v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.13385
- Versioned PDF: https://arxiv.org/pdf/2612.13385v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-03.xml` (SHA-256 `a01485702054abf5d29a6d0ff05f4d4bdce145a0eef211ea1547e49414067ba3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13385 (captured bytes SHA-256 `f8d5f9cdea4e422cb1d25d0593a03501cdb9c05f220b0dd69b1a4ecaeeed0b00`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.13385.html` (SHA-256 `24082a9f89ad28bd091a14540ce77b346bf6a65e1339b5833a569577f198442a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 158

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
