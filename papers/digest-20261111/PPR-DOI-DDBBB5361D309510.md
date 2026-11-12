---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DDBBB5361D309510
title: "From Search to Decision: How Post-Training Shapes Information-Seeking Capabilities in Large Language Models"
authors: ["Haohang Huang", "Xuan Lu", "Mingjin Kuai", "Yuxuan Zhang", "Wei Ji", "Haiyang Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.14149"
doi_type: arxiv-repository-doi
arxiv: "2611.14149v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14149"
latest_url: "https://arxiv.org/abs/2611.14149"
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
categories: ["cs.IR"]
primary_category: "cs.IR"
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "585578961c6b925a7cf7f01b86d09dc4490334e24bc2346ee100f7a8463e6ed4"
arxiv_abs_html_sha256: "d2b3bbcb3d3426e522247599705c91a82aa8c04aab5daac0ed35428603f6a4ab"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# From Search to Decision: How Post-Training Shapes Information-Seeking Capabilities in Large Language Models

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

- `Digest: November 11`; ledger line 235; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **From Search to Decision: How Post-Training Shapes Information-Seeking Capabilities in Large Language Models** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): This survey reports no new experiments: it organizes post-training for information seeking around six capabilities and finds documented gains for retrieval routing, query refinement, multi-tool exploration, evidence-grounded reasoning and budget-aware search, with behavioural evidence varying by capability. It treats prospective retrieval utility, coordinating capabilities and adapting to unfamiliar retrieval environments as open. ([full text](https://arxiv.org/pdf/2611.14149v1))
- `Digest: November 11` relevance and boundary cell (verbatim): It gives 9D a way to separate a decision-level proxy from the target behaviour, but as a survey it supplies no reusable estimator and no matched comparison. ([full text](https://arxiv.org/pdf/2611.14149v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The survey reports gains in five of the six capabilities but flags uneven behavioural evidence. — retrieval routing, query refinement, multi-tool exploration, evidence-grounded reasoning and resource-aware search, with evidence scope varying. (p. 1): "Existing studies report gains in retrieval routing, query refinement,
multi-tool exploration, evidence-grounded reasoning, and resource-aware search, although
the scope of behavioral evidence varies across
capabilities."
- Its central claim is that measurement alignment bounds how specific a supported conclusion can be. — behavioural learning measurable across capabilities; specificity set by the measurement-target correspondence. (p. 7): "The central finding is therefore that behavioral learning is increasingly measurable across
capabilities, with the correspondence between measurement and target behavior determining the specificity of the supported conclusion."
- It separates support detection from source reliability. — agreement with a passage is not evidence that the passage is reliable. (p. 3): "detecting agreement with a retrieved passage is
not equivalent to establishing the reliability of that
passage."
- It defines retrieval utility as model-specific benefit net of acquisition cost. — retrieval utility concerns model-specific benefits and acquisition costs. (p. 2): "In contrast, retrieval
utility concerns model-specific benefits and acquisition costs (Zhang et al., 2025a; Wu et al., 2026b)."
- Prospective valuation of unavailable evidence remains an open problem. — anticipating the value of unavailable evidence under changing costs and source quality. (p. 9): "learning to anticipate the value of unavailable evidence under changing costs and source
quality remains challenging"
- It recommends complementing end-task scores with observable behavioural measures. — retrieval decisions, evidence coverage, support judgments or search efficiency. (p. 8): "First, capability-specific
measures should complement end-task performance with observable behaviors, such as retrieval
decisions, evidence coverage, support judgments,
or search efficiency"

- Boundary (search pipeline): It reports no experiment and no measurement of its own, so it cannot establish that any post-training method improves a capability under matched budgets, nor that the six-capability decomposition is exhaustive or that the evaluation protocols it proposes would change a training decision.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14149v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14149
- Versioned PDF: https://arxiv.org/pdf/2611.14149v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14149 (captured bytes SHA-256 `585578961c6b925a7cf7f01b86d09dc4490334e24bc2346ee100f7a8463e6ed4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 235

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

