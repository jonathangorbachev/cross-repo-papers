---
type: paper
provenance: external-literature
paper_id: PPR-DOI-38A5A8A1C29FAAE0
title: "Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction"
authors: ["Yunzhe Wang", "Mesut Erhan Unal", "Sheng Zhang", "Shabnam Ghadar", "Peng Tang"]
year: 2026
doi: "10.48550/arxiv.2611.10439"
doi_type: arxiv-repository-doi
arxiv: "2611.10439v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10439"
latest_url: "https://arxiv.org/abs/2611.10439"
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
categories: ["cs.CL", "cs.AI", "cs.LG", "cs.MA"]
primary_category: "cs.CL"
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
arxiv_api_bytes_sha256: "c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a"
datacite_json_sha256: "afab60c6c98944dc5a39e3350bfd985dab79a51c2799842e655d1ad1af2b6bcc"
arxiv_abs_html_sha256: "776c3842a53541defaf1aa953be1741e6bbdb0b203a6f8fe83079a3b87154ab8"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction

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

- `Digest: November 10`; ledger line 172; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Who Remembers What? Multi-Granularity Memory Extraction for Multi-User, Multi-Agent Interaction** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Four-scope memory with store review reaches 89.8% pass rate against 72.0% with no memory (+16.3 points) while retaining 89% of preferences, whereas a global-only store reaches 85.5% (+11.5) but retains 11%, and the gain is not merely more context: at 10k characters per scope the system delivers 23k per task, under 60% of global-only, and still gains 13.1 against 11.5 points. Privacy probes find a planted private fact in a forbidden scope in at most 0.02% of cases, although agents open a planted file in 11-26% of attempts. ([full text](https://arxiv.org/pdf/2611.10439v1))
- `Digest: November 10` relevance and boundary cell (verbatim): The useful object is the write-side scope decision: each lesson carries a generalization scope and a disclosure boundary, and a single-scope store cannot serve both utility and personalisation, which is the same trade-off a 9D memory faces when it decides how far a written experience may generalise. Privacy is measured against planted synthetic facts in a benchmark the same authors built, over five to 100 synthetic users and seven harnesses, so the leak rate is not a deployment estimate. ([full text](https://arxiv.org/pdf/2611.10439v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Store review raises the evolution gain for both writers — 15.3 to 16.3 points (LLM writer), 12.8 to 14.0 (agentic); agentic preference retention 80% to 86% (p. 7): "Store review improves both writers, raising ∆ from 15.3 to 16.3 points with the LLM writer and from 12.8 to 14.0 with the agentic writer, lifting the agentic writer’s preference retention from 80% to 86%"
- With held-out learning frozen, only the full four-scope store keeps both utility and preferences — 84-90% retention against a 99% restatement ceiling; a shuffled user's memory retains about a quarter (p. 8): "All scopes together retain 84-90% after review, near the 99% of restating the preferences, whereas a shuffled user’s memory retains about a quarter at the same pass rate."
- Forbidden-scope placement of planted private facts under the four-scope design — none in about 18k probes for three of four variants; review removes the agentic writer's 4 violations (p. 7): "three of its four variants place none in a forbidden scope in about 18k probes each, and the memory store review removes the agentic writer’s 4 violations."
- Removing the global scope costs the most utility and cross-user transfer — delta 15.3 to 9.0 points; cross-only delta 13.0 to 4.6 (p. 8): "On utility, removing G LOBAL causes the largest drop, cutting ∆ from 15.3 to 9.0 points and ∆cross from 13.0 to 4.6."
- Scope probes show the agent and pair scopes are not redundant when the context is crowded — without AGENT crowd pass 89% to 40% and spillover 44% to 67%; without PAIR leak 22% to 95% (p. 8): "89% to 40% and spillover rises from 44% to 67%; without PAIR, leak rises from 22% to 95%."
- On tasks no pair had attempted before, under random assignment — +10.1 points versus +5.5 for global-only (p. 8): "On these, M IX UA gains 10.1 points (p < 10−7 ), nearly twice the 5.5 of G LOBAL-only, with the gap widening over rounds"

- Boundary (search pipeline): It establishes that four scopes beat any single scope on utility and preference retention at the same time in a five-user, seven-agent synthetic population on coding-agent benchmarks, not that scope learning generalises to organisational hierarchies, to audiences between one and all, or to adversarial contributors. The privacy result is measured with planted facts in a benchmark the authors built, and deletion, consent and defence against deliberately misleading lessons are not evaluated.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10439v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10439
- Versioned PDF: https://arxiv.org/pdf/2611.10439v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-20.xml` (SHA-256 `c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10439 (captured bytes SHA-256 `afab60c6c98944dc5a39e3350bfd985dab79a51c2799842e655d1ad1af2b6bcc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 172

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

