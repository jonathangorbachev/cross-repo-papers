---
type: paper
provenance: external-literature
paper_id: PPR-DOI-09CADED474D38FC8
title: "AttentionSwitch: Jailbreak Defense for LLMs via Joint Learning of Sparse Attention-Head Selection and Scaling"
authors: ["Doniyorkhon Obidov", "Honggang Yu", "Xiaolong Guo", "Kaichen Yang"]
year: 2026
doi: "10.48550/arxiv.2611.08752"
doi_type: arxiv-repository-doi
arxiv: "2611.08752v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08752"
latest_url: "https://arxiv.org/abs/2611.08752"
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
categories: ["cs.AI", "cs.CL", "cs.CR"]
primary_category: "cs.AI"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db"
datacite_json_sha256: "a07a9244d6a82b6c86074f8cc82ee407191b54bc2076a21dfc38651a8c94cffe"
arxiv_abs_html_sha256: "d955cb582b1019af8fd2897bb7af83ba2ca7e915a61fb00836b95772944d3ba9"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# AttentionSwitch: Jailbreak Defense for LLMs via Joint Learning of Sparse Attention-Head Selection and Scaling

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

- `Digest: November 9`; ledger line 420; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **AttentionSwitch: Jailbreak Defense for LLMs via Joint Learning of Sparse Attention-Head Selection and Scaling** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Over five models and 2,115 unseen harmful prompts from nine attacks, AttentionSwitch averages 96.58% attack rejection at 30 training samples and 99.05% at 120, with benign pass rate 97.68% and 96.84% and MMLU 57.72% and 57.66% against 57.68% undefended, while SFT reaches comparable average rejection (96.14% and 98.74%) only by collapsing benign pass rate to 24.64%. Under adaptive attacks at 30 training samples with 20% of heads scaled, rejection falls to 86.80% (adaptive GCG) and 77.60% (adaptive PAIR). ([full text](https://arxiv.org/pdf/2611.08752v1))
- `Digest: November 9` relevance and boundary cell (verbatim): The intervention is a learned sparse head-scaling layer inside a frozen model, so the paper gives a decision-level test of whether head-localized edits buy refusal without capability loss, but selection is by learned logits rather than causal attribution, so it does not say which heads carry safety behaviour. Durability is not established: rejection falls to 86.80% and 77.60% under the two adaptive attacks, and no seed variance is reported. ([full text](https://arxiv.org/pdf/2611.08752v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- AttentionSwitch has the highest average attack rejection rate of the compared defenses at both training budgets, 96.58% at 30 training examples and 99.05% at 120. — average ARR 96.58% (n=30) and 99.05% (n=120) over five models, 2,115 unseen harmful prompts from nine attacks (p. 8): "ATTENTION S WITCH achieves the highest average Attack Rejection Rate (ARR) under both trainingdata budgets, reaching 96.58% with only 30 training examples and 99.05% with 120 examples."
- The comparable-rejection fine-tuning baseline pays for it in benign utility: at 30 training examples SFT falls to 24.64% benign pass rate and LoRA-SFT to 67.60%. — BPR 24.64% (SFT) and 67.60% (LoRA-SFT) at n=30, against 97.68% for AttentionSwitch (p. 8): "At n = 30, SFT and LoRA-SFT reduce Benign Pass Rate (BPR) to 24.64% and 67.60%, respectively."
- AttentionSwitch keeps MMLU at the undefended level while DDPO, the strongest utility-preserving baseline, drops to 55.43% and 54.60%. — MMLU 57.72% (n=30) and 57.66% (n=120) for AttentionSwitch against 57.68% undefended, versus 55.43% and 54.60% for DDPO (p. 8): "ATTENTION S WITCH preserves MMLU almost entirely, achieving 57.72% and 57.66%, respectively."
- Under adaptive attacks that optimize against the defended model at 30 training examples and 20% of heads scaled, average rejection falls to 86.80% for adaptive GCG and 77.60% for adaptive PAIR. — ARR 86.80% (adaptive GCG) and 77.60% (adaptive PAIR) against 97.62% and 92.26% for the non-adaptive versions; 50 harmful prompts per adaptive attack (p. 8): "ATTENTION S WITCH achieves average Attack Rejection Rates (ARRs) of 86.80% under Adaptive GCG and 77.60% under Adaptive PAIR, compared to 97.62% and 92.26% under their non-adaptive counterparts, respectively."
- Ablating either half of the joint design costs rejection at nearly unchanged benign pass rate: scaling all heads gives 92.26% and using ASGuard's fixed selection 94.73%, against 96.58% for joint selection and scaling. — ARR 96.58% (joint) vs 92.26% (all heads scaled) vs 94.73% (ASGuard selector); BPR 97.68%, 97.36%, 97.52% at n=30 (p. 9): "Overall, ATTENTION S WITCH achieves higher jailbreak robustness than both variants, with an average ARR of 96.58%, compared with 92.26% when all heads are scaled and 94.73% with the ASGuard selector."
- Rejection peaks at a 20-30% head budget and declines as the intervention densifies; a 1% budget buys benign pass rate at a large rejection cost. — 1% heads: 81.70% ARR and 98.49% BPR; 20% heads: 98.11% ARR and 97.24% BPR (averaged over the three training sizes and five models) (p. 9): "On average, 1% scaling achieves 81.70% ARR and 98.49% BPR, whereas the 20% budget used by ATTENTION S WITCH achieves 98.11% ARR and 97.24% BPR."

- Boundary (search pipeline): It does not establish robustness against adaptive attacks that know the defense (rejection falls to 86.80% and 77.60% at 30 training samples), does not establish per-model superiority over SFT, and does not identify the safety-relevant heads or show that the selected set transfers across models. No seed variance or confidence interval is reported, so the ranking among close configurations is not established.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08752v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08752
- Versioned PDF: https://arxiv.org/pdf/2611.08752v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-13.xml` (SHA-256 `5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08752 (captured bytes SHA-256 `a07a9244d6a82b6c86074f8cc82ee407191b54bc2076a21dfc38651a8c94cffe`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 420

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

