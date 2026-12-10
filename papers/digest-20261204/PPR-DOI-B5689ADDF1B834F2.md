---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B5689ADDF1B834F2
title: "What a Full Patch Can Tell Us About a Sparse Transcoder: Native readout responses from local slopes to donor replacement"
authors: ["Rafał Wrona"]
year: 2026
doi: "10.48550/arxiv.2612.06206"
doi_type: arxiv-repository-doi
arxiv: "2612.06206v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06206"
latest_url: "https://arxiv.org/abs/2612.06206"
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
digest_date: 2026-12-04
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4"
datacite_json_sha256: "b7bd5ae3d254c746130469492156e6af68c4f08d4804dfbd11394319396c38cd"
arxiv_abs_html_sha256: "8bc086a504bfda615cde56323fb2694961a9ca106b470a00845af609f57335de"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# What a Full Patch Can Tell Us About a Sparse Transcoder: Native readout responses from local slopes to donor replacement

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

- `Digest: December 4`; ledger line 217; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **What a Full Patch Can Tell Us About a Sparse Transcoder: Native readout responses from local slopes to donor replacement** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across 29 signal-qualified model-layer-readout cells from five FP32 checkpoints, native first-order Taylor expansion outperforms public sparse transcoders in all 29 cells (12 primary and 17 replication) at 5% donor displacement (median relative RMS error .057 vs. .840), whereas at full donor replacement transcoders beat Taylor in 25 of 29 cells (median error 0.324 vs. 0.942) yet lose to four-point native Jacobian path integration (IG4) in all 23 measured cells (0.002 to 0.032) and to a FIT-trained ridge map in 13 of 29 cells. On Gemma-3-270M L15 pronoun, the transcoder achieves 0.101 full-patch error (both on a dedicated 256-name-block sample and on the 256-record TEST split) while on the 256-edit diagnostic TEST split its frozen-mask derivative correlates at r = 0.449 with the native derivative (raw RMS 1.232, rescaled 0.900), and against count-matched native MLP neurons (10–45 coordinates), general-text centering leaves the transcoder ahead in all four endpoint-success cells whereas unlabelled task-FIT centering reverses the 270M pronoun comparison in favor of native neurons (0.079 vs. 0.101) and leaves three cells unresolved. ([full text](https://arxiv.org/pdf/2612.06206v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Critical empirical benchmark for mechanistic interpretability and circuit tracing, demonstrating that low full-patch readout error does not validate frozen-mask local derivatives (r = 0.449 in Gemma-3-270M L15) and that count-matched native MLP neurons match or beat transcoders once centered on unlabelled task inputs. Scope is bounded to single-layer MLP input replacements on four contrastive templates in 29 signal-qualified small-model cells (plus 3 BF16 Gemma-3 cells where 0.274–0.935 FP32/BF16 discrepancies confound local errors), with post-hoc mask-switching tests run on previously exposed TEST blocks and no multi-layer circuit evaluation. ([full text](https://arxiv.org/pdf/2612.06206v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Rankings reverse between small (5%) and full donor displacement across 29 qualified cells — 0/29 TC wins at 5% dose; 25/29 TC wins at full dose (p. 2): "At 5% dose Taylor had lower error than the transcoder in every qualified cell, 12 primary and 17 replication. At the donor endpoint the transcoder had the lower error in 11/12 and 14/17 (Figure 1)."
- Four-point native Jacobian integration (IG4) beats transcoders at full dose in every measured cell — 23/23 IG4 wins (errors 0.002–0.032) (p. 3): "Four midpoint evaluations of its Jacobian along the edit path (IG4, Appendix A) beat TC at full dose in every measured primary cell (6/6) and replication cell (17/17), with paired intervals below zero. Errors range from 0.002 to 0.032."
- Vector reconstruction error can disagree with downstream logit-margin readout error — Ridge vector RMS 740.5 vs. 873.4 (TC), readout RMS 0.2805 vs. 0.1011 (p. 6): "In the dedicated 270M sample ridge has lower vector RMS than TC (740.5 vs. 873.4) and higher relative readout RMS (0.2805 vs. 0.1011)."
- Unlabelled task-FIT centering reverses the count-matched neuron comparison in Gemma-3-270M L15 pronoun — Native neurons 0.079 vs. TC 0.101 (K = 36) (p. 8): "Task-FIT centering reverses the verdict in one cell: native neurons beat TC in the 270M pronoun cell (0.079 vs. 0.101)."

- Boundary (search pipeline): Qualification gating (12/28 primary and 17/26 replication cells) restricts comparisons to high-signal templated contrasts; the five-cell diagnostic set is purposively chosen (4 successes, 1 failure) and cannot estimate prevalence; 30 paired intervals across native-neuron comparisons lack multiplicity correction; gate type (JumpReLU vs. ReLU) is confounded with model family and transcoder release; middle appendix pages 10–11 were omitted in the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06206v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06206
- Versioned PDF: https://arxiv.org/pdf/2612.06206v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-03.xml` (SHA-256 `39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06206 (captured bytes SHA-256 `b7bd5ae3d254c746130469492156e6af68c4f08d4804dfbd11394319396c38cd`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.06206.html` (SHA-256 `8bc086a504bfda615cde56323fb2694961a9ca106b470a00845af609f57335de`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 217

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
