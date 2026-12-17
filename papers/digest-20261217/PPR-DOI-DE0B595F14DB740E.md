---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DE0B595F14DB740E
title: "Implicit Neural Tokenizers"
authors: ["Benjamin Minixhofer", "Clara Meister", "Omer Goldman", "Anna Korhonen", "Edoardo M. Ponti"]
year: 2026
doi: "10.48550/arxiv.2612.26601"
doi_type: arxiv-repository-doi
arxiv: "2612.26601v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26601"
latest_url: "https://arxiv.org/abs/2612.26601"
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
digest_date: 2026-12-17
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "34537408ad2c2da24eca10c9bb0e1f21d688266c48b35a600f0368076827e19d"
arxiv_abs_html_sha256: "165eb397602ca17986ab98668079ff3039ac6570dc5f9e2cd938200b005200ee"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Implicit Neural Tokenizers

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

- `Digest: December 17`; ledger line 113; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Implicit Neural Tokenizers** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Across 1000 reference tokenizers, INTs replicate original Llama-3.2-1B and Qwen3-1.7B tokenizers with 99.6% average boundary F1 (at 0.6% higher bits-per-byte), and three-seed end-to-end RL adaptation outperforms both Fixed and No-reward baselines in 6/8 task-model settings—raising Llama-3.2-1B character accuracy from 76.3 to 92.1, GSM-Hard EM from 14.0 to 22.6 (+8.6 EM), and HumanEval-FIM pass@1 from 20.3 to 32.5, and Qwen3-1.7B character accuracy from 81.2 to 92.3, long-context accuracy from 75.9 to 78.0, and code pass@1 from 26.1 to 41.2. Learned tokenization shows no significant gain on Llama-3.2-1B long context (70.6 vs. 70.8 Fixed) and drops Qwen3-1.7B maths from 44.6 to 42.4 EM (where Qwen3 already splits digits individually), while main experiments use β → 0 deterministic reconstruction with θ fixed at θ0 and Appendix J's β = 1 direct-θ ablation is omitted from the truncated excerpt. ([full text](https://arxiv.org/pdf/2612.26601v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Offers a practical route to end-to-end tokenizer-LLM co-adaptation on standard subword Transformer architectures without latent-tokenization serving overhead, mitigating character-granularity, prompt-boundary, and digit-grouping failures when the original tokenizer is mismatched. Bounded to continued training of Llama-3.2-1B and Qwen3-1.7B on four targeted tasks with approx. 4/3 of the LLM training compute and fixed θ0 in main β → 0 runs, with Section 4.2 domain specialization, Section 5 comparisons, and all appendices (including Appendix J's β = 1 ablation) unverified because the excerpt is truncated after Page 9. ([full text](https://arxiv.org/pdf/2612.26601v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- INTs accurately approximate existing subword tokenizers of Llama-3.2-1B and Qwen3-1.7B as drop-in surrogates. — 99.6% boundary F1; +0.6% BPB (p. 7): "These INTs serve as an effective drop-in replacement for the original non-neural subword tokenizers, achieving an average boundary F1 of 99.6% and 0.6% higher bits-per-byte across Llama-3.2-1B and Qwen3-1.7B (Appendix B)."
- End-to-end INT adaptation beats Fixed and No-reward baselines in 6/8 model-task pairs across Llama-3.2-1B and Qwen3-1.7B. — Outperforms both baselines in 6/8 cases (p. 9): "The end-to-end trained runs significantly outperform both baselines in 6/8 cases, with no significant difference on Llama-3.2-1B long context and a small drop on Qwen3-1.7B maths (where Qwen3’s original tokenizer already splits digits individually; Appendix B.1)"
- On GSM-Hard, Llama-3.2-1B gains +8.6 EM by splitting digits whereas Qwen3-1.7B loses 2.2 EM. — +8.6 EM (Llama-3.2-1B); -2.2 EM (Qwen3-1.7B) (p. 9): "On maths, Llama-3.2-1B (whose original tokenizer groups digits into chunks of three) learns to split digits individually and gains +8.6 EM, whereas Qwen3-1.7B already uses single-digit tokenization and loses 2.2 EM"
- Sampling only the tokenization function to update internal INT parameters theta with frozen embedding e improves CUTE accuracy on Llama-3.2-1B without diverging. — 87.2% CUTE Acc. (up from 76.3%) (p. 42): "updating θ via tokenization-function policy gradients alone reaches 87.2% accuracy on CUTE (up from 76.3%, increasing tokens per byte from 0.27 to 0.37 by learning to split words into shorter existing tokens)."

- Boundary (search pipeline): Main experiments hold internal INT weights theta fixed at theta_0 and optimize only the embedding distribution (mu, Sigma) via xNES at beta -> 0, incurring ~4/3 LLM training compute for the baseline forward pass; Appendix J theta-update ablations are single-seed on one task (CUTE) and model (Llama-3.2-1B) and diverge frequently when sampling vocabularies; pages 10-40 (including Section 4.2 domain specialization, Section 5, and Conclusion) were omitted in the provided text, leaving compression-reward trade-offs and broader evaluations unverified here.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26601v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26601
- Versioned PDF: https://arxiv.org/pdf/2612.26601v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26601 (captured bytes SHA-256 `34537408ad2c2da24eca10c9bb0e1f21d688266c48b35a600f0368076827e19d`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26601.html` (SHA-256 `165eb397602ca17986ab98668079ff3039ac6570dc5f9e2cd938200b005200ee`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 113

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
