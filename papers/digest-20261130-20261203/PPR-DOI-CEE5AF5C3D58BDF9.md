---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CEE5AF5C3D58BDF9
title: "Recovering LoRA Adapter Weights from Log-Probabilities"
authors: ["Xujun Che", "Xi Niu", "Haopeng Zhang", "Depeng Xu"]
year: 2026
doi: "10.48550/arxiv.2612.00549"
doi_type: arxiv-repository-doi
arxiv: "2612.00549v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00549"
latest_url: "https://arxiv.org/abs/2612.00549"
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
categories: ["cs.LG", "cs.CL", "cs.CR"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b"
datacite_json_sha256: "70896bc43092eac55ab6a1ddc4e8f82805a6dcb3e3419b022433f68ce39315fb"
arxiv_abs_html_sha256: "163a76158db337cb5dbfb7855dab3aa89320380a70838bc29e889403a0e39a3f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Recovering LoRA Adapter Weights from Log-Probabilities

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

- `Digest: November 30–December 3`; ledger line 438; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Recovering LoRA Adapter Weights from Log-Probabilities** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Using only legal-token prompts and public base weights, a two-token chain recovers all 12 layers' query and value LoRA increments in GPT-2 small to relative Frobenius errors of at most 3.0 × 10−8 (rank 1, 10/10 adapters, 5,000–20,000 queries) and 3.6 × 10−7 (ranks 4 and 8, 5,000–23,000 queries) with double-precision fidelity rho <= 4.3 × 10−16, and extends to Llama-3.2-1B (1.3 × 10−5 query error, 8,500–12,000 queries) while proving a tight m >= d prompt lower bound. A direct multi-token fit bypasses top-20 and top-5 truncation to <= 9.6 × 10−13 error (10,500 and 40,500 queries) and achieves 1.06x redeployment noise on GPT-2 small under bf16 and vLLM serving despite 0.12–0.155 parameter error, whereas 10−3 nats of additive Gaussian noise breaks the two-token chain at 8.2 × 10−7–1.0 × 10−6 user distribution cost. ([full text](https://arxiv.org/pdf/2612.00549v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Demonstrates that full-distribution or even top-5 log-probability APIs expose fine-tuned Q/V LoRA weights rather than mere behavioural surrogates, showing that serving-precision rounding (bf16) and API noise rather than rank or small increment size govern weight secrecy. Scope is restricted to known rank and Q/V projections on GPT-2 small and Llama-3.2-1B adapters trained 300 steps on WikiText-2, with fp64 top-k direct fit tested on 1 adapter each, additive noise tested only on the two-token chain, and Llama-3.2-1B bf16 top-20 recovery using all-position log-probabilities and linearisation at the true increment. ([full text](https://arxiv.org/pdf/2612.00549v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- In GPT-2 small (d = 768), the m >= d query lower bound is tight in practice: recovery fails at m = 768 and succeeds at m = 784. — m = 784 achieves 3.4e-8 to 3.0e-7 error (p. 9): "The smallest m at which every layer has full rank is 777 or 778, and at m = 784 the adapters A1 to A5 are recovered, with εQ between 3.4×10−8 and 3.0×10−7 ."
- In fp64, the two-token chain recovers all 10 rank-1 GPT-2 small adapters to double-precision rounding fidelity. — epsilon_Q <= 3.0e-8, epsilon_V <= 2.4e-10, rho <= 1.7e-16 (p. 9): "With m = 1200 two-token prompts in the per-layer stage, the whole-block error is 0.5–3.0 × 10−8 for ∆Q and 0.4–2.4 × 10−10 for ∆V , and the clones reproduce the victims to ρ ≤ 1.7×10−16 , the rounding level of double precision."
- The direct fit on 16-token prompts recovers whole GPT-2 small adapters to the numerical floor even under top-20 and top-5 log-probability truncation. — epsilon 9.6e-13 (top-20, 10,500 queries), 5.3e-13 (top-5, 40,500 queries) (p. 2): "Prompts of 16 tokens expose the input-side factor through many keys at once, and a direct fit to such responses recovers whole adapters to the floor from top-20 and top-5 outputs."
- Adding 10^-3 nats of Gaussian noise defeats the two-token chain at minimal utility loss, though direct fit was not evaluated under additive noise. — sigma = 10^-3 nats, rho_def = 8.2e-7 to 1.0e-6 (p. 26): "Noise of 10−3 nats therefore stops the two-token chain, at a users’ cost of ρdef = 8.2 × 10−7 on this whole-adapter victim (8.2 × 10−7 to 1.0 × 10−6 over the three adapters of Table 2)."

- Boundary (search pipeline): Llama-3.2-1B bf16 top-20 recovery (3,000 queries) relied on prompt_logprobs (all positions), a deployment BOS token, and linearisation at the true increment rather than blind end-to-end optimisation. Top-20 and top-5 direct-fit experiments in fp64 tested only 1 rank-1 GPT-2 small adapter each. Attack assumes known rank r and modified projections (Q and V only, not K/O/MLP), and adapters were trained for only 300 steps on WikiText-2.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.00549v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.00549
- Versioned PDF: https://arxiv.org/pdf/2612.00549v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-17.xml` (SHA-256 `72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00549 (captured bytes SHA-256 `70896bc43092eac55ab6a1ddc4e8f82805a6dcb3e3419b022433f68ce39315fb`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00549.html` (SHA-256 `163a76158db337cb5dbfb7855dab3aa89320380a70838bc29e889403a0e39a3f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 438

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
