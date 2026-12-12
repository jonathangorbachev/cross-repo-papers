---
type: paper
provenance: external-literature
paper_id: PPR-DOI-83B4944B5BAD0FB9
title: "MIKASA-Robo-VLA: Benchmarking Memory in VLA Models for Long-Horizon Manipulation"
authors: ["Egor Cherepanov", "Nikita Kachaev", "Aleksandr I. Panov", "Alexey K. Kovalev"]
year: 2026
doi: "10.48550/arxiv.2610.00604"
doi_type: arxiv-repository-doi
arxiv: "2610.00604v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.00604"
latest_url: "https://arxiv.org/abs/2610.00604"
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
categories: ["cs.LG", "cs.AI", "cs.RO"]
primary_category: "cs.LG"
digest_date: October 2
digest_section: "Memory and continual learning"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "37d12223dc0c6a0abc72eab4978195494351bb5ae6c5fe9c4aa67ad7e80d82dc"
datacite_json_sha256: "472501ed7fa9d264d6c326567d87856fd45c9102f8f9273c98d06670fee9a52f"
arxiv_abs_html_sha256: "4996a5f262b7128f1194f5396ac7177b0e4d3aa8c805d7b0e63a800a0162ab45"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# MIKASA-Robo-VLA: Benchmarking Memory in VLA Models for Long-Horizon Manipulation

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 2; section: Memory and continual learning; priority: P2; review depth: abstract level by digest author
- Digest title: MIKASA-Robo-VLA: Benchmarking Memory in VLA Models for Long-Horizon Manipulation
- Version/evidence cell: v1; abstract
- Digest finding: MIKASA-Robo-VLA supplies 90 language-conditioned manipulation tasks, including 10 reactive controls, with hidden task-relevant cues in memory-dependent tasks. ([arXiv abstract](https://arxiv.org/abs/2610.00604)) The abstract reports 22,500 oracle trajectories but evaluates its no-history reference VLA on only 14 tasks, explicitly noting that Long-split difficulty is confounded by open-loop chunking and represented memory types. ([arXiv abstract](https://arxiv.org/abs/2610.00604))
- Digest relevance and boundary: Useful benchmark coverage for cue absence, instruction following and memory type rather than a single aggregate memory score. ([arXiv abstract](https://arxiv.org/abs/2610.00604)) Do not count all 90 tasks as evaluated baseline evidence or attribute the reference failure solely to insufficient memory; match action chunking and include reactive controls. ([arXiv abstract](https://arxiv.org/abs/2610.00604))

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.00604
- Versioned PDF: https://arxiv.org/pdf/2610.00604v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `37d12223dc0c6a0abc72eab4978195494351bb5ae6c5fe9c4aa67ad7e80d82dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.00604 (captured bytes SHA-256 `472501ed7fa9d264d6c326567d87856fd45c9102f8f9273c98d06670fee9a52f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 355

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

