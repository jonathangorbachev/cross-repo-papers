---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3DD579D46C60C43E
title: "What Do Evaluations of LLM Defenses Report? An Audit of Papers on Jailbreak and Prompt Injection Defenses"
authors: ["Abrar Alotaibi", "Muhammad Shahid Jabbar", "Sadam Al-Azani", "Moataz Ahmed"]
year: 2026
doi: "10.48550/arxiv.2612.00254"
doi_type: arxiv-repository-doi
arxiv: "2612.00254v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00254"
latest_url: "https://arxiv.org/abs/2612.00254"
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
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b"
datacite_json_sha256: "1ece942910c16e829d4bd8b6b9182d2f5a57f2b628a31ed536012ec10f85b23b"
arxiv_abs_html_sha256: "59598d25500ff8c77ab2792948e8a478bb431692be58af6ac46ae387da513b02"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# What Do Evaluations of LLM Defenses Report? An Audit of Papers on Jailbreak and Prompt Injection Defenses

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

- `Digest: November 30–December 3`; ledger line 436; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **What Do Evaluations of LLM Defenses Report? An Audit of Papers on Jailbreak and Prompt Injection Defenses** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Auditing 217 included LLM jailbreak and prompt-injection papers across a census of arXiv papers with >=100 citations (101 evaluating a defense), a random arXiv sample below 100 citations (73), and a random Scopus-only sample (24), the authors find that 63%, 68%, and 96% of defense-evaluating papers test only against static attacks while only 16%, 11%, and 0% use attacks designed with the defense in mind. Across the same three groups, judge validation appears in only 32%, 32%, and 10% of papers with a validatable judgment, repeated runs are reported by only 26%, 22%, and 25%, highly cited papers do not clearly outperform the random sample on attacks, judging, or uncertainty, and at most 27% of applicable papers satisfy all reporting needs in any of three deployment scenarios. ([full text](https://arxiv.org/pdf/2612.00254v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides concrete empirical baselines showing that weak attack-adaptivity, judge-validation, and variance-reporting practices are endemic across both typical and highly cited LLM defense papers (even though highly cited papers more often state the attacker), motivating a nine-item reporting checklist. Sharp boundaries apply: the audit measures reported rather than unstated practices, relies on LLM-assisted extraction verified non-blindly by a single author (99.0% acceptance of 5,616 codes) with unverified two-pass negative screens beyond a 50-paper spot check (where 6 of 50 rejected records were judged eligible at screening and two met the inclusion rule on full reading), and omits Sections 4–7 (detailed breakdowns, intervals, year-matched 2025 comparisons, and checklist items) from the visible pages. ([full text](https://arxiv.org/pdf/2612.00254v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Sample sizes of included papers and defense-evaluating papers across the three audited groups — 217 included; 198 evaluate a defense (101, 73, 24) (p. 2): "The corpus contains 217 included papers, of which 198 evaluate at least one defense (101 highly cited, 73 in the arXiv random sample and 24 in the Scopus-only sample)."
- Prevalence of static-only attacks versus defense-aware attacks across the three groups — Static-only: 63%, 68%, 96%; Defense-aware: 16%, 11%, 0% (p. 2): "First, most papers in every group test their defense with static attacks only (63%, 68% and 96%), and an attack designed with the defense in mind appears in 16%, 11% and 0%."
- Prevalence of judge validation and repeated runs across the three groups — Judge validation: 32%, 32%, 10%; Repeated runs: 26%, 22%, 25% (p. 2): "Second, the measurement itself is rarely checked: among the papers whose success judgment could be validated, the authors validate it in 32%, 32% and 10%, and repeated runs are reported by 26%, 22% and 25% of all papers."
- Share of applicable papers meeting all reporting requirements in three deployment scenarios — <=27% of applicable papers (p. 2): "As a consequence, a paper that reports together everything that one deployment setting needs is rare: in three scenarios, such papers are at most 27% of the papers to which the scenario applies."

- Boundary (search pipeline): Pages 11–53 (covering Section 4 scale definitions, Section 5 detailed counts/Wilson and Newcombe intervals/2025 year-matched comparisons/defense-family breakdowns, Section 6 nine-item checklist details, and Section 7 full limitations) were omitted from the provided text, so detailed subgroup statistics and checklist criteria could not be directly verified; additionally, the study was not preregistered, 18 of 20 blind-review papers shared a folder with step-1 codes, and one Scopus-only eligible paper could not be retrieved.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.00254v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.00254
- Versioned PDF: https://arxiv.org/pdf/2612.00254v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-17.xml` (SHA-256 `72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00254 (captured bytes SHA-256 `1ece942910c16e829d4bd8b6b9182d2f5a57f2b628a31ed536012ec10f85b23b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00254.html` (SHA-256 `59598d25500ff8c77ab2792948e8a478bb431692be58af6ac46ae387da513b02`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 436

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
