---
type: paper
provenance: external-literature
paper_id: PPR-DOI-13AFC9F153A411BD
title: "Storage Is Not Strategy: State-Conditioned Support Control for LLM Unlearning"
authors: ["Tianhao Qian", "Ziming Hong", "Chongyang Gao", "Kezhen Chen", "Lixu Wang"]
year: 2026
doi: "10.48550/arxiv.2609.37858"
doi_type: arxiv-repository-doi
arxiv: "2609.37858v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.37858"
latest_url: "https://arxiv.org/abs/2609.37858"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4"
datacite_json_sha256: "2c317482920b849bce61e3cf50496e5a68383e3a3142196d133462da009cfb92"
arxiv_abs_html_sha256: "e12c26933d6a6a2a33fc1229172cf0e5e7ee731a220d5fe4b7a6c31ca7ea600d"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Storage Is Not Strategy: State-Conditioned Support Control for LLM Unlearning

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

- `Digest: October 7`; ledger line 402; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Storage Is Not Strategy: State-Conditioned Support Control for LLM Unlearning** · P1
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; targeted full text
- `Digest: October 7` finding cell (verbatim): The paper reports that a storage-localization score reaches AUROC 0.98148 (17/18 correct within-pair direction) yet storage identity agrees with the better intervention on only 17/36 targets while LoRA wins 35/36. Relative to Static-IV, DIR-R's primary four-field GradDiff evaluation has mean gain +0.164583 (median +0.002500) with six wins, six ties and no losses, capturing 58.3% of available candidate-set gain at 1.45x versus 16x step-equivalent compute. ([full text](https://arxiv.org/pdf/2609.37858v2))
- `Digest: October 7` relevance and boundary cell (verbatim): Directly informs mechanism-vs-outcome and checkpoint-dependence interests: near-ceiling localization accuracy does not predict intervention benefit, and support value is checkpoint-dependent. Parameter-support unlearning on LLMs with small, field- and objective-sensitive margins limits direct transfer to 9D datapoint-value work. ([full text](https://arxiv.org/pdf/2609.37858v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Storage localization is accurate but does not by itself predict which intervention is better: AUROC 0.98148, residualized AUROC 0.92593, 17/18 correct within-pair direction. — AUROC 0.98148; residualized 0.92593; 17/18 (p. 7): "Without using intervention outcomes, the locator reaches AUROC 0.98148,
residualized AUROC 0.92593, and the correct direction on 17/18 blind pairs."
- In the controlled intervention comparison across 36 NPO targets, LoRA wins 35/36 while storage identity agrees with the better intervention on only 17/36 (47.2%). — 35/36 vs 17/36 (47.2%); LoRA-minus-backbone +0.1905 (p. 7): "Across 36 NPO targets, LoRA wins 35/36, while storage identity agrees with the better intervention on only 17/36 (47.2%)."
- On Natural-TOFU, Intervention Score + DIR-R has positive descriptive margins in 19/20 comparisons, but several are close to zero and the comparison is composed, not paired. — positive in 19/20; several close to zero (p. 7): "Margins are positive in 19/20 comparisons, but several are close to zero."
- On LACUNA, mean terminal utility is higher in all six direct NPO/SimNPO comparisons. — NPO +0.431 to +0.848; SimNPO +0.503 to +0.571 (p. 8): "Our method has higher mean terminal utility and more run-level wins than losses in all
six direct comparisons. NPO margins range from +0.431 to +0.848, and SimNPO margins range
from +0.503 to +0.571."
- DIR-R vs Static-IV on the primary four-field GradDiff evaluation: positive mean and median paired gains with six wins, six ties and no losses. — +0.164583 mean; +0.002500 median; 6/6/0 W/T/L (p. 8): "The primary four-field GradDiff evaluation
has mean gain +0.164583, median paired gain +0.002500, and six wins, six ties, and no losses."
- The preferred subset depends on the unlearning objective: equal-size subsets selected under NPO and SimNPO overlap at Jaccard about 0.143. — Jaccard overlap about 0.143 (p. 2): "equal-size subsets selected
independently under NPO and SimNPO (Zhang et al., 2024; Fan et al., 2025b) have a Jaccard overlap
of about 0.143."

- Boundary (search pipeline): Establishes the localization/intervention separation for parameter-group supports in LLM unlearning, not for datapoint value; does not show global support optimality or uniform dominance over static baselines; the strongest separation evidence comes from one controlled synthetic-fact experiment with 36 targets.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2609.37858v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.37858
- Versioned PDF: https://arxiv.org/pdf/2609.37858v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-01.xml` (SHA-256 `5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.37858 (captured bytes SHA-256 `2c317482920b849bce61e3cf50496e5a68383e3a3142196d133462da009cfb92`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 402

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

