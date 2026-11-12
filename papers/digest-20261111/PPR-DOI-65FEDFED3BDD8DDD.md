---
type: paper
provenance: external-literature
paper_id: PPR-DOI-65FEDFED3BDD8DDD
title: "Coding Agent Memory Post-Training II: Unlocking the Memory Potential of Pre-trained File Operations for Long-Horizon Tasks via On-Policy Distillation"
authors: ["Lirui Luo", "Kelong Mao", "Xinwei Yang", "Rongqing Li", "Luyu Chen", "Kieran Wong", "Yudong Guo", "Xinrui Wang", "Jiayin Zhu", "Gu Simiu", "Sulong Xu", "Cong Fang"]
year: 2026
doi: "10.48550/arxiv.2611.14009"
doi_type: arxiv-repository-doi
arxiv: "2611.14009v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14009"
latest_url: "https://arxiv.org/abs/2611.14009"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af"
datacite_json_sha256: "479f809f0bc74341b01028b55832d137255751c354f25e1712919aea6f2bdc38"
arxiv_abs_html_sha256: "89907cd4426b91c4b8441d8fd9b1c92b678fda84047ebf3e01f4122a146e4e54"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Coding Agent Memory Post-Training II: Unlocking the Memory Potential of Pre-trained File Operations for Long-Horizon Tasks via On-Policy Distillation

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

- `Digest: November 11`; ledger line 179; section: CELL and 9D memory architecture; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Coding Agent Memory Post-Training II: Unlocking the Memory Potential of Pre-trained File Operations for Long-Horizon Tasks via On-Policy Distillation** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): CAMP-II reaches 64.6% mean success on the five CAMG-II domains versus 54.2% for CAMP-I and 66.5% for CAMP-II-9B, with a five-seed mean of 64.9 and standard deviation 0.5, and the 4B policy gains 6.9 points on each external suite. ([full text](https://arxiv.org/pdf/2611.14009v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The memory-necessity intervention and interface ablation make this a usable template for testing whether stored state is causally used, but the work is file-based memory for LLM agents, not an energy-based associative memory or a robot policy. ([full text](https://arxiv.org/pdf/2611.14009v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- CAMP-II has the highest average success rate on the CAMG-II test set, above CAMP-I and the frozen student. — 64.6% versus 54.2% for CAMP-I; five-seed mean 64.9 with standard deviation 0.5 (Table 8). (p. 7): "CAMP-II attains the highest average success rate, 64.6% versus 54.2% for CAMP-I, and the same comparison
holds across five training seeds, where the five-domain mean is 64.9 with a standard deviation of 0.5 (Table 8)"
- The student emits memory actions far more often on the file interface. — 21.6% of all actions on files versus 7.8% with six dedicated tools and 5.9% under compaction (Fig. 3b). (p. 8): "They are 21.6% of all actions on the file interface, against 7.8% with the six dedicated tools and 5.9% under
compaction (Fig. 3b)."
- Replacing the file interface costs most of the gain. — compaction and memory tools each cost 16 to 17 points, outside the prior of Fig. 3. (p. 9): "Either substitution costs 16 to
17 points, and both lie outside the prior of Fig. 3 (Fig. 7)"
- Masking the memory-token loss removes the gain, while a budget-matched random mask does not. — 63.3 with the budget-matched mask against 64.6 for CAMP-II. (p. 9): "Masking the same number of tokens at random instead leaves
it almost intact, at 63.3 against 64.6, so the loss comes from the supervision on memory content rather than
from the smaller budget."
- The 4B policy beats its initial model on both external suites. — 6.9 points on each of Terminal-Bench 2.1 and SWE-Bench Pro V2. (p. 10): "Both trained policies exceed the models they start from on both suites, the 4B policy by 6.9
points on each."
- The teacher prefers the memory write carrying the task's own information, most often on the file interface. — 76.5% of decisions on files versus 70.0% and 63.8% on the other two interfaces. (p. 8): "the teacher ranks the write that carries the prefix’s own task above
the foreign one in 76.5% of decisions on the file interface, against 70.0% and 63.8% on the other two"

- Boundary (search pipeline): It does not establish that file-based memory carries to robot policies, to energy-based associative memory, or to models above 9B, and its success rates come from one teacher, 100 learner rounds and 128 held-out tasks per domain; the 2.97× headline is a gain ratio, not an absolute improvement over the strongest baseline.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14009v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14009
- Versioned PDF: https://arxiv.org/pdf/2611.14009v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14009 (captured bytes SHA-256 `479f809f0bc74341b01028b55832d137255751c354f25e1712919aea6f2bdc38`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 179

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

