---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D2890EBFC350C51B
title: "Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation"
authors: ["Vitória Barin-Pacela", "Shruti Joshi", "Isabela Camacho", "Simon Lacoste-Julien", "David Klindt"]
year: 2026
doi: "10.48550/arxiv.2603.28744"
doi_type: arxiv-repository-doi
arxiv: "2603.28744v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2603.28744"
latest_url: "https://arxiv.org/abs/2603.28744"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: Proceedings of the 42nd Conference on Uncertainty in Artificial Intelligence, PMLR 337:364-412, 2026"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5"
datacite_json_sha256: "6c529fcd0dc68c812cb6c64dac4f24a6bd66e1358d8cec5d95a3329ea27db35e"
arxiv_abs_html_sha256: "09dd4e0b91dc77cbe1ad7f238a505c25e18c8b977110a243dcecfdcba22530fa"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation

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

- `Digest: October 7–8`; ledger line 442; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Under synthetic superposition an oracle (ground-truth-dictionary FISTA) stays near-perfect (MCC >= 0.95, OOD accuracy ~0.97) at all scales while SAE codes show no consistent advantage over probing raw activations, and swapping the SAE encoder for FISTA on its own frozen dictionary does not close the gap; on real activations DL-FISTA beats the raw-activation probe 92.38 vs 92.21 on Pythia-70M but by only a small, seed-consistent margin. ([full text](https://arxiv.org/pdf/2603.28744v2))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It gives 9D a direct comparator for SAE/probe-based representations and reusable dictionary-vs-inference controls, separating representability, recoverability and downstream outcome. The OOD claim is demonstrated only on a known linear generative model and the real-activation test is in-distribution, so the cause of real SAE failures is not proven. ([full text](https://arxiv.org/pdf/2603.28744v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Per-sample inference cannot rescue a bad SAE dictionary; the oracle shows the problem is solvable — oracle near-perfect; frozen-dictionary FISTA does not close the gap (p. 1): "encoder with per-sample FISTA on the same dictionary does not close the gap. An oracle baseline"
- Linear recovery needs far more activation dimensions than nonlinear recovery — ~920 vs ~20,000 dimensions (d_z=10^6, k=100) (p. 2): "nonlinear recovery requires only 𝑑 𝑦 ≈ 920 dimensions"
- Ground-truth-dictionary FISTA is near-perfect, so OOD failure is not inherent to superposition — MCC >= 0.95, OOD accuracy ~0.97 (p. 7): "near-perfect (MCC ≥ 0.95, OOD accuracy ≈ 0.97), confirming the problem is solvable at all scales."
- SAE codes do not beat probing raw activations at any scale — no consistent advantage (p. 7): "SAE codes offer no consistent advantage over probing raw"
- More data fixes the dictionary-learning gap but not the amortisation gap — DL-FISTA improves, SAEs plateau (p. 8): "More data closes the dictionary learning gap (DL-FISTA improves) but not the amortisation gap"
- On real LLM activations DL-FISTA is the only unsupervised method to beat the raw-activation probe — 92.38 vs 92.21 (Pythia-70M) (p. 9): "DL-FISTA is the only unsupervised method to exceed rawactivation probing (92.38 ± 0.07 vs. 92.21 ± 0.16), a small"

- Boundary (search pipeline): It does not establish that real LLM SAE OOD failures are caused by dictionary learning (that is shown only in the synthetic controlled setting), does not provide a compositional natural-text benchmark, and does not deliver a scalable dictionary-learning method that outperforms SAEs at realistic scale - so it diagnoses the bottleneck rather than removing it.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2603.28744v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2603.28744
- Versioned PDF: https://arxiv.org/pdf/2603.28744v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-09.xml` (SHA-256 `82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.28744 (captured bytes SHA-256 `6c529fcd0dc68c812cb6c64dac4f24a6bd66e1358d8cec5d95a3329ea27db35e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 442

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

