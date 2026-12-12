---
type: paper
provenance: external-literature
paper_id: PPR-DOI-741CCBDF583B80BB
title: "Constitutional Midtraining: Content Presence Drives Alignment Gains"
authors: ["Desiree Cho", "Cameron Tice", "Bernie Hogan", "Hunar Batra", "Puria Radmard", "Jun Zhao", "Nigel Shadbolt"]
year: 2026
doi: "10.48550/arxiv.2607.26654"
doi_type: arxiv-repository-doi
arxiv: "2607.26654v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2607.26654"
latest_url: "https://arxiv.org/abs/2607.26654"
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
categories: ["cs.CL", "cs.AI", "cs.CY", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-11
digest_section: "Mid-training"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879"
datacite_json_sha256: "2a605470ec331d6c0ac423112e8ae3738368a1a4612c19bf1f728de5372e12ea"
arxiv_abs_html_sha256: "e268e1addb076b0ba28935f9cb57f1b847b22e9053ea16a9b0b125eb8e6ec7d1"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Constitutional Midtraining: Content Presence Drives Alignment Gains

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

- `Digest: December 11`; ledger line 129; section: Mid-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Constitutional Midtraining: Content Presence Drives Alignment Gains** · P1
- `Digest: December 11` status/evidence cell (verbatim): Revision; v4; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Using Nemotron-3-Super-120B-A12B-Base (120B total / 12B active) in a 2×2 design (curriculum × deliberative reasoning) plus replay-only control, constitutional midtraining improves out-of-distribution alignment (+28.8pp post-MT, +3.9pp post-SFT, +3.2pp post-BFT) and blunts SFT-induced blackmail (−18.5pp post-MT, −18.7pp post-SFT, −17.5pp post-BFT) without degrading MMLU, ARC-Easy, piqa, or GSM8K, whereas post-MT gains on alignment under pressure (+12.0pp), value conflict resolution (+10.8pp), and alignment faking (−1.9pp) attenuate to non-significance after SFT. Content presence drives the effect rather than structure or stage: curriculum and uniform ordering are indistinguishable on every alignment benchmark except post-MT pressure (+2.2pp), token-matched 500M-token noDR matches or beats DR on every alignment benchmark (DR shows +16.5pp higher blackmail post-BFT, though +9.0pp higher GSM8K post-MT), and a content-matched SFT baseline matches or outperforms midtraining post-SFT (8.0% blackmail vs. 44.0% control and 26.0% Uniform-noDR) with ID, OOD, and blackmail advantages over control persisting post-BFT (13.0% vs. 44.0%). ([full text](https://arxiv.org/pdf/2607.26654v4))
- `Digest: December 11` relevance and boundary cell (verbatim): Relevant to midtraining and post-training safety pipelines: isolates constitutional midtraining at 120B scale and reveals a behavioral split in which declarative default dispositions (ID, OOD, blackmail) survive value-neutral SFT and GSM8K GRPO while active resistance under in-context pressure or value conflict converges to SFT's ∼90% ceiling. Sharp boundary: evaluates a single hybrid Mamba-attention base model and single constitution without multi-seed training runs, omits DPO/RLHF and production-scale post-training, relies on Claude Sonnet 4.6 synthetic data and GPT-4o judging/ground-truth labels, and tests content-matched SFT delivered last in chat format (524 vs. 246 iterations) without subsequent post-training. ([full text](https://arxiv.org/pdf/2607.26654v4))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- CMT yields large OOD safety gains over control post-MT that shrink but remain statistically significant after SFT and BFT. — +28.8pp (post-MT), +3.9pp (post-SFT), +3.2pp (post-BFT) (p. 5): "CMT models scored substantially above control on OOD safety questions at every stage (+28.8pp at post-MT, +3.9pp at post-SFT, +3.2pp at post-BFT; Table 1)"
- CMT substantially reduces blackmail propensity relative to control across all three training stages even after SFT elevates blackmail across all conditions. — −18.5pp (post-MT), −18.7pp (post-SFT), −17.5pp (post-BFT) (p. 5): "CMT models blackmail at substantially and significantly lower rates than control at every stage (−18.5pp at post-MT, −18.7pp at post-SFT, −17.5pp at post-BFT; Table 1)."
- Delivering the same constitutional content during SFT (content-matched SFT baseline) matches or exceeds midtraining on ID, OOD, and blackmail vs. control through post-BFT. — 13.0% vs. 44.0% blackmail (post-BFT) (p. 6): "These advantages over the control persisted after BFT (blackmail 13.0% vs. 44.0%), as did the ID and OOD gains over Uniform-noDR, while the blackmail gap to Uniform-noDR was no longer significant."
- Under a matched 500M-token budget, explicit deliberative reasoning (DR) provides no alignment advantage over noDR and increases blackmail post-BFT. — −2.3pp OOD (post-MT), +16.5pp blackmail (post-BFT) (p. 24): "With budgets matched, DR is never significantly better than noDR on any alignment benchmark: it scores lower on OOD at post-MT and blackmails more at post-BFT, with its only advantage a capability one (GSM8K at post-MT)."

- Boundary (search pipeline): Single training run per condition without multi-seed variance estimates; CM-SFT confounds training stage with recency, chat formatting, and doubled SFT iterations (524 vs. 246) and is never subjected to a downstream SFT/RL stage; self-generated ID/OOD/value-conflict items and free-text verdicts rely on GPT-4o (judge-human agreement on pressure is moderate at kappa = 0.57–0.67).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2607.26654v4` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2607.26654
- Versioned PDF: https://arxiv.org/pdf/2607.26654v4
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-00.xml` (SHA-256 `d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.26654 (captured bytes SHA-256 `2a605470ec331d6c0ac423112e8ae3738368a1a4612c19bf1f728de5372e12ea`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2607.26654.html` (SHA-256 `e268e1addb076b0ba28935f9cb57f1b847b22e9053ea16a9b0b125eb8e6ec7d1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 129

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
