---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FC7BF3144EC4DD46
title: "Primitives and Paths: Predicting What Post-Training Can Do from What the Base Model Already Has"
authors: ["Anqi Qu"]
year: 2026
doi: "10.48550/arxiv.2611.11260"
doi_type: arxiv-repository-doi
arxiv: "2611.11260v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11260"
latest_url: "https://arxiv.org/abs/2611.11260"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "528bd2cb2943a73262cc554fa15d80cf3ee839c43f486bc61e23efea78cf3dc2"
arxiv_abs_html_sha256: "69d50b0ef7a89eced3c4d294bdbb924eadf5ce7b7bfe3dc7228c0a2ce572489e"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Primitives and Paths: Predicting What Post-Training Can Do from What the Base Model Already Has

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

- `Digest: November 10`; ledger line 292; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Primitives and Paths: Predicting What Post-Training Can Do from What the Base Model Already Has** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Across three small models on a synthetic composition task, checkpoints that execute both primitives at 1.00 isolated accuracy but never sample a full solution gain nothing from GRPO on 150 held-out problems (Qwen3-1.7B and Qwen2.5-1.5B M2: pre- and post-RL pass@1 0.000), while the Gemma-3-1B M2 checkpoint reaches 0.476 pass@1 because 6 of 2,000 training prompts were solved in 64 pre-RL samples. Adding 300 composition examples raises post-RL pass@1 to 0.172, 0.234 and 0.399 on the three models, where 100 examples leave it at 0.000. ([full text](https://arxiv.org/pdf/2611.11260v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a diagnostic for which checkpoints RL can improve, not a valuation of individual datapoints, and the author states that measured primitive coverage is not yet shown to add predictive power beyond full-solution support. Both axes are sampled behaviour under a fixed budget, so a zero means not sampled rather than not representable, and the whole test is one synthetic task on three small models. ([full text](https://arxiv.org/pdf/2611.11260v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Zero sampled full-solution support predicted no RL gain even with perfect isolated primitives. — Table 1, M2 rows: isolated F/G accuracy 1.00/1.00, pre-RL pass@1 0.000 and pass@64 0.000, post-RL pass@1 0.000 for Qwen3-1.7B and Qwen2.5-1.5B. (p. 8): "All three M2 checkpoints execute the individual primitives with near-perfect accuracy yet
have no observed successful trajectories on the held-out compositions before RL."
- The one M2 checkpoint that improved had rare successes on the RL training prompts that the held-out probe missed. — Gemma-3-1B M2 post-RL pass@1 0.476 and pass@64 0.500, with 6 of 2,000 training prompts solved at least once in 64 pre-RL samples. (p. 8): "A post-hoc examination of
the Gemma training logs showed that it had rare successful trajectories on the RL training prompts
(6 out of 2,000 prompts solved at least once in 64 pre-RL samples), despite zero observed held-out
pass@64."
- A hundred composition examples leave the M1 checkpoint without learnable support. — M1+C(100) in all three models: pre-RL pass@1 0.000 and pass@64 0.000, post-RL 0.000, change 0.000 (Table 1). (p. 8): "With 100 composition examples, M1 +C (100) still shows no improvement."
- Composition can be learned while the isolated primitive probe stays near zero. — M1+C(300) isolated G accuracy 0.00 (Gemma-3-1B) and 0.01 (Qwen2.5-1.5B) while complete compositions are solved after RL. (p. 9): "Interestingly, these checkpoints retain near-zero accuracy on isolated G probes, despite
successfully using G within some complete trajectories."
- At high initial support the gain concentrates at pass@1, the amplification signature. — Qwen3-1.7B M2+C(300): pass@1 0.751 to 0.988 (change +0.237) versus pass@64 0.893 to 1.000 (change +0.107). (p. 9): "At high initial support, as with M2 +C (300) for Qwen3-1.7B, improvements are concentrated more
heavily at pass@1 which is consistent with amplification."

- Boundary (search pipeline): Does not show that primitive coverage adds predictive power over support, and the author says so. Does not establish the result beyond one synthetic five-digit task, three small models, one RL algorithm and three seeds with no variance reported. Does not provide a calibrated threshold, so the regime labels stay a reporting convention.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11260v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11260
- Versioned PDF: https://arxiv.org/pdf/2611.11260v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11260 (captured bytes SHA-256 `528bd2cb2943a73262cc554fa15d80cf3ee839c43f486bc61e23efea78cf3dc2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 292

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

