---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6DA842D7C7D7EA4D
title: "The Erasure Index: Your Model Still Remembers What It Unlearned"
authors: ["Anna Borisiuk", "Andrey Savchenko", "Alexander Panchenko", "Elena Tutubalina"]
year: 2026
doi: "10.48550/arxiv.2612.05870"
doi_type: arxiv-repository-doi
arxiv: "2612.05870v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05870"
latest_url: "https://arxiv.org/abs/2612.05870"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "f0b1501a8a466a39eeccdb7a471c454d91e39635fa30bd732a65df664a47cb56"
arxiv_abs_html_sha256: "c326ae1d6f5b83acb254a17a42a2d3840e6370c656f47c0507520f7da76be12a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# The Erasure Index: Your Model Still Remembers What It Unlearned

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

- `Digest: December 4`; ledger line 240; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **The Erasure Index: Your Model Still Remembers What It Unlearned** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across 3 open-weight models (4B to 8B), 6 core unlearning methods, and 4 factual QA slices (TOFU, RWKU, DUET rare, DUET popular) at 3 seeds, 0 of 24 cleanly qualifying configurations show erasure—15 are suppressed (easy-set EI < 1 at every seed), 4 have unstable EI across seeds, 3 are diverging GradDiff, and 2 are NPO on DUET rare with degraded generic answers—while all 8 cleanly qualified TOFU Llama runs relearn in 16–31% of oracle steps (EIoracle 0.16–0.31, median 0.25). All 16 tested first-seed runs show held-out transfer above the TOFU oracle's 95% upper bound (0.0039), sweeping RMU retain weight (0, 0.25, 1, 4) on RWKU yields suppressed runs (EI 0.32 to 0.55 on Llama, 0.36 to 0.64 on Qwen), retention collapse (at 0), failing to forget cleanly (Qwen at 4), or Gemma seed disagreement and >= 1 lower-retention runs without erasure, none of RepSelect, GROM, or AdaPop achieves erasure, and a TOFU retain-only activation-patching control (correlation 0.99) matches high fine-tuned/revived layer overlap (above 0.87 in 14 of 18 checkpoints, 0.95 for Llama RMU RWKU). ([full text](https://arxiv.org/pdf/2612.05870v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Critical safety and evaluation benchmark finding: output-based unlearning metrics routinely mistake reversible suppression, seed noise, optimizer divergence, and topic-level generation damage for true removal, while the retain-only control shows activation-patching layer overlap cannot separate suppression from erasure. Strictly bounded to short factual QA on 4B–8B open-weight models fine-tuned on forget/retain facts before unlearning (unlearning directly from stock instruct weights without fine-tuning leaves high easy-set EI unresolved in Table 21); on RWKU and DUET, the oracle relies on 298 injected facts rather than pretrained knowledge, and held-out transfer cannot separate undoing a shared hiding mechanism from rebuilding facts via related retained knowledge. ([full text](https://arxiv.org/pdf/2612.05870v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- No cleanly qualifying configuration achieves erasure across the core 24-configuration audit — 0 of 24 configurations erased (15 suppressed, 9 unstable/diverging/degraded) (p. 6): "No configuration shows erasure. Of the 24 that forget cleanly at every seed, 15 are suppressed, and each of the other nine comes with a source of high cost from §5."
- TOFU cleanly qualified runs relearn far faster than a never-seen oracle — EIoracle 0.16–0.31 (median 0.25; 16–31% of oracle steps) (p. 5): "On TOFU, the eight cleanly qualified runs relearn their facts at an EI against the oracle of 0.16–0.31, median 0.25 (Figure 3), that is, in 16–31% of the steps the oracle needs to learn them."
- Held-out transfer recovers unlearned facts across all tested first-seed runs — 16 of 16 runs transfer above 0.0039 oracle bound (p. 9): "All 16 tested runs of the six methods transfer: in each, the 95% interval of the gain lies above 0.0039, the upper end of the TOFU oracle’s own interval."
- Varying RMU retain weight never yields erasure on Llama or Qwen — EI 0.32 to 0.64 across valid alpha values (p. 8): "On Llama and Qwen, every α at which they forget cleanly leaves them suppressed, with EI between 0.32 and 0.64."

- Boundary (search pipeline): Because the automated census only checks 24 of 30 high-EI runs and misses fluent Latin-script gibberish, excluding latent damage still relies partly on manual inspection; furthermore, middle sections of the paper (pages 10–19) were omitted in the provided text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05870v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05870
- Versioned PDF: https://arxiv.org/pdf/2612.05870v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05870 (captured bytes SHA-256 `f0b1501a8a466a39eeccdb7a471c454d91e39635fa30bd732a65df664a47cb56`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05870.html` (SHA-256 `c326ae1d6f5b83acb254a17a42a2d3840e6370c656f47c0507520f7da76be12a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 240

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
