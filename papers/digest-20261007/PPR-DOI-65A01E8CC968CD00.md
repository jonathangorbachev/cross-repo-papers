---
type: paper
provenance: external-literature
paper_id: PPR-DOI-65A01E8CC968CD00
title: "Does a Learned Corrector Beat a Simple Retreat? Evidence from a Frozen VLA"
authors: ["Chenchao Sheng", "Zhuang Jiang", "Liuhaichen Yang", "Ningwei Bai", "Zezhi Tang"]
year: 2026
doi: "10.48550/arxiv.2610.06921"
doi_type: arxiv-repository-doi
arxiv: "2610.06921v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.06921"
latest_url: "https://arxiv.org/abs/2610.06921"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853"
datacite_json_sha256: "bbdb35980cea545bbb6f6a6aa58068f6c546f8738c79fd54d56c614753fac0a8"
arxiv_abs_html_sha256: "96ba13d10fc047d9f679141e7bd9242ed1d22a2346f329b5657204a3fa5a6273"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Does a Learned Corrector Beat a Simple Retreat? Evidence from a Frozen VLA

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

- `Digest: October 7`; ledger line 365; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Does a Learned Corrector Beat a Simple Retreat? Evidence from a Frozen VLA** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): The paper reports that across 3,888 paired episodes the pipeline raises success only on beat_block_hammer (+13.5 pp, 95% interval [+9.4, +17.7]) with no detectable gain on the other three tasks, while 63.5% of failed base episodes succeed under intervention against 43.2% on a same-seed re-run. A one-parameter timer with a scripted retreat matches the full pipeline on the endpoint (+0.7 pp and +1.7 pp differences, 90% intervals inside the ±5 pp band), whereas pausing and a constant action do not. ([full text](https://arxiv.org/pdf/2610.06921v1))
- `Digest: October 7` relevance and boundary cell (verbatim): A reusable evaluation template for interventions on frozen VLAs: most of the naive rescue rate was the base policy's own variability, and a scripted retreat matched the learned pipeline. One simulator, one policy, three null tasks and inconsistent equivalence verdicts limit generalization. ([full text](https://arxiv.org/pdf/2610.06921v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The full pipeline raises success on beat_block_hammer only; the other three tasks show no detectable effect at the deployed weight. — +13.5 pp [9.4, 17.7]; 972 pairs per task (p. 6): "On 972 pairs per task the pipeline changes success by +13.5 pp on bbh and is indistinguishable
from zero on qr, a2b and a2br, alone or pooled (Table 1, Fig. 2a)."
- Most nominal rescues reflect base-policy variability: 63.5% of failed base episodes succeed under intervention versus 43.2% on a same-seed re-run. — 63.5% vs 43.2%; +20.4 pp placebo-corrected (p. 6): "On bbh the intervention
rescued 63.5% of failed episodes against a placebo of 43.2%, a placebo-corrected rescue of
+20.4 pp."
- A one-parameter timer with a scripted retreat is not detectably different from the full learned pipeline on the endpoint, with both 90% intervals inside the ±5 pp band. — +0.7 pp and +1.7 pp; 90% intervals inside ±5 pp (p. 7): "On the endpoint, timer
+ retreat minus the full pipeline is +0.7 pp and monitor + retreat +1.7, with 90% intervals
[−2.6, +4.0] and [−1.4, +4.9], both inside the band."
- The base policy alone flips outcomes across repeats of the same seed on 39-60% of seeds, so unpaired means cannot resolve effects of this size. — 60/51/39/43% of seeds (p. 5): "three runs of the base policy on the same seed give
inconsistent outcomes on 60/51/39/43% of seeds."
- Identical-code rounds drift the base success rate by more than binomial sampling explains, quantifying the benchmark's noise floor. — 14.5 pp across eleven rounds of 324 pairs (p. 5): "eleven rounds on the same 324 bbh pairs (108 seeds × 3 repeats) with byteidentical code spread the base success rate over 14.5 pp."
- The 324-pair pre-deployment check can give a negative recoverability verdict that later reverses at 972 pairs. — qr sits on its line at 972 pairs (1.61 vs 1.55) (p. 10): "On all 972 pairs, though, qr sits on
its line (1.61 against 1.55), so a negative verdict at 324 pairs can reverse by 972."

- Boundary (search pipeline): Establishes a null for this corrector, trigger, hand-back rule and deployed weight, not that learned correction cannot help; simulation-only single-policy evidence with three of four tasks null and inconsistent equivalence verdicts; no external systems replicated and no hardware safety testing.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.06921v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.06921
- Versioned PDF: https://arxiv.org/pdf/2610.06921v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-02.xml` (SHA-256 `1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06921 (captured bytes SHA-256 `bbdb35980cea545bbb6f6a6aa58068f6c546f8738c79fd54d56c614753fac0a8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 365

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

