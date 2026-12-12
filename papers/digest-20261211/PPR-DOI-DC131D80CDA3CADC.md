---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DC131D80CDA3CADC
title: "Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows"
authors: ["Abel Yagubyan"]
year: 2026
doi: "10.48550/arxiv.2612.15580"
doi_type: arxiv-repository-doi
arxiv: "2612.15580v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15580"
latest_url: "https://arxiv.org/abs/2612.15580"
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
categories: ["cs.DC", "cs.CL", "cs.LG"]
primary_category: "cs.DC"
digest_date: 2026-12-11
digest_section: "Broader very interesting machine learning"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2"
datacite_json_sha256: "2b4bec4d4faf14157390be6529dce2739ab3d747ce934249d8583deeda7d5a58"
arxiv_abs_html_sha256: "56c18d6d092a9d525db610524e8dfaecd5975cf53b5e460fb9efc0f8186817db"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows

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

- `Digest: December 11`; ledger line 203; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: December 11` paper/priority cell (verbatim): **Sampling or Coordination? Cost-Accuracy Frontiers for Homogeneous Small-Model LLM Agent Workflows** · P2 †
- `Digest: December 11` status/evidence cell (verbatim): Cross-list; v1; abstract; Fri listing
- `Digest: December 11` finding cell (verbatim): On GSM8K, MATH, MMLU, MMLU-Pro engineering, and HumanEval with local 4-bit Qwen2.5-3B-Instruct, no debate, generator-evaluator, or planner-executor workflow was detectably more accurate than the best self-consistency (SC) or single-call configuration at equal or lower total-token cost, with debate using 3.1 times the tokens of the cheapest SC configuration at least as accurate on GSM8K and MATH and every workflow scoring 5 to 8 points below SC of no greater cost on MATH levels 4 and 5. Four more models (two Qwen3 thinking models, Phi-4-mini, and unquantized Qwen2.5-3B) gave the same verdict on GSM8K and MATH under total and output tokens, while a generated token used 29 to 39 times the measured GPU energy of a prompt token on code and GSM8K. ([abstract](https://arxiv.org/abs/2612.15580))
- `Digest: December 11` relevance and boundary cell (verbatim): Useful cost-matched evaluation comparator showing multi-agent coordination gains vanish against self-consistency on small models and quantifying prompt-versus-generation GPU energy asymmetry. Abstract-only: tested only on small local models without frontier-scale checkpoints, omits absolute task accuracies, and does not report rerun variance magnitudes. ([abstract](https://arxiv.org/abs/2612.15580))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15580
- Versioned PDF: https://arxiv.org/pdf/2612.15580v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-01.xml` (SHA-256 `e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15580 (captured bytes SHA-256 `2b4bec4d4faf14157390be6529dce2739ab3d747ce934249d8583deeda7d5a58`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.15580.html` (SHA-256 `56c18d6d092a9d525db610524e8dfaecd5975cf53b5e460fb9efc0f8186817db`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 203

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
