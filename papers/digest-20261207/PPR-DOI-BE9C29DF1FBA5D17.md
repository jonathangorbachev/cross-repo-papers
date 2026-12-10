---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BE9C29DF1FBA5D17
title: "Rate, class, and the missing conserved quantity in language models"
authors: ["Ron Yellin Bergovoy", "Yaniv David", "Doron Gower"]
year: 2026
doi: "10.48550/arxiv.2612.07486"
doi_type: arxiv-repository-doi
arxiv: "2612.07486v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07486"
latest_url: "https://arxiv.org/abs/2612.07486"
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
categories: ["cs.LG", "cond-mat.stat-mech"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "f2ebbe3227bb63c0e62bd9bc0715f005a5b8f1fc8d724fdd5b408493d001d390"
arxiv_abs_html_sha256: "40a5b38878064451da789e7436f44278848829365b1992a7338494e4e592e0f6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Rate, class, and the missing conserved quantity in language models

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

- `Digest: December 7`; ledger line 262; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Rate, class, and the missing conserved quantity in language models** · P2
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Across three levels—depth normalization schemes (U), (C), and (I), autoregressive window Dobrushin mixing, and exact sector conservation—local parameters set rates while structural properties set growth classes: conserving a sector label with 0.01 within-sector error yields e(400) = 0.004 versus 0.137 when leaking 0.01 across sectors (Fig. 1b), and in the Q = K = V = I interacting-particle model (n = 32 to 128, d = 3 to 128), the antipodal two-cluster unstable eigenvalue matches 2g σ(−2β) within ratio 1.0000–1.0003 for β from 0.5 to 4. On trained models under pre-registered rules, last-block perturbation amplification is 5.6–27 times larger in four pre-LN models (15.5 for gpt2, 43.2 for gpt2-xl, 58.6 for pythia-410m, and 74.9 for pythia-160m) than in post-LN openai-gpt (2.77) as stream growth rather than angular sensitivity, while Fano lower bounds on commitment information fall from 0.57–0.83 bits at k = 0 to 0.007–0.037 bits at k = 1 and pooled 0.71, 0.025, 0.008, 0.000, 0.000 at k = 0, 1, 2, 5, 10 window-hops. ([full text](https://arxiv.org/pdf/2612.07486v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Matters for architecture design and long-horizon reliability because it separates local rate improvements (per-step perplexity or layer gain) from structural conservation laws, showing that pre-LN residual growth amplifies norm perturbations without preserving in-context commitments across window hops. Sharp boundaries: the closed-form clustering and eigenvalue analysis uses an idealized Q = K = V = I sphere flow without MLPs or causal masking (though Table 1 and Fig. 3b test causal masks and random V for non-normality, and GPT-2 lacks a W_Q = W_K control), pre-registered rule R2 failed (angular spread 5.1 across the four rule models and 11.4 across all five vs. < 3), and pages 11–28 containing the main trained-model commitment results are omitted from this excerpt. ([full text](https://arxiv.org/pdf/2612.07486v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Conserving a sector label with 0.01 within-sector error yields 34x lower total-variation error at T = 400 than leaking 0.01 across sectors on 8-state Markov chains. — e(400) = 0.004 vs 0.137 (34x) (p. 4): "At T = 400 a one-percent violation of the invariant costs thirty-four times a one-percent error in everything else."
- Under the three depth schemes at β = 1, (U) grows exponentially at rate 0.998 ≈ g, (C) grows linearly, and (I) keeps norm 1.000 throughout. — 0.998 (U), linear (C), 1.000 (I) (p. 7): "Under (U) the norm grows exponentially with fitted rate 0.998 ≈ g; under (C) linearly; under (I) it is 1.000 throughout."
- Last-block perturbation amplification is 5.6–27x larger in the four pre-LN models than in post-LN openai-gpt, satisfying pre-registered rule R1. — 15.5–74.9 vs 2.77 (5.6–27×) (p. 29): "At the last block: aN = gpt2 15.5, pythia-160m 74.9, pythia-410m 58.6, gpt2-xl 43.2, openai-gpt 2.77 (R1: every pre-LN ≥ 3× openai-gpt — met, 5.6–27×);"
- Fano lower bounds on binary commitment mutual information drop from 0.57–0.83 bits at k = 0 to 0.007–0.037 at k = 1 and pooled 0.000 by k = 5 and 10 window-hops. — 0.57–0.83 (k=0) to 0.000 (k=5, 10) (p. 30): "From the Exp 1′ accuracies: per model 0.57–0.83 bits at k = 0, 0.007–0.037 at k = 1 (within the sampling noise); pooled 0.71, 0.025, 0.008, 0.000, 0.000 at k = 0, 1, 2, 5, 10."

- Boundary (search pipeline): Pages 11–28 (containing §4.3 main trained-model tables, decoder/window-length sweeps, and Appendices A–C.6) are omitted from the provided excerpt, leaving full per-model commitment-probe details unverifiable from visible text alone; only small/older pretrained models (GPT-1/GPT-2/Pythia up to 410M) are tested in the visible appendix, and Exp 1' implemented 13 of 16 specified templates.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07486v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07486
- Versioned PDF: https://arxiv.org/pdf/2612.07486v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07486 (captured bytes SHA-256 `f2ebbe3227bb63c0e62bd9bc0715f005a5b8f1fc8d724fdd5b408493d001d390`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07486.html` (SHA-256 `40a5b38878064451da789e7436f44278848829365b1992a7338494e4e592e0f6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 262

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
