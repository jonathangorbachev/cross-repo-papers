---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B14A9EA8519B998D
title: "Can LLM Agents Organize Their Own Memory?"
authors: ["Zichuan Fu", "Junjia Qi", "Wenlin Zhang", "Yimin Deng", "Shirong Wang", "Jinyang Li", "Xian Wu", "Xiangyu Zhao"]
year: 2026
doi: "10.48550/arxiv.2611.11929"
doi_type: arxiv-repository-doi
arxiv: "2611.11929v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11929"
latest_url: "https://arxiv.org/abs/2611.11929"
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
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "db5c0343a2c21d7ffbd64ac06a1a936aa4c32e2dc35f11f4e988008ddccd3d42"
arxiv_abs_html_sha256: "fb4a7ec41636197d1216b685add3f505dcd34ee52970dce12fdfaafac66ac277"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Can LLM Agents Organize Their Own Memory?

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

- `Digest: November 10`; ledger line 177; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Can LLM Agents Organize Their Own Memory?** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): SoMem, an agent-organized Markdown memory with a validating runtime, reaches 88.96% LoCoMo LJ accuracy against 86.30% for the best baseline E-mem, 76.50% on LongMemEval-S against 74.50% for LightMem, and 54.02 nugget on BEAM-100K against 50.92 for full context and 50.51 for A-Mem. The margin comes at $229.73 total reference cost against $6.46-$35.19 for the baselines, and removing Source costs 8.64 points on LoCoMo. ([full text](https://arxiv.org/pdf/2611.11929v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is the clearest comparator for the organize-versus-fixed-schema decision in a persistent memory, and its cost table makes the trade-off explicit rather than hiding it. It cannot say which stored item helped an answer or whether an organization decision would help a particular learner, because its measurements are component-level ablations and end-task accuracy, not per-item attribution. ([full text](https://arxiv.org/pdf/2611.11929v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- SoMem reaches the highest LoCoMo accuracy among the compared methods at a much higher total reference cost — 88.96% LJ accuracy at $229.73 total reference cost, versus 80.32% at $6.75 (Mem0) and 77.99% at $6.46 (LightMem); $118.85 is one-time construction (p. 15): "On the full LoCoMo benchmark, S O M EM reaches 88.96% LJ accuracy at a total reference cost of $229.73, compared with $6.75 for Mem0 (80.32%), $6.46 for LightMem (77.99%), and $35.19 for AMem (60.06%) (Figure 6)."
- Removing the Recent preload trades single-hop accuracy for temporal accuracy — single-hop 94.53 to 92.51 (-2.02 points), temporal 88.16 to 89.10 (+0.94 points) on all 1,540 LoCoMo questions (p. 6): "Removing Recent lowers single-hop accuracy from 94.53 to 92.51 while raising temporal accuracy from 88.16 to 89.10."
- Core and any single derived view change overall accuracy by at most 1.30 points, with paired intervals including zero — at most 1.30 points overall on 1,540 LoCoMo questions; paired bootstrap intervals include zero (Table 9) (p. 6): "removing Core or any single derived view changes overall accuracy by at most 1.30 points, and the paired intervals include zero (Table 9)."
- On the ten-times-longer BEAM-1M histories the pass rate depends strongly on the judge — 69.29% pass under the GPT-4o-mini judge and 84.14% under the GPT-6 Sol judge, with GPT-6.1 Sol as reader; reader configuration differs from the main BEAM-100K table (p. 15): "S O M EM with GPT-6.1 Sol reaches a 69.29% pass rate under the GPT-4o-mini judge and 84.14% under the GPT-6 Sol judge (Table 13)."

- Boundary (search pipeline): Does not establish that model-organized documents are better than a fixed schema in any sense beyond benchmark accuracy under one reader and one LLM judge. Does not measure per-item or per-decision value, so it cannot say which stored item produced a correct answer, nor whether an organization choice would help a particular learner. Does not establish durability or factual correctness of the memory: validation covers references and structure, not meaning.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11929v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11929
- Versioned PDF: https://arxiv.org/pdf/2611.11929v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11929 (captured bytes SHA-256 `db5c0343a2c21d7ffbd64ac06a1a936aa4c32e2dc35f11f4e988008ddccd3d42`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 177

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

