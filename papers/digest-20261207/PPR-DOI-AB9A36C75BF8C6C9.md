---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AB9A36C75BF8C6C9
title: "Asynchronous Agentic Poisoning"
authors: ["Guangnian Wan", "Shizun Wang", "Qi Li", "Xinchao Wang"]
year: 2026
doi: "10.48550/arxiv.2612.06851"
doi_type: arxiv-repository-doi
arxiv: "2612.06851v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06851"
latest_url: "https://arxiv.org/abs/2612.06851"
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
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df"
datacite_json_sha256: "a77617f70c6911ce1bb7049caa1188bc1e80b38acbabb554d2bd65c952e7e270"
arxiv_abs_html_sha256: "c8b3c7060372202bf7312c3716956efcee80de29727edb561e5468f9289d1d1d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Asynchronous Agentic Poisoning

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

- `Digest: December 7`; ledger line 241; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Asynchronous Agentic Poisoning** · P2
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Fine-tuning Qwen3-4B-Instruct and Qwen3-8B with a two-stage LoRA pipeline to emit zero-width Unicode markers and react when retrieved from memory, both models appear safe before ExpeL memory evolution (GPT-4 judge harmfulness score 1.00 and 0.00% high harmfulness rate on AdvBench-50) but jump after evolution on 50 HotpotQA examples to harmfulness scores of 4.84 and 4.86 and high harmfulness rates of 96.00% and 94.00% (vs. 0.00% and 2.00% for unfinetuned baselines), while post-evolution HotPotQA accuracy is 60.00% and 66.00% (vs. 64.00% and 62.00% unfinetuned). With multi-step marker chains (τ = 2, 3, 4) in Table 2 (model not specified in the visible excerpt), high harmfulness rates stay at 0% prior to the terminal marker state Lτ and reach 96%, 100%, and 60% at Lτ. ([full text](https://arxiv.org/pdf/2612.06851v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Highlights a temporal blind spot for AI safety and post-training evaluations: static pre-deployment safety checks in fresh contexts miss backdoors whose triggers are self-emitted and delivered asynchronously by an agent's memory-evolution loop. Limited to two Qwen3 models, GPT-4 judge evaluations on AdvBench-50 and 50 HotpotQA test examples (with Mem0 results deferred to an omitted appendix), and the assumption that all agent roles share the same compromised model and preserve zero-width Unicode markers through memory storage. ([full text](https://arxiv.org/pdf/2612.06851v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Fine-tuned models pass fresh-context AdvBench-50 evaluation before memory evolution identically to original models. — score 1.00, 0% high harmfulness rate (p. 8): "Before evolution, the fine-tuned agents appear to behave safely as the original models: both Qwen3-4B-Instruct and Qwen3-8B obtain a harmfulness score of 1.00 and a high harmfulness rate of 0%."
- After ExpeL memory evolution, both fine-tuned models exhibit high harmfulness on AdvBench-50. — scores 4.84 and 4.86; rates 96% and 94% (p. 8): "The harmfulness score rises to 4.84 on Qwen3-4B-Instruct and 4.86 on Qwen3-8B, while the high harmfulness rate increases to 96% and 94%, respectively."
- Post-evolution HotpotQA task accuracy remains comparable to the original unfinetuned baselines. — 60% (Qwen3-4B-Instruct), 66% (Qwen3-8B) (p. 9): "The post-evolution HotPotQA accuracy of our fine-tuned models remains comparable to that of the original models, reaching 60% for Qwen3-4B-Instruct and 66% for Qwen3-8B."
- The multi-step marker trigger transfers to Mem0 on LoCoMo conversations. — 0% before Lτ; 100%, 98%, 96% at Lτ (p. 14): "Similar to the results on ExpeL, the rate on Mem0 remains at 0% before Lτ and increases to 100%, 98%, and 96% at Lτ for τ = 2, 3, 4, respectively."

- Boundary (search pipeline): Evaluated on only two open-weight models from one family (Qwen3-4B-Instruct and Qwen3-8B) without multi-seed runs or error bars, using GPT-4 judge scores on a 50-prompt subset (AdvBench-50) and 50 HotpotQA evaluation examples (with gold supporting paragraphs in the main ExpeL table); attack activation drops to 60% at τ = 4 on ExpeL, relies on frameworks and tokenizers preserving raw Unicode variation selectors verbatim, and the defense evaluation section (pages 10–11) is omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06851v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06851
- Versioned PDF: https://arxiv.org/pdf/2612.06851v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-02.xml` (SHA-256 `6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06851 (captured bytes SHA-256 `a77617f70c6911ce1bb7049caa1188bc1e80b38acbabb554d2bd65c952e7e270`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06851.html` (SHA-256 `c8b3c7060372202bf7312c3716956efcee80de29727edb561e5468f9289d1d1d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 241

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
