---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC731B4FCDDF5127
title: "Self-Supervised Keyframe Discovery for Horizon-Invariant Behavior Cloning"
authors: ["Prabin Kumar Rath", "Omkar Patil", "Nakul Gopalan"]
year: 2026
doi: "10.48550/arxiv.2610.10857"
doi_type: arxiv-repository-doi
arxiv: "2610.10857v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10857"
latest_url: "https://arxiv.org/abs/2610.10857"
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
categories: ["cs.AI", "cs.RO"]
primary_category: "cs.AI"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b"
datacite_json_sha256: "394c19f042621d01cbe33a4b6131bb1b0c09455d2aeea507bd3844a76d4ead9a"
arxiv_abs_html_sha256: "c55badf95925c64d65cf97cff44d9d7af98043827ac5ce79115adcece54b4825"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Self-Supervised Keyframe Discovery for Horizon-Invariant Behavior Cloning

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

- `Digest: October 7–8`; ledger line 332; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Self-Supervised Keyframe Discovery for Horizon-Invariant Behavior Cloning** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Keyframe Mnemonics discovers keyframes self-supervised and on MIKASA-Robo beats the strongest baseline ELMUR on 21 of 23 memory-intensive tasks by 13.9% average absolute success; on RememberColor3-DeltaT it holds about 70% success out to DeltaT=250 while ELMUR is at 0 by DeltaT=35 and PTP falls below 10% by DeltaT=200. ([full text](https://arxiv.org/pdf/2610.10857v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct comparator for long-horizon robot memory and for what a memory system should retain; but the horizon-invariance guarantee needs restrictive task-structure assumptions and the real-robot claim is one task with 20 trials. ([full text](https://arxiv.org/pdf/2610.10857v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Average absolute success-rate gain over the strongest baseline (ELMUR) on the robot memory benchmark, with a real-robot retention result — +13.9% absolute SR over ELMUR across 23 tasks; 80% SR at 20x longer horizons on a real robot (p. 1): "achieving a 13.9% average absolute SR improvement over the strongest baseline
across 23 tasks and retaining 80% SR at 20× longer horizons on a real robot."
- Mnemonic-conditioned BC policies on synthetic memory domains — 100% success rates; generalize orders of magnitude beyond training (p. 1): "mnemonic-conditioned BC policies achieve 100% success rates (SR) and generalize
to horizons orders of magnitude beyond training without performance degradation."
- Per-task win count on the 23 memory-intensive MIKASA-Robo tasks — 21 of 23 tasks; +13.9% average absolute SR (p. 9): "Mnemonics outperforms ELMUR on 21 of the 23 memory-intensive visual robot manipulation tasks
and improves average absolute SR by 13.9%"
- Cue-to-choice delay retention on RememberColor3-DeltaT (trained at DeltaT=15, evaluated without retraining) — ELMUR 0 by DeltaT=35; PTP below 10% by DeltaT=200; KM about 70% to DeltaT=250 (p. 9): "ELMUR collapses to near-zero success by ∆T = 35, PTP retains roughly
half its training performance through ∆T = 75 before degrading, while Keyframe Mnemonics
sustains its training-time success rate of ∼ 70% across the full evaluated range up to ∆T = 250."
- Real-world task success versus memory baselines (Figure 6) — KM retains average 80% SR at 20x longer test horizons (p. 9): "KM retains average 80% SR at 20× longer test horizons."
- Ablation: allowing the current observation into proxy-policy training — Removes the keyframe objective's benefit (MiniGrid-Memory and RememberColor3 collapse) (p. 37): "Including ot during proxy training collapses MiniGrid-Memory and RememberColor3 (Table 17), as
the proxy overfits to the current observation."

- Boundary (search pipeline): Does not establish that keyframe discovery generalizes beyond sparse, frame-localizable memory tasks: the retention guarantee needs Assumptions 1-2 plus an optimal selector, and the authors report a domain (VizDoom-Two-Colors) where the proxy fails to converge. It also does not show a compute-matched win over simple sub-sampling (PTP) nor isolate the learned selector as the causally necessary component beyond a random-selector ablation.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.10857v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10857
- Versioned PDF: https://arxiv.org/pdf/2610.10857v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-17.xml` (SHA-256 `f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10857 (captured bytes SHA-256 `394c19f042621d01cbe33a4b6131bb1b0c09455d2aeea507bd3844a76d4ead9a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 332

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

