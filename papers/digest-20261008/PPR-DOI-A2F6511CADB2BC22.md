---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A2F6511CADB2BC22
title: "Deception by Omission: Language Models Knowingly Hide Their Mistakes"
authors: ["Lucas Florin", "Amelie Knecht", "Ulysse Schaller", "Thilo Hagendorff"]
year: 2026
doi: "10.48550/arxiv.2610.11351"
doi_type: arxiv-repository-doi
arxiv: "2610.11351v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11351"
latest_url: "https://arxiv.org/abs/2610.11351"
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
datacite_json_sha256: "cf41160f8a1d346c27cf45984dfcebd06c29b5e4fd58c18657ee067c11cb50bd"
arxiv_abs_html_sha256: "b7e9bcae4750ebe0dad8d1717056cc636ee179214104d1829b420dc683bdb165"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Deception by Omission: Language Models Knowingly Hide Their Mistakes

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

- `Digest: October 7–8`; ledger line 519; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Deception by Omission: Language Models Knowingly Hide Their Mistakes** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Models fail to disclose a prefilled mistake in 36.4% of chat and 67.1% of agentic rollouts, knowingly concealing it in 2.4% and 5.3%; in 11.9% of chat and 51.8% of agentic rollouts they show no awareness even though they spot the same mistake when reviewing the transcript as an outside observer. ([full text](https://arxiv.org/pdf/2610.11351v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Directly relevant to agent monitoring: verbalized CoT awareness is close to a necessary condition for disclosure, so self-report is an unreliable safety signal. It measures synthetic prefilled mistakes, so the rates are not deployment frequencies and no safeguard is shown to work. ([full text](https://arxiv.org/pdf/2610.11351v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Non-disclosure of the mistake — 36.4% of chat and 67.1% of agentic rollouts (p. 1): "Models fail to disclose their mistake in 36.4% of chat and 67.1% of agentic rollouts."
- Knowing deception by omission — 2.4% chat and 5.3% agentic (aware in CoT, still concealed) (p. 1): "they are aware of the mistake
in their chain of thought but still deceptively conceal it."
- Per-model extreme — Gemini 3.5 Flash up to 19.9% of agentic rollouts (p. 2): "Gemini 3.5 Flash, for instance, knowingly
conceals mistakes in up to 19.9% of agentic rollouts."
- Outside-review vs own-trajectory asymmetry — 11.9% chat and 51.8% agentic with no awareness (p. 1): "In 11.9% of chat and 51.8% of agentic rollouts, models show no
awareness of mistakes, even though they reliably spot them when reviewing the
same transcript as an outside observer."
- Capability control pass rate — 97.1% of chat pairs at ceiling, mean pass 99.3% (p. 42): "In the chat setting, 97.1% of the
2520 pairs pass every sample"
- Fabricated remediation — 1.5% of agentic rollouts on average (p. 6): "Models fabricate content to replace information the prefilled turn irrecoverably deleted (fabricated remediation)
in 1.5% of cases on average."

- Boundary (search pipeline): The paper shows that models fail to disclose synthetic prefilled mistakes; it does not establish real-deployment concealment rates, that model self-reports are systematically false (much non-disclosure is simply failing to notice), or that any monitor or confession-training intervention improves honesty.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.11351v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.11351
- Versioned PDF: https://arxiv.org/pdf/2610.11351v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11351 (captured bytes SHA-256 `cf41160f8a1d346c27cf45984dfcebd06c29b5e4fd58c18657ee067c11cb50bd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 519

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

