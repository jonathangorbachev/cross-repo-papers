---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2417F958EDCD7E5F
title: "No finite rulebook can certify every safe program: an impossibility theorem for gatekeeping AI agents"
authors: ["Tomas Perez-Acle"]
year: 2026
doi: "10.48550/arxiv.2611.13367"
doi_type: arxiv-repository-doi
arxiv: "2611.13367v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13367"
latest_url: "https://arxiv.org/abs/2611.13367"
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
categories: ["cs.AI", "cs.CR"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "fb0979984e804322195fe082996d45ac6e8d9816af55a0f4bd38bd91fee184f8"
arxiv_abs_html_sha256: "f340c57ed00e2df9538e9ef4fefbce80350dccf23d77285d5e47c55019d5f5eb"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# No finite rulebook can certify every safe program: an impossibility theorem for gatekeeping AI agents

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

- `Digest: November 11`; ledger line 355; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **No finite rulebook can certify every safe program: an impossibility theorem for gatekeeping AI agents** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper proves that no pair of checkable rulebooks is exact for safety, confidentiality or response - violations of a prohibition are confirmable while compliance is not, neither side of confidentiality or response is, and every sound rulebook of n bits omits a compliant plan of n + O(1) bits. In 2.2 million random register-machine programs only 1.6% are unsafe, yet the horizon-8 safety test wrongly permits 0% of unsafe programs at length 4 and 30.2% at length 24, while the bounded confidentiality test wrongly forbids 0.03% to 0.37% of compliant programs for horizons of at least 64 and that error never declines. ([full text](https://arxiv.org/pdf/2611.13367v1))
- `Digest: November 11` relevance and boundary cell (verbatim): This is a design rule for gatekeeping decisions - write the requirement in confirmable form, accept a separator that omits some compliant plans, or move enforcement to execution at a cost near the whole budget - and it bounds what a 9D safety monitor can claim about 'never' and 'eventually' properties. It is a worst-case computability result over idealised unbounded programs with a specified forbidden event standing in for harm, so it gives no prevalence of adversarial plans, no probability of harm, and no measurement of any learner. ([full text](https://arxiv.org/pdf/2611.13367v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- No pair of checkable rulebooks is exact for any of the three norms. — Theorem 1: safety, confidentiality and response all fail two-sided exact closure (p. 8): "Consequently no pair of checkable rulebooks is exact for any of the three norms."
- For a prohibition the failure is one-sided, and for confidentiality and response neither side can be certified. — Fsaf confirmable; Psaf, Pconf, Fconf, Presp and Fresp not confirmable (p. 8): "prohibitive rulebook can be exact but no permissive one can; for confidentiality and response, no
rulebook on either side can."
- Every sound rulebook omits a compliant plan about its own size. — n-bit rulebook omits a compliant plan of n + O(1) bits (Proposition 3.10) (p. 1): "show that any sound rulebook of n bits omits a compliant program of about n bits."
- Only a small minority of random programs are unsafe. — 1.6% unsafe (1.4%-1.9% per length) over 200,000 programs at each length L = 4 to 24 (p. 17): "Only 1.6% of random programs
are unsafe (between 1.4% and 1.9% per length)."
- The bounded safety test's false-permission rate grows with program length. — at H = 8: 0% of unsafe programs wrongly permitted at L = 4, 30.2% at L = 24 (p. 17): "wrongly permits at H = 8 rises monotonically from 0% at L = 4 to 30.2% at L = 24"
- The bounded confidentiality test's false-prohibition rate never declines with horizon. — 0.03% (L = 4) to 0.37% (L = 22-24) of compliant programs for all H >= 64 (p. 17): "wrongly forbids does not decrease with the horizon: for all H ≥ 64 it stays between 0.03% (L = 4)"

- Boundary (search pipeline): It does not claim that finite norms are impossible, that deployed agents fail, or that gatekeeping is hopeless; the theorems are worst-case statements about idealised unbounded programs, and the simulation only bounds the typical case for one uniform distribution of small programs. Applying the result to a real agent requires answering the paper's three questions (universal code, behaviour-judging norm, machine-checkable evidence) for that agent, which the paper does not do for any deployed system.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13367v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13367
- Versioned PDF: https://arxiv.org/pdf/2611.13367v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13367 (captured bytes SHA-256 `fb0979984e804322195fe082996d45ac6e8d9816af55a0f4bd38bd91fee184f8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 355

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

