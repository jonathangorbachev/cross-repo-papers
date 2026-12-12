---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9A1C9296B0BC9C40
title: "Who Verifies the Verifier? Co-Evolving Inspectable Graders with Self-Improving Agents"
authors: ["Xing Zhang", "Guanghui Wang", "Yanwei Cui", "Ziyuan Li", "Wei Qiu", "Bing Zhu", "Peiyang He"]
year: 2026
doi: "10.48550/arxiv.2610.11464"
doi_type: arxiv-repository-doi
arxiv: "2610.11464v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11464"
latest_url: "https://arxiv.org/abs/2610.11464"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7"
datacite_json_sha256: "902845091c1b5922d961ee286e5b8ae3f043bf1ae7fb069866857cd021e2be65"
arxiv_abs_html_sha256: "c066f525515fe77bb0eb0761b5085d67ac7177c5d5054367403b508612baa248"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Who Verifies the Verifier? Co-Evolving Inspectable Graders with Self-Improving Agents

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

- `Digest: October 7–8`; ledger line 520; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Who Verifies the Verifier? Co-Evolving Inspectable Graders with Self-Improving Agents** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): On MBPP+ the evolved verifier reaches 0.625 +/- 0.050 held-out agreement vs 0.417 +/- 0.058 for its hand-authored seed, yet removing the anchor guards collapses it into a vacuous always-pass grader that passes 0.97-1.00 of everything while its skill co-loop scores as well as the anchored one; Double Ratchet retains 106%, 110% and 88% of the reference loop's lift. ([full text](https://arxiv.org/pdf/2610.11464v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct test that a co-evolved grader's validation cannot rest on downstream score, and of objective mismatch between the selection signal and task success. It is one model family and three task families, with the collapse demonstrated mainly on the softest-anchor task. ([full text](https://arxiv.org/pdf/2610.11464v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Evolved verifier vs its hand-authored seed (MBPP+) — 0.625 +/- 0.050 vs 0.417 +/- 0.058 held-out agreement (+0.21) (p. 6): "the evolved composition reaches 0.625 ± 0.050 held-out agreement against 0.417 ± 0.058
for the hand-authored seed composition it starts from, so the +0.21 is lift over static engineering
rather than over nothing."
- Guard ablation collapses the verifier — anchor guards removed -> vacuous always-pass grader (p. 1): "collapses the verifier into a vacuous always-pass grader,"
- Collapsed verifier still passes everything — passes 0.97-1.00 of everything it grades (p. 7): "the verifier passes 0.97–1.00 of everything it grades."
- Lift retention vs the reference loop — 106%, 110%, 88% on MBPP+, Spider, Report (p. 8): "Double Ratchet retains 106%, 110%, and 88% of the reference loop’s lift"
- Verifier agreement vs ground truth on Spider — 0.500 +/- 0.026, yet full reference lift retained (p. 8): "agrees with ground truth only at 0.500 ± 0.026 yet its co-loop retains the full reference lift,"
- Paired test is not significant once clustered — p = 0.12 peak, p = 0.21 final rounds (p. 6): "clustering those verdicts by task leaves p = 0.12 at peak and p = 0.21 at the final"

- Boundary (search pipeline): The paper establishes that under its anchored regime an evolved verifier retains lift and that task score fails to certify it; it does not show that anchor discipline is sufficient in general, that the evolved verifier beats ground truth, or that the findings transfer beyond Claude models and these three task families.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.11464v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.11464
- Versioned PDF: https://arxiv.org/pdf/2610.11464v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11464 (captured bytes SHA-256 `902845091c1b5922d961ee286e5b8ae3f043bf1ae7fb069866857cd021e2be65`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 520

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

