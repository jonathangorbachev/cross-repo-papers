---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A2BF7AFEA0489D30
title: "The Metacognitive Anatomy of Multi-Turn Failures in LLMs"
authors: ["Gabrielle Kaili-May Liu", "Ben Bogin", "Shawn Xu", "Dror Marcus", "Shruthi Prabhakara", "Avinatan Hassidim", "Yossi Matias", "Arman Cohan", "Alon Jacovi", "Mohit Agarwal"]
year: 2026
doi: "10.48550/arxiv.2612.22939"
doi_type: arxiv-repository-doi
arxiv: "2612.22939v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22939"
latest_url: "https://arxiv.org/abs/2612.22939"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "eac6e94098d5f942e17b8750da54d5d034bdde0cf3e4896ed63512f62fc28994"
arxiv_abs_html_sha256: "9a576372181cebff9a5fb784e52a45a69928a0083f3ed9a4e60b84e9861b1216"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# The Metacognitive Anatomy of Multi-Turn Failures in LLMs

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

- `Digest: December 15`; ledger line 215; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **The Metacognitive Anatomy of Multi-Turn Failures in LLMs** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across five open-weight LLMs and four multi-turn tasks spanning 10+ domains (evaluating eight psychology-grounded metacognitive judgments and three failure modes), the paper reports that verbalized metacognitive judgments are weak and domain-bound from turn 1 even though pre-judgment hidden states linearly decode the judged outcomes up to 0.96 probe AUROC, while verbalizable directions explain at most 11.8% of hidden-state variance. In the visible excerpt, multi-turn failure modes are linearly decodable prior to onset (AUROC ≤0.93 overall; 0.68–0.91 in-domain for Gemma-3-12B-IT, Llama-3.1-8B-IT, and Qwen3-8B) and transfer poorly across domains (metacognitive off-diagonal AUROC mostly 0.40–0.62, failure transfer at chance), while misaligned metacognitive and failure directions align on DriftBench and EvolIF (cosine +0.31 to +0.64, AUROC reduction up to 0.15–0.16) but remain orthogonal or weakly opposed on MathDial and MT-Bench-101 (cosine −0.30 to 0.00, ΔAUROC ≤ 0.03). ([full text](https://arxiv.org/pdf/2612.22939v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Matters for safety monitoring, calibration, and representation engineering by revealing an expression bottleneck rather than an absence of internal monitoring signals, while noting that multi-turn failures are sometimes preceded by degradation of the verbalizable metacognitive signal in a failure-mode-specific way. Sharply bounded by correlational linear probes over fixed canonical rollouts with LLM-judge labels for C1/C2/R1, poor cross-domain probe transfer, and omission of pages 10–61 (plus parts of pages 9, 62, and 64+: main behavioral results, two additional model names, and detailed elicitation/control appendices) from the provided excerpt. ([full text](https://arxiv.org/pdf/2612.22939v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Pre-judgment hidden states linearly decode judged outcomes up to 0.96 AUROC while verbalizable directions account for at most 11.8% of hidden-state variance. — probe AUROC <= 0.96 vs. <= 11.8% variance in verbalizable directions (p. 2): "Information about the outcomes these judgments concern is linearly decodable from pre-judgment internal representations (probe AUROC up to 0.96), yet directions that models can verbalize account for at most 11.8% of hidden state variance"
- Multi-turn failure modes are linearly decodable prior to failure onset but fail to transfer across domains. — pre-failure AUROC <= 0.93; poor cross-domain transfer (p. 3): "MT failure modes are likewise linearly decodable prior to a failing response (AUROC ≤0.93), and their verbalizable signatures accumulate across post-failure turns; however, these patterns transfer poorly across domains."
- Across Gemma-3-12B-IT, Llama-3.1-8B-IT, and Qwen3-8B, failure-mode probes achieve high in-domain AUROC but drop to chance out-of-domain. — 0.68-0.91 in-domain AUROC vs. chance out-of-domain (p. 63): "As for Gemma-3-12B-IT, in-domain AUROC is high (0.68–0.91) while out-of-domain AUROC remains at chance."
- Misaligned metacognitive and failure directions share a strong subspace across depth in instruction-following datasets DriftBench and EvolIF. — cosine +0.31 to +0.64 on DriftBench and EvolIF (p. 64): "On DriftBench and EvolIF, wMC and wFM are substantially aligned for all three models (cosine +0.31 to +0.64), and this alignment is stable across depth"

- Boundary (search pipeline): Pages 10–61 (main behavioral tables across all five models and eight judgment types, main-text probing details for Gemma-3-12B-IT, and elicitation/judge validation appendices) are omitted from the provided excerpt, preventing direct inspection of per-judgment behavioral calibration/RMI numbers, the identity of the remaining two of five models, exact sample counts, and seed/rollout variance.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.22939v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.22939
- Versioned PDF: https://arxiv.org/pdf/2612.22939v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22939 (captured bytes SHA-256 `eac6e94098d5f942e17b8750da54d5d034bdde0cf3e4896ed63512f62fc28994`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22939.html` (SHA-256 `9a576372181cebff9a5fb784e52a45a69928a0083f3ed9a4e60b84e9861b1216`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 215

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
