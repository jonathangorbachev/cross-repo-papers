---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD6605B0457FE72A
title: "Hypothesis Misalignment in ML Data-Use Auditing: When Statistical Guarantees Fail to Control False Accusations"
authors: ["Zonghao Huang", "Shaheer Abbasi", "Michael K. Reiter"]
year: 2026
doi: "10.48550/arxiv.2612.21343"
doi_type: arxiv-repository-doi
arxiv: "2612.21343v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21343"
latest_url: "https://arxiv.org/abs/2612.21343"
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
categories: ["cs.CR", "cs.LG"]
primary_category: "cs.CR"
digest_date: 2026-12-15
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "8e4f437fd0690346a563201950bfc2febefdcbf8c07b9413aa571bc65af5f09e"
arxiv_abs_html_sha256: "3f6a9f1825f36cd8e9c41cc2e2b6124a9030d1f88ea5c67c394ffc7807501ce8"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Hypothesis Misalignment in ML Data-Use Auditing: When Statistical Guarantees Fail to Control False Accusations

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

- `Digest: December 15`; ledger line 295; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Hypothesis Misalignment in ML Data-Use Auditing: When Statistical Guarantees Fail to Control False Accusations** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Formalizing evidentiary data-use auditing around protocol integrity, temporal precedence, and bounded false-detection probability, the paper defines hypothesis alignment beta and lower bound gamma in [0, 1] between the data-use null and a surrogate null, proving that a statistical bound alpha transfers to a worst-case false-detection bound of at most min {1, alpha + 1 - gamma} (nontrivial iff gamma > alpha, transferring directly to alpha at gamma = 1). Score-comparison-test-based and external-signal-test-based methods lack certified positive alignment and fall to pre-training false-claim attacks preserving protocol integrity and temporal precedence—reaching a 100% attack success rate in several settings far above the advertised bound—whereas randomness-violation-test-based methods achieve gamma = 1 with empirical false-detection rates consistent with their provable bounds (Sec. 6's empirical tables are omitted). ([full text](https://arxiv.org/pdf/2612.21343v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Essential evidentiary standard for training-data provenance, copyright disputes, and safety/compliance auditing: statistically significant p-values or e-values on a surrogate null do not control false accusations against innocent models unless hypothesis alignment is certified or false-detection probability is bounded directly. Sharp boundary: pages 8–18 are omitted from the provided text (leaving Sec. 6's empirical evaluation unseen), and a vacuous gamma = 0 bound reflects worst-case protocol-permitted inputs rather than implying a large actual false-detection probability. ([full text](https://arxiv.org/pdf/2612.21343v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Empirical summary of false-claim attacks against score-comparison and external-signal auditing methods lacking hypothesis alignment. — 100% attack success rate in several settings (p. 2): "In several settings, the attack success rate reached 100% and remained far above the advertised statistical bound."
- Randomness-violation-test-based auditing protocols achieve perfect hypothesis alignment under faithful execution, transferring their statistical guarantee directly. — perfect hypothesis alignment (gamma = 1) (p. 2): "Under faithful protocol execution, these methods achieve perfect hypothesis alignment, allowing their statistical guarantees to transfer directly to false-detection guarantees with the same bound."
- Boundary characterization of guarantee transfer under perfect alignment (gamma = 1) versus vacuous alignment (gamma = 0). — gamma = 1 exact transfer; gamma = 0 yields bound 1 (p. 7): "Under perfect hypothesis alignment (𝛾 = 1), the statistical bound transfers to the same false-detection bound. If only the vacuous lower bound 𝛾 = 0 can be certified, Eq. (14) yields only the trivial bound of 1."
- Statistical guarantees alone cannot bound false accusations without a sufficiently strong certified hypothesis-alignment bound. — trivial false-detection bound without alignment certification (p. 7): "In particular, our analysis shows that the statistical guarantee alone yields only a trivial false-detection bound unless a sufficiently strong hypothesis-alignment bound can be certified."

- Boundary (search pipeline): Pages 8–18 (containing Sec. 5.2, Sec. 6 empirical results, Sec. 7, references, and Appendices A–B.3) are omitted from the provided excerpt, preventing direct inspection of per-method false-claim success rates, victim models, and p-value/e-value distributions; protocol integrity relies on cryptographic commitments, public timestamping, and non-manipulable randomness external to the statistical test; and visible attack constructions assume the claimant can target an intended class label or select atypical auxiliary subsets (e.g., perplexity extremes).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21343v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21343
- Versioned PDF: https://arxiv.org/pdf/2612.21343v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21343 (captured bytes SHA-256 `8e4f437fd0690346a563201950bfc2febefdcbf8c07b9413aa571bc65af5f09e`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21343.html` (SHA-256 `3f6a9f1825f36cd8e9c41cc2e2b6124a9030d1f88ea5c67c394ffc7807501ce8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 295

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
