---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F7DBFA01F972103A
title: "What Must Replay Preserve? Separating Correctable Bias from Class Correspondence"
authors: ["BoRen Deng", "Xiangyue Ma", "Chenglong Li", "Xiaoting Du"]
year: 2026
doi: "10.48550/arxiv.2610.07077"
doi_type: arxiv-repository-doi
arxiv: "2610.07077v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07077"
latest_url: "https://arxiv.org/abs/2610.07077"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Memory writing, consolidation, and support validity"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f"
datacite_json_sha256: "885d101df1c6bf0c2f17ee990cfe51e44594548d64fbdf82f7eedc6a2241f762"
arxiv_abs_html_sha256: "c1ab0f75d55d143deeda477df871a7865345813566724a5b7937e3b3ba1b47c3"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# What Must Replay Preserve? Separating Correctable Bias from Class Correspondence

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

- `Digest: October 7`; ledger line 325; section: Memory writing, consolidation, and support validity; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **What Must Replay Preserve? Separating Correctable Bias from Class Correspondence** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): With CIFAR-100 DER++, deleting the matching penalty of later-learned classes costs 15.2 pp (Full 37.6% versus Delete N 22.5%) while fixed constants a = −2 and a = −4 replace their stored scores within ±1 pp, and a task-level offset cuts the deletion cost from 14.9 to 1.8 pp. Value-preserving reassignment of known-class scores costs 4.7 pp (95% CI [4.2, 5.2]) and remains 4.0 pp after the offset, so the larger as-trained cost becomes the smaller corrected one. ([full text](https://arxiv.org/pdf/2610.07077v1))
- `Digest: October 7` relevance and boundary cell (verbatim): It shows how to separate a correctable task-bias component of a replay-matching cost from a persistent class-correspondence component, a template for testing what 9D's stored-content replay must preserve and for reporting memory effects before and after correction. It is not a robot or energy-based memory result, and its equivalence margin sits below seed-to-seed SD, so it bounds only differences of that size. ([full text](https://arxiv.org/pdf/2610.07077v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Reports that deleting the matching penalty on later-learned classes is costly while its stored values are not needed. — 15.2 pp cost (37.6 vs 22.5 accuracy); Record mean recovers 14.8 of the 15.2 pp (p. 6): "Deletion lowers accuracy in
every seed, whereas Full exceeds Record mean by only 0.33 pp (90% CI [0.01, 0.64]), meeting the
equivalence criterion; Record mean recovers 14.8 of the 15.2 pp."
- Reports that a task-level offset repairs most of the deletion cost but little of the class-reassignment cost. — deletion 14.9 to 1.8 pp; reassignment 4.3 to 4.0 pp (p. 8): "Deleting N matching costs 14.9 pp as trained and 1.8 pp after the offset
(95% CI [0.7, 2.8]), whereas reassigning H costs 4.3 pp as trained and 4.0 pp after it ([3.5, 4.5];
Figure 4a)."
- Finds that preserving the stored values is not enough for classes known at storage. — 4.7 pp (95% CI [4.2, 5.2]); positive in all 20 seeds (p. 7): "Keeping every
value and only reassigning them within task blocks costs 4.7 pp (95% CI [4.2, 5.2]; positive in all 20
seeds), although the gold score, each block’s values, and each task’s target probability are preserved."
- Reports that after the offset, ER-ACE's advantage over ER nearly vanishes while logit-replay methods keep their gain. — ER-ACE 12.8 to 0.3 pp; DER 4.8 and DER++ 5.7 pp retained (p. 9): "the
offset reduces the advantage of ER-ACE, which uses its standard cosine classifier, over ER from 12.8
to 0.3 pp, within the equivalence margin. DER and DER++ retain 4.8 and 5.7 pp"
- Reports that the deletion cost recurs across objectives, datasets, memory sizes and backbones. — DER 23.7; TinyImageNet 8.4; memory 200/2,000 9.1/11.7; ResNet-32 6.3 (p. 6): "The deletion cost recurs under DER
(23.7 pp), on TinyImageNet (8.4), at memories of 200 and 2,000 (9.1 and 11.7), and on ResNet-32
(6.3)."
- Reports that a refreshed later-class target (X-DER) is not replaceable by its mean. — Full-Flat +6.36 pp; Flat-None −0.31 pp (p. 23): "Equivalence fails: Full exceeds Flat by 6.36 pp, close to the 6.05 pp by which it exceeds None,
and Flat does not differ detectably from not rewriting"

- Boundary (search pipeline): Establishes the decomposition only in the tested fixed-head, offline, image-classification setting with a known task share for the offset; the constant-reference equivalence holds for unrefreshed later-class scores, not for X-DER's refreshed scores. It does not establish any training method's advantage, does not extend to expandable-head or task-free incremental settings, and its distillation counterpart depends on the class partition in the text check.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.07077v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.07077
- Versioned PDF: https://arxiv.org/pdf/2610.07077v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-03.xml` (SHA-256 `cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07077 (captured bytes SHA-256 `885d101df1c6bf0c2f17ee990cfe51e44594548d64fbdf82f7eedc6a2241f762`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 325

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

