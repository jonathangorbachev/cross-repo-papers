---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E3BA497403AC9EB5
title: "Recovery, Transfer and Forgetting with On-Policy Distillation"
authors: ["Ashutosh Adhikari", "Florian Strub", "Tom Hosking"]
year: 2026
doi: "10.48550/arxiv.2612.13544"
doi_type: arxiv-repository-doi
arxiv: "2612.13544v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13544"
latest_url: "https://arxiv.org/abs/2612.13544"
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
digest_date: 2026-12-09
digest_section: "Post-training"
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
datacite_json_sha256: "8c47b0643f56261cc8d39c107e17e9fd7c7651099727a7c4ba6c525e39436826"
arxiv_abs_html_sha256: "1446fb2a5b241ee74137d4dfc568395f7b402833ede6f737f5f085699ef4aff7"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Recovery, Transfer and Forgetting with On-Policy Distillation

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

- `Digest: December 9`; ledger line 179; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Recovery, Transfer and Forgetting with On-Policy Distillation** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across Qwen3-30B and NMC-Base (30B-parameter MoE models) and three domains (Agentic, STEM, MT), students distilled via OPD on one domain of a pairwise RL expert recover 97% (95% CI [84, 110], p = .40 vs. experts) of the experts' gain, transfer 55% ([32, 80], p < .001 vs. initialization) on the unseen secondary domain (outperforming non-expert matched-prompt controls in 13 of 14 pairs by 39 points, p = .029 for Qwen3-30B, p = .005 for NMC-Base), and show no systematic forgetting on held-out domains (18%, [3, 36], p = .96 vs. initialization) or on NMC-Base TruthfulQA (+0.7 points across steps 25–300, 95% CI [−0.2, 1.6], p = .91). Over 400 OPD steps (3–4 billion tokens), recovery plateaus within 100 steps (+2.7% per token doubling, p = .21), transfer increases (+5.6% per doubling, p = 0.010), and forgetting does not worsen (r = 0.13, p = .31; +4.6% per doubling, p = .013), while separate 25–100 step data-mix runs show ~3K in-domain prompts yield 93–98% recovery. ([full text](https://arxiv.org/pdf/2612.13544v1))
- `Digest: December 9` relevance and boundary cell (verbatim): This matters for multi-domain post-training consolidation because it quantifies that ~3K prompts suffice for near-complete in-domain recovery without catastrophic forgetting, while showing that reverse-KL OPD silently transfers roughly half of a teacher's off-domain capabilities—including potential unwanted biases—absent explicit prompts. Key boundaries: token-scaling trends are observed only up to 3–4 billion tokens (400 steps) where domain independence is imperfect (18% held-out shift and 30% zero-prompt recovery), main controlled runs share identical 30B MoE student-teacher initializations using proprietary data and NMC-Base, TruthfulQA forgetting is measured only on NMC-Base, and detailed cross-size, SFT-teacher, and multi-teacher results referenced in the abstract are omitted from the visible excerpt. ([full text](https://arxiv.org/pdf/2612.13544v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- In-domain expert gain recovery across all 3 domains and both 30B MoE models — 97% (95% CI [84, 110], p = .40) (p. 5): "We find that students recover 97% of the experts’ gain (95% CI [84, 110]) across all the 3 domains and both the models, and we find the students to not be significantly worse than the experts (p = .40)."
- Partial transfer of teacher's unseen secondary domain expertise without in-domain prompts — 55% (95% CI [32, 80], p < .001 vs init, p = .004 vs experts) (p. 5): "We find that on average, students gain 55% of the experts’ gain ([32, 80]) on the teacher’s other domain, which they were not distilled on."
- Matched-prompt control showing transfer comes from teacher expertise rather than distillation prompts — 13/14 matched pairs, +39 points mean (p = .029 Qwen3-30B, p = .005 NMC-Base) (p. 6): "the teacher with the expertise (treatment) transfers more in 13 of 14 matched pairs, by 39 points on average for both models (one-sided paired t-test, p = .029 for Qwen3-30B and p = .005 for NMC-Base)."
- Absence of systematic forgetting on held-out domains outside teacher and distillation coverage — 18% (95% CI [3, 36], p = .96 vs init) (p. 6): "For domains that the teachers are not an expert in, we find the students do not face any significant forgetting after; the mean normalised performance is 18% ([3, 36]), and the student is not significantly worse than its initialization (p = .96) on average."

- Boundary (search pipeline): TruthfulQA forgetting evaluation was run only on NMC-Base; main experiments rely on proprietary training data and proprietary NMC-Base/AgentQA benchmarks; positive shift on held-out domain (18%) and 30% recovery with 0 in-domain prompts indicate domains are not fully orthogonal; detailed results for multi-teacher, SFT-teacher, and 30B-to-4B cross-size runs referenced in the outline/abstract are omitted from the visible excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.13544v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.13544
- Versioned PDF: https://arxiv.org/pdf/2612.13544v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-03.xml` (SHA-256 `a01485702054abf5d29a6d0ff05f4d4bdce145a0eef211ea1547e49414067ba3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13544 (captured bytes SHA-256 `8c47b0643f56261cc8d39c107e17e9fd7c7651099727a7c4ba6c525e39436826`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.13544.html` (SHA-256 `1446fb2a5b241ee74137d4dfc568395f7b402833ede6f737f5f085699ef4aff7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 179

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
