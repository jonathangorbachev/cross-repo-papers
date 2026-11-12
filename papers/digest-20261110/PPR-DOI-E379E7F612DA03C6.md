---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E379E7F612DA03C6
title: "A Geometric Theory for Nonequilibrium Transformer Dynamics"
authors: ["Aythami Bethencourt de León", "Darryl D. Holm"]
year: 2026
doi: "10.48550/arxiv.2611.10691"
doi_type: arxiv-repository-doi
arxiv: "2611.10691v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10691"
latest_url: "https://arxiv.org/abs/2611.10691"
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
categories: ["cs.LG", "math-ph", "math.PR", "nlin.AO", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a"
datacite_json_sha256: "dbd1bfbdc0472e5a189b870f3ac7e98e15c47fc79a060e8e0d088dc6249e2319"
arxiv_abs_html_sha256: "60be510f65569d622599d6cbc0aa1eba2d245a63f42e44849eb384e711c1075a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# A Geometric Theory for Nonequilibrium Transformer Dynamics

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

- `Digest: November 10`; ledger line 474; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **A Geometric Theory for Nonequilibrium Transformer Dynamics** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper proves that at fixed token representations the softmax matrix is the unique minimiser of an attention free energy and that, under a prescribed feature path, attention is the softmax of exponentially filtered scores with memory time 1/(gamma tau), so the equilibrium is exact rather than approximate. Coupling the same energy to Hamiltonian feature dynamics gives dH/dt = -gamma \|\|grad F\|\|^2 <= 0 and global well-posedness for the three coupled systems, so the construction is a conservative-dissipative split with a dissipation law, not a trained architecture. ([full text](https://arxiv.org/pdf/2611.10691v1))
- `Digest: November 10` relevance and boundary cell (verbatim): For 9D this is the cleanest statement that a softmax read is the exact minimiser of a free energy with an entropic term, which justifies treating a softmax or vMF read as an energy-descent step and tells you the read rule's implicit payoff through its replicator form. It is a fixed-parameter, single-head, finite-N analysis with no training and no data, so it says nothing about whether attention memory of this form improves any measured learner. ([full text](https://arxiv.org/pdf/2611.10691v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- At fixed token representations the softmax matrix is the unique free-energy minimiser and every positive attention trajectory converges to it — Proposition 2.4 and Corollary 4.8; holds for any fixed X and any temperature tau > 0, with the free-energy gap equal to tau times the summed row Kullback-Leibler divergence from softmax (Eq. 2.3) (p. 1): "At fixed token representations, we prove that the softmax matrix is the unique free-energy minimiser and that every positive attention trajectory converges to it."
- Attention evolving under the Fisher-Rao gradient flow is the softmax of exponentially filtered scores, so it carries memory of past scores — memory time 1/kappa = 1/(gamma tau); the initial logits and the past target logits carry weights summing to e^(-kappa t) + 1 - e^(-kappa t) = 1, and averaging happens in logit space before the softmax (p. 17): "Thus this model computes the softmax of exponentially filtered scores, with memory time 1/κ = 1/(γτ )."
- The log-odds error obeys a linear tracking equation, giving an explicit bound against the instantaneous softmax and sufficient conditions for asymptotic agreement — E-dot + kappa E = -h-dot, so the log-odds error is bounded by e^(-kappa t)||E(0)|| plus the discounted integral of the target's log-odds derivative; if that derivative tends to zero the attention matrix converges to the instantaneous softmax in Frobenius norm, and if h has a limit both converge to the same matrix (p. 17): "If ḣ(t) → 0 as t → ∞, then E(t) → 0 and ∥A(t) − A∗ (X(t))∥F → 0."
- Free energy and total row-wise relative entropy decrease strictly along the flow whenever attention is away from softmax — at fixed features dF/dt = -gamma ||grad F||^2 in the Fisher-Rao metric and d/dt sum_i D_KL(a^(i)||a*^(i)) = -(gamma/tau)||grad F||^2 (Eqs. 4.9-4.10); the dissipation rate is gamma times the sum of row variances of the marginal free-energy costs (p. 19): "Both the free energy and this total relative entropy have strictly negative derivatives whenever A(t) ̸= A∗ (X0 )."
- Coupling attention relaxation to Hamiltonian feature dynamics through one energy yields a conservative-dissipative split with an energy-dissipation law — H(X,P,A) = ||P||^2_F/(2m) + F(A;X); the Poisson bracket moves (X,P) conservatively while the Fisher-Rao flow in A dissipates H, so dH/dt = -gamma ||grad F||^2 <= 0 (Proposition 5.1), and all three coupled systems are globally well-posed (Theorem 5.4) (p. 25): "The canonical Poisson bracket governs the conservative evolution of (X, P ), while the Fisher–Rao gradient flow in A dissipates the total Hamiltonian."

- Boundary (search pipeline): Does not establish that trained Transformers implement this relaxation: the feature path is prescribed or generated by an assumed Hamiltonian, no parameters are learned, and layer normalisation, multiple heads and the feed-forward path are omitted. The tracking and convergence results are statements about the flow at fixed parameters, so they cannot be read as claims about representation learning or about a trained model's behaviour. No experiment tests whether the memory time 1/(gamma tau) matches any real network.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10691v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10691
- Versioned PDF: https://arxiv.org/pdf/2611.10691v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-20.xml` (SHA-256 `c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10691 (captured bytes SHA-256 `dbd1bfbdc0472e5a189b870f3ac7e98e15c47fc79a060e8e0d088dc6249e2319`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 474

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

