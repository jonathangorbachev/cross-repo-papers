---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7EEFF792247EBF83
title: "Beyond Task Reward: A Controller-Restriction Protocol for Evaluating Embodiment-Dependent Competence"
authors: ["Siyuan Zhang"]
year: 2026
doi: "10.48550/arxiv.2610.07629"
doi_type: arxiv-repository-doi
arxiv: "2610.07629v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07629"
latest_url: "https://arxiv.org/abs/2610.07629"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "7375939de2764e2d5bdcd3701b614809bcb550aec49d6fd30402307cc09b8ecf"
arxiv_abs_html_sha256: "bf3c08508787440414603aae8a1c7a6abb742cb909d6a9ac99f9ba87ee9470bb"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Beyond Task Reward: A Controller-Restriction Protocol for Evaluating Embodiment-Dependent Competence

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

- `Digest: October 7`; ledger line 383; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Beyond Task Reward: A Controller-Restriction Protocol for Evaluating Embodiment-Dependent Competence** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): The paper reports that task reward explains only 39%, 33% and 10% of restricted-control competence variance and that geometry does not predict it, yet the score is reliable across restarts (ICC(2,k) = 0.956-0.986) and family-sensitive (Spearman 0.50-0.63; reward-matched pairs reverse). As a search objective it improved competence in 3 of 5 runs against a pre-registered bar of 4; as post-search screening it always chose a different body at a task-reward cost of at most 0.10, with that body more competent under the held-out family in 6 of 8 runs (C3'). ([full text](https://arxiv.org/pdf/2610.07629v1))
- `Digest: October 7` relevance and boundary cell (verbatim): A measurement-validity template: the reported objective misses the property, rankings depend on the declared evaluator family, and pre-registered reliability and noise-floor checks bound what a score can support. Simulation-only co-design with a missed pre-registered search bar limits direct transfer, but the protocol discipline does not. ([full text](https://arxiv.org/pdf/2610.07629v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Task reward explains only a minority of restricted-control competence variance and geometric descriptors do not predict it under run-grouped cross-validation. — 39%, 33% and 10% of the variance (p. 5): "Across all
874 measured morphologies, competence correlates with task
reward at Pearson 0.63, 0.57 and 0.32 on Walker, Carrier and
DownStepper, so task reward accounts for 39%, 33% and
10% of the variance."
- The measurement is reliable across optimizer restarts. — ICC(2,k) = 0.982, 0.956, 0.986 vs pre-registered floor 0.80 (p. 4): "averaged over three restarts, the intraclass correlation
ICC(2, k) [26] is 0.982, 0.956 and 0.986 on Walker, Carrier
and DownStepper against a pre-registered floor of 0.80"
- Rankings depend on the declared family: ID-phased and position-phased families agree at only Spearman 0.50-0.63 and reverse individual reward-matched pairs. — Spearman 0.50, 0.53, 0.63; 874 morphologies (p. 4): "across all 874 morphologies
they agree at only 0.50, 0.53 and 0.63, and they reverse
individual reward-matched pairs."
- As a second search objective at a fixed generation budget, the axis improved competence at matched task reward in 3 of 5 paired runs, short of the pre-registered bar of 4; task reward was not non-inferior. — 3 of 5 runs vs bar of 4; paired median +0.72 (p. 6): "The multi-objective arm improved in 3 of 5 runs (Table I),
against a bar of 4, with a paired median of +0.72 where both
arms are defined."
- Used after a reward-only search to choose within its top task-reward band, the axis selected a different body in all 8 runs offering a choice, at a cost of at most 0.10 reward units. — different body in all 8 runs; cost at most 0.10 (median 0.01) (p. 7): "Where screening applies it always picks a different body
(Table II), at a task-reward cost of at most 0.10 (median 0.01)
inside a band that allows about 0.5."
- In 6 of 8 runs the screened body also scored higher under a held-out family that cannot reduce to the declared one (C3'), and 7 of 8 under C3. — C3: 7/8 (median +1.37); C3': 6/8 (median +1.32) (p. 7): "under C3 it is more competent
in 7 of 8 runs (median +1.37), and under C3′ , which cannot
reduce to C2, in 6 of 8 (median +1.32)."

- Boundary (search pipeline): Does not establish hardware or buildability relevance (no prototype; simulation physics fixed); does not show competence-driven search outperforms reward-only search (the pre-registered bar was missed); quantified properties apply only to EvoGym soft-robot locomotion under one algorithm and small run counts.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.07629v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.07629
- Versioned PDF: https://arxiv.org/pdf/2610.07629v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07629 (captured bytes SHA-256 `7375939de2764e2d5bdcd3701b614809bcb550aec49d6fd30402307cc09b8ecf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 383

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

