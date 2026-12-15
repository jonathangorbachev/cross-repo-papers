---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9F00BCC3439197BB
title: "Matryoshka Transcoders and Hierarchy Misalignment: When SAE Absorption Protection Does Not Transfer"
authors: ["Quoc Dat Ngo", "Hung Nguyen"]
year: 2026
doi: "10.48550/arxiv.2612.21282"
doi_type: arxiv-repository-doi
arxiv: "2612.21282v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21282"
latest_url: "https://arxiv.org/abs/2612.21282"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "0be790c5ed66bf166315cdbcd3bd01acaf2dfbc10b2f01fec4f3683bdab608e9"
arxiv_abs_html_sha256: "3983110243cf3c1005889db33c7ef1a51c9f9996d035bd6398a4c2e644b54265"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Matryoshka Transcoders and Hierarchy Misalignment: When SAE Absorption Protection Does Not Transfer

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

- `Digest: December 15`; ledger line 210; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Matryoshka Transcoders and Hierarchy Misalignment: When SAE Absorption Protection Does Not Transfer** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): In Gemma-2-2B MLP transcoders at width 16,384 across five layers (0, 6, 12, 18, 24) trained on 500M Pile tokens, the authors find that Matryoshka nested-prefix training fails to transfer its SAE absorption protection: flat BatchTopK achieves lower mean FVU (0.2373 vs. 0.2533), lower mean full absorption (0.1184 vs. 0.1358, winning 4 of 5 layers), and higher first-letter F1@1 (0.5002 vs. 0.4455, winning 5 of 5 layers). Bridge controls at layer 12 recover the Matryoshka advantage on x -> x SAEs (40% relative full-absorption reduction, 0.0164 vs. 0.0272), and adding a source-space prefix loss (w = 1) reduces full absorption by a factor of 8 to 15 in Matryoshka (to 0.0112 at L6 and 0.0064 at L12) and 5 to 17 in BatchTopK (to 0.0074 at L6 and 0.0116 at L12), without restoring a consistent Matryoshka edge. ([full text](https://arxiv.org/pdf/2612.21282v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Crucial methodological caution for mechanistic interpretability and circuit analysis: nested-prefix sparsity objectives organize early dictionary groups by covariance with the reconstruction target rather than source-space semantic breadth, so SAE reliability fixes cannot be assumed to transfer to cross-space mappings like transcoders. Conditional on one matched recipe primarily on Gemma-2-2B at width 16k: the layer-12 ordering reverses at width 32k in two of three seeds, the joint source-target loss imposes a 9 to 15% y-FVU penalty and leaves Matryoshka indistinguishable from BatchTopK within seed noise, and generalization beyond Gemma-2-2B and a single 32k Llama-3.1-8B check remains untested. ([full text](https://arxiv.org/pdf/2612.21282v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Flat BatchTopK outperforms Matryoshka on mean reconstruction FVU, full absorption, and SCR@20 across the five tested Gemma-2-2B layers. — BatchTopK vs. Matryoshka mean FVU 0.2373 vs. 0.2533; full absorption 0.1184 vs. 0.1358; SCR@20 0.2017 vs. 0.1521 (p. 5): "Across the five layers, BatchTopK has lower mean FVU, lower mean full absorption, and higher SCR@20 than Matryoshka (Table 1)."
- Layer-12 source-space (x -> x) SAE bridge control recovers the expected Matryoshka absorption advantage under the identical training and evaluation setup. — 40% relative full absorption reduction (0.0164 vs. 0.0272) and 34% relative fractional absorption reduction (0.0451 vs. 0.0683) (p. 7): "In the source-space SAE, Matryoshka beats BatchTopK on full absorption by 40% relative and on fractional absorption by 34% relative, so we recover the Matryoshka SAE advantage [7, 23] with the same setup"
- Early Matryoshka transcoder prefixes disproportionately concentrate target covariance relative to clean one-feature letter detectors. — Group 0 (6.25% of dictionary) holds 3.25x target covariance share vs. 1.72x best one-feature letter detector share (p. 8): "We find that Group 0, which occupies 6.25% of the dictionary, carries 3.25× its share of target covariance, but only 1.72× its share of best one-feature letter detectors (Figure 2, with exact values in Appendix D)."
- Adding a source-space reconstruction term to the prefix loss cuts full absorption substantially in both architectures at layers 6 and 12. — 8x to 15x reduction in Matryoshka (L6: 0.1420 to 0.0112; L12: 0.0983 to 0.0064) and 5x to 17x in BatchTopK (L6: 0.1245 to 0.0074; L12: 0.0628 to 0.0116) (p. 9): "At w = 1, full absorption at layers 6 and 12 falls by a factor of 8 to 15 in Matryoshka and 5 to 17 in BatchTopK and ends below the x → x Matryoshka SAE at layer 12 (0.0164)."

- Boundary (search pipeline): Evaluation focuses on first-letter absorption probes adapted to a two-hook setting rather than broader circuit faithfulness or downstream task steering. Middle appendix tables (Appendices A-E) are omitted from the provided excerpt, though key summary numbers appear in the main text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21282v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21282
- Versioned PDF: https://arxiv.org/pdf/2612.21282v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21282 (captured bytes SHA-256 `0be790c5ed66bf166315cdbcd3bd01acaf2dfbc10b2f01fec4f3683bdab608e9`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21282.html` (SHA-256 `3983110243cf3c1005889db33c7ef1a51c9f9996d035bd6398a4c2e644b54265`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 210

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
