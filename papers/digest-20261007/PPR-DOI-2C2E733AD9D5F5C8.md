---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2C2E733AD9D5F5C8
title: "Continuous Memory Machines"
authors: ["Ciaran Regan", "Kai Arulkumaran", "Luke Darlow", "Stefania Druga", "Sebastian Risi", "Llion Jones"]
year: 2026
doi: "10.48550/arxiv.2610.07907"
doi_type: arxiv-repository-doi
arxiv: "2610.07907v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07907"
latest_url: "https://arxiv.org/abs/2610.07907"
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
digest_date: October 7
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b"
datacite_json_sha256: "8483c9884cc053fe096cd3db843e8adc25016a8a7d934f67473eaba0ed726ecc"
arxiv_abs_html_sha256: "0e4e1c386f15175000624bbc610e08e6ab74d0143dd9609fed251735aee2c2b2"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Continuous Memory Machines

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

- `Digest: October 7`; ledger line 313; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Continuous Memory Machines** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): CMM reports lower losses than the CTM on copy, recall and sort (recall 99.95% accuracy vs the CTM's 3.2×10−2 loss, reported as 'over 60 times that of the CMM'), maze action 96.3±3.8 vs 88.8 and full-maze 61.6±35.0 vs 37.4, and few-shot 30.63% vs 8.78% at K=20, under matched per-task parameter budgets. Sort length generalization reaches 72.1% vs RMT 68.2% and DNC 55.8%. ([full text](https://arxiv.org/pdf/2610.07907v1))
- `Digest: October 7` relevance and boundary cell (verbatim): An architecture study whose two-store memory and ablations are prior art for CELL, with parameter-matched comparisons but mechanism claims that rest on attention patterns rather than causal tests. Simulated-only, and the hardest task (maze) is seed-variable; no robot or closed-loop evidence. ([full text](https://arxiv.org/pdf/2610.07907v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On the copy task the CMM, DNC and NAM-TM report test losses below 5×10−2 (LSAM 6.2×10−2) while the CTM obtains 3.1×10−1, which the authors report confirms that the CTM's short activation window is insufficient for sequence-level recall. — below 5×10−2 vs 3.1×10−1 (CTM) (p. 6): "Among recurrent baselines, the CMM, DNC, and
NAM-TM all achieve losses below 5×10−2 , with LSAM close behind at 6.2×10−2 . The CTM, on the
other hand, obtains 3.1×10−1 ."
- On associative recall the CMM reaches 99.95% accuracy (test loss below 10−3); the CTM obtains a loss of 3.2×10−2, reported as over 60 times that of the CMM. — 99.95% (CMM); CTM loss 3.2×10−2 (p. 6): "the CTM obtains a loss of 3.2×10−2 , over 60 times
that of the CMM, reflecting the limits of its short
activation window for retrieval."
- On priority sort the CMM attains the lowest test loss of all evaluated models, 4.1×10−3, improving over the DNC (1.4×10−2) and the Transformer (2.7×10−2) while reducing the CTM's loss by two orders of magnitude. — 4.1×10−3 vs DNC 1.4×10−2 and Transformer 2.7×10−2 (p. 6): "The CMM attains
the lowest test loss of all evaluated models at 4.1×10−3 , improving over the DNC at 1.4×10−2 and
the Transformer at 2.7×10−2 , while reducing the CTM’s loss by two orders of magnitude."
- At the longest out-of-distribution length in sort the CMM achieves 72.1% accuracy, compared with RMT 68.2% and DNC's near-chance 55.8%. — 72.1% vs RMT 68.2% / DNC 55.8% (p. 7): "At the longest out-of-distribution length, the CMM achieves 72.1%
accuracy, compared with the RMT’s 68.2% and the DNC’s near-chance 55.8%."
- On maze-solving the CMM reports action accuracy 96.3±3.8% and full-maze accuracy 61.6±35.0% versus the CTM's 88.8% and 37.4%. — 96.3±3.8 (action); 61.6±35.0 (full maze) (p. 7): "The CMM outperforms
all baselines2 , including the CTM, increasing action accuracy from 88.8% to 96.3% and full maze
accuracy from 37.4% to 61.6%."
- In few-shot regression at K=20, CMM accuracy improves over the CTM from 8.78% to 30.63% on linear functions. — 30.63% vs CTM 8.78% (p. 8): "At K=20, it improves accuracy over the CTM
from 8.78% to 30.63% on linear functions."

- Boundary (search pipeline): Does not establish a causal role for the memory reads (no interventions on the stores or attention at inference), and does not test real-world, long-horizon or robot settings; full-maze gains are single-run sensitive (per-seed values 22.84 to 90.73). Baselines are parameter-matched but not compute- or tuning-matched, and GDN, RMT and LSAM are excluded from the maze comparison.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.07907v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.07907
- Versioned PDF: https://arxiv.org/pdf/2610.07907v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-06.xml` (SHA-256 `90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07907 (captured bytes SHA-256 `8483c9884cc053fe096cd3db843e8adc25016a8a7d934f67473eaba0ed726ecc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 313

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

