---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D851CB64FD9D4671
title: "LUMOS: Tracing Parametric Knowledge from Training Data to Behavioral Outputs in LLMs"
authors: ["Seoyeon Ye", "Gayoung Kim", "Jiyoung Hong", "Sookyung Kim", "Hyunsoo Cho"]
year: 2026
doi: "10.48550/arxiv.2610.02902"
doi_type: arxiv-repository-doi
arxiv: "2610.02902v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.02902"
latest_url: "https://arxiv.org/abs/2610.02902"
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
arxiv_api_bytes_sha256: "1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853"
datacite_json_sha256: "c8b2f8bae0c933cbbbcb3a765aca8824752be188b3df9b03c7c239ee42742f1b"
arxiv_abs_html_sha256: "d500aae2f75880b7ad50811a5dae69b77e4006b42ff7dff4b447b7fdd81b9f05"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# LUMOS: Tracing Parametric Knowledge from Training Data to Behavioral Outputs in LLMs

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

- `Digest: October 7`; ledger line 403; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **LUMOS: Tracing Parametric Knowledge from Training Data to Behavioral Outputs in LLMs** · P1
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; targeted full text
- `Digest: October 7` finding cell (verbatim): LUMOS reports, for OLMo 2 with verified pretraining exposure, that tail facts (seen once in the corpus) are encoded more than expressed at 7B (probe rank 9 vs. behavioral rank 23; tail accuracy 53.64%, reaching 68.23% at 32B) and that self-verification collapses at the exposure boundary (32B: 83.76% seen vs. near the 50% baseline unseen, F1 41-45%), with a persistent 30-40 percentage-point seen/unseen accuracy gap (unseen below 44% even at 32B). CoT inflates confidence without accuracy gains (7B RealTimeQA Norm. P rises from 28.18% to 52.83% while accuracy falls from 33.88% to 31.74%). ([full text](https://arxiv.org/pdf/2610.02902v2))
- `Digest: October 7` relevance and boundary cell (verbatim): The clearest recent evidence that internal 'knowledge' measures can be decoupled from expressed capability and that self-assessment fails outside training exposure - directly informing 9D's mechanism-versus-outcome program. The unseen floor and self-verify collapse are conditioned on failure-based item filtering and a single open model suite, so the magnitudes should not be read as deployment-general. ([full text](https://arxiv.org/pdf/2610.02902v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Author-reported: tail probe accuracy far exceeds behavioral accuracy at 7B, read as a retrieval failure rather than encoding absence. — probe rank 9 vs. behavioral Accuracy rank 23 (7B); tail entities appear exactly once in the corpus (p. 7): "Linear Probing confirms this is a retrieval failure, not an
encoding absence: Tail probe accuracy (rank 9) far exceeds behavioral Accuracy (rank 23) at 7B."
- Author-reported: tail entities achieve accuracy far above the 25% chance baseline but with lower decisional consistency than head entities. — tail accuracy 53.64% (7B) to 68.23% (32B); tail DC 74.01% vs. head 92.71% at 7B (p. 7): "Tail entities—appearing only once in the corpus—achieve Accuracy well above the 25%
baseline across all scales (53.64% at 7B to 68.23% at 32B), yet with markedly lower DC than Head
counterparts (74.01% vs. 92.71% at 7B)."
- Author-reported: self-verification at 32B is strong on seen content but collapses to near the binary chance baseline on unseen content, and CoT does not resolve it. — seen academic 83.76% accuracy (F1 80.22) vs. unseen near the 50% baseline; unseen F1 41-45% (p. 8): "At 32B, Seen self-verify reaches 83.76% accuracy with F1 of 80.22, demonstrating
genuine meta-cognitive ability—yet this ability collapses in Unseen domains, where accuracy hovers
near the 50% baseline (binary-classification) and F1 drops to 41–45%."
- Author-reported: chain-of-thought raises confidence signals without accuracy gains at 7B. — Norm. P 28.18% -> 52.83% while accuracy falls 33.88% -> 31.74% (unseen RealTimeQA) (p. 8): "CoT inflates Normalized P without
corresponding accuracy gains: at 7B, Unseen RealTimeQA Norm. P rises sharply from 28.18% to
52.83% under CoT (Table 6), yet Accuracy slightly decreases (33.88% to 31.74%)."
- Author-reported: a persistent seen/unseen accuracy gap across scales, with unseen performance below 44% even at 32B. — 30-40 percentage point gap; unseen below 44% even at 32B (p. 8): "Across all scales, a persistent 30–
40 percentage point gap separates Seen and Unseen Accuracy, with Unseen performance remaining
below 44% even at 32B."
- Author-reported: RLVR at 7B already generalizes beyond its seen math templates, unlike SFT. — Unseen GSM8K-Test 74.27% vs. Seen MetaMath 66.56% (7B) (p. 9): "even at 7B, Unseen GSM8K-Test (74.27%) already outperforms Seen MetaMath
(66.56%), because reinforcement learning optimizes for reward-aligned reasoning procedures rather
than surface-level templates."

- Boundary (search pipeline): Does not establish causal effects of exposure on knowledge - stratification is observational over corpus frequency, with no training intervention; does not establish that probe separability measures usable knowledge or closed-loop benefit. The unseen-floor and self-verify-collapse magnitudes are conditional on failure-based item filtering and are demonstrated within one model suite and English factual/QA domains.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.02902v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.02902
- Versioned PDF: https://arxiv.org/pdf/2610.02902v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-02.xml` (SHA-256 `1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.02902 (captured bytes SHA-256 `c8b2f8bae0c933cbbbcb3a765aca8824752be188b3df9b03c7c239ee42742f1b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 403

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

