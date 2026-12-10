---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B87A72E5839A8DAC
title: "Coordination or Conditioning? What Parallel Decoding Loses in Diffusion Language Models"
authors: ["Jipeng Li", "Yanning Shen"]
year: 2026
doi: "10.48550/arxiv.2612.06600"
doi_type: arxiv-repository-doi
arxiv: "2612.06600v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06600"
latest_url: "https://arxiv.org/abs/2612.06600"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "901edc40480909d1a465b53ee9a311a30eed73d81defe546dc23b2dba029da35"
arxiv_abs_html_sha256: "98b75c1632495176658b7521621effc1289ac3b016b691f375f66aca8480d14f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Coordination or Conditioning? What Parallel Decoding Loses in Diffusion Language Models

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

- `Digest: December 7`; ledger line 270; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Coordination or Conditioning? What Parallel Decoding Loses in Diffusion Language Models** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Decomposing parallel versus sequential decoding KL divergence into a coordination gap and a conditioning gap, Li and Shen prove that as temperature T -> 0 coordination vanishes while conditioning diverges as 1/T whenever greedy parallel and sequential choices disagree, and show in preregistered studies on CoDA 1.7B and LLaDA 8B that greedy parallel decoding (k in {4, 8}) loses 22.5 to 27.5 HumanEval pass@1 points solely to conditioning while the coordination share drops from about 0.71 at T = 1 to 0.04–0.08 at T = 0.2. On LLaDA 8B at T = 0.5 with nucleus 0.95, speculative verification recovers exact sequential decoding, raising 30-problem HumanEval pass@1 from 6.7% and 0% (parallel) to 30.0% and 36.7% with 0.54 and 0.36 calls per token, but on GSM8K an 8-row batched forward pass takes 6.4 times as long as 1 row on an NVIDIA L4, yielding only 16% and 7% estimated per-token speedup over sequential decoding. ([full text](https://arxiv.org/pdf/2612.06600v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Reframes diffusion LM decoding speed-quality tradeoffs by showing that low-temperature quality loss is a conditioning failure from stale parallel predictions rather than independent-sampling coordination error, and that confidence thresholding alone cannot screen conditioning gaps in inconsistent models like CoDA 1.7B. Evaluated on two models (CoDA 1.7B, LLaDA 8B) and two benchmarks (HumanEval, GSM8K) with small subsets in Studies 3–4 (10 problems for greedy verification; 30 HumanEval and 24 GSM8K problems at T = 0.5), where CoDA surrogate and parallel decoding solve at most 0.5% at T = 1, several preregistered tests (including H1 at k = 8 and GSM8K F2) remain undetermined, and wall-clock speedups are estimated from forward-pass timings rather than measured end-to-end. ([full text](https://arxiv.org/pdf/2612.06600v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Greedy parallel decoding HumanEval pass@1 loss on CoDA 1.7B and LLaDA 8B and coupling null effect — 22.5 to 27.5 pass@1 points loss; 40/40 unchanged (p. 7): "greedy decoding the loss of parallel decoding is all conditioning, 22.5 to 27.5 pass@1 points (Figure 2a), and rank and Gumbel couplings left all 40 checked greedy outputs unchanged in each study (Theorem 3.3)."
- Per-step coordination share of KL gap across temperatures T = 1 to T = 0.2 on both models — 0.71 at T = 1 to 0.04–0.08 at T = 0.2 (p. 7): "Between the regimes, the coordination share falls from about 0.71 at T = 1 to between 0.04 and 0.08 at T = 0.2 in both models (Figure 1a)."
- Speculative verification vs parallel decoding pass@1 and calls per token on 30 HumanEval problems (LLaDA 8B, T = 0.5, nucleus 0.95) — 30.0% and 36.7% vs 6.7% and 0%; 0.54 and 0.36 vs 0.26 and 0.13 calls/token (p. 7): "At T = 0.5 with nucleus 0.95, it solved 30.0% and 36.7% of 30 problems against 6.7% and 0% for parallel decoding (E2; Figure 2c), at 0.54 and 0.36 calls per token against 0.26 and 0.13."
- Estimated per-token wall-clock speedup of batched exact speculative verification on GSM8K (NVIDIA L4, bf16) — 16% and 7% faster per token (estimate) (p. 8): "with every stage batched, exact decoding would be only 16% and 7% faster per token than the sequential counterpart, against four- and eightfold for parallel decoding (an estimate; Table 17)."

- Boundary (search pipeline): Evaluates only two diffusion LMs (CoDA 1.7B, LLaDA 8B) and two benchmarks (HumanEval, GSM8K) with single-seed runs and small sample sizes (10–30 problems in Studies 3–4); Study 1 experienced two Colab session drops (14 truncated records skipped); and pages 9–40 are omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06600v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06600
- Versioned PDF: https://arxiv.org/pdf/2612.06600v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06600 (captured bytes SHA-256 `901edc40480909d1a465b53ee9a311a30eed73d81defe546dc23b2dba029da35`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06600.html` (SHA-256 `98b75c1632495176658b7521621effc1289ac3b016b691f375f66aca8480d14f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 270

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
