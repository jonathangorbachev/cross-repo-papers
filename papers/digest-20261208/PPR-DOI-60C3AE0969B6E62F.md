---
type: paper
provenance: external-literature
paper_id: PPR-DOI-60C3AE0969B6E62F
title: "All Strong Chess AIs Are Alike: Evidence for the Platonic Representation Hypothesis"
authors: ["David Litman", "Terrence J. Sejnowski"]
year: 2026
doi: "10.48550/arxiv.2612.09309"
doi_type: arxiv-repository-doi
arxiv: "2612.09309v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09309"
latest_url: "https://arxiv.org/abs/2612.09309"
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
categories: ["cs.AI", "cs.LG", "q-bio.NC"]
primary_category: "cs.AI"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f"
datacite_json_sha256: "d0506b585dc511299db87ebe2c03406eb01cd2d5be8209c97940702831545329"
arxiv_abs_html_sha256: "bb13fd6d430080b466f6a6efc782fc30638e3d4ae4d5a8ef4f89796418f572ca"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# All Strong Chess AIs Are Alike: Evidence for the Platonic Representation Hypothesis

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

- `Digest: December 8`; ledger line 281; section: Mechanistic interpretability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **All Strong Chess AIs Are Alike: Evidence for the Platonic Representation Hypothesis** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Across eight chess models (including three Elo conditionings of Maia-3) spanning human imitation, self-play, and Stockfish distillation (plus DSC 150M in alignment/stitching; 23M to 185M parameters overall), blunder-probe max AUC tracks playing strength (rank correlation +1.00) rather than training regime, and middle-layer mutual 10-nearest-neighbor alignment rho ranges from 0.42 to 0.73 across three 1,000-position samples. Cross-model linear stitching loses a median of 0.05 points per move more than the weaker parent (vs. 0.84 to 1.81 more for raw-board inputs, and 0.19 vs. 0.20 alone for Leela CNN into T82), four compared transformers (Maia 2400, Leela T82 Early, Leela T82, Leela BT4) exhibit queen heads correlating at 0.90 (0.17 shuffled), and T82 and Leela CNN converge over training (rho rising from 0.42 and 0.27 to 0.53) while diverging from untrained controls. ([full text](https://arxiv.org/pdf/2612.09309v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Provides controlled, ground-truth-evaluated evidence for representational convergence across architectures (transformers, CNN, text-tokenized Searchless) and objectives, informing cross-model interpretability and feature universality. However, strength, scale, and training time are confounded (only one strength-matched pair, Leela T82 Early at 0.28 vs. Maia 2400 at 0.30 points lost), checkpoint trajectories cover one self-play family with no seed variation, 25 of 30 stitched hybrids underperform their weaker half (showing compatibility rather than equivalence), and linear blunder probes measure decodability rather than causal use. ([full text](https://arxiv.org/pdf/2612.09309v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Blunder probe max ROC AUC across eight models ranks strictly with playing strength rather than self-play vs. imitation training. — rank correlation +1.00 (p. 7): "There is a strong correlation between these blunder probes’ max AUC and the strength measured above (rank correlation +1.00), but not between self-play and imitation based models"
- Linear stitching between early and late layers of distinct models preserves strength close to the weaker parent and far outperforms raw-board stitching. — 0.05 points per move median extra loss vs. 0.84 to 1.81 for raw board (p. 9): "The median hybrid loses only 0.05 more points per move than its weaker parent, while feeding the raw board to the late layers loses 0.84 to 1.81 more (each model’s strength alone is in Figure 2)."
- Four square-token transformers independently learn queen-detecting attention heads with high cross-model pattern correlation. — 0.90 correlation (0.17 shuffled control) (p. 11): "The four heads’ attention patterns correlate 0.90 with each other over 100 positions, and shuffling the board so we are not just comparing where the queen is gives a control value of 0.17."
- Leela T82 and Leela CNN converge in middle-layer alignment over training rather than drifting toward generic untrained networks. — 0.42 to 0.53 (T82) and 0.27 to 0.53 (Leela CNN) (p. 11): "Over T82’s training its ρ with the final Leela CNN rises from 0.42 to 0.53, and over Leela CNN’s training its ρ with the final T82 rises from 0.27 to 0.53."

- Boundary (search pipeline): Rank correlation (+1.00) relies on only eight models where three are Elo conditionings of one Maia-3 network; training trajectories examine a single run per architecture inside the self-play Leela family without testing convergence against strong external non-Leela checkpoints; Searchless is excluded from stitching and uses an unverified harness; and most stitched hybrids (25 of 30) still underperform their weaker parent.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.09309v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.09309
- Versioned PDF: https://arxiv.org/pdf/2612.09309v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-05.xml` (SHA-256 `cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09309 (captured bytes SHA-256 `d0506b585dc511299db87ebe2c03406eb01cd2d5be8209c97940702831545329`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09309.html` (SHA-256 `bb13fd6d430080b466f6a6efc782fc30638e3d4ae4d5a8ef4f89796418f572ca`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 281

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
