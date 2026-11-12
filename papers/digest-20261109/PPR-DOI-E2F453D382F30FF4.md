---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E2F453D382F30FF4
title: "Cognitive Maps in Large Language Models"
authors: ["Albert Qin", "Jonathan D. Cohen", "Gautam Reddy"]
year: 2026
doi: "10.48550/arxiv.2610.25596"
doi_type: arxiv-repository-doi
arxiv: "2610.25596v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.25596"
latest_url: "https://arxiv.org/abs/2610.25596"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce"
datacite_json_sha256: "d52f2bc85a59ed44858903d46864a10c3267d09bc6924de42f8515ef386b54fc"
arxiv_abs_html_sha256: "8b592e49bfa272e3d6d1c187b4e4a03487169499f308213b224e4da37cd5038d"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Cognitive Maps in Large Language Models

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

- `Digest: November 9`; ledger line 337; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Cognitive Maps in Large Language Models** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing; prior search
- `Digest: November 9` finding cell (verbatim): In 11 open-weight models (600M to 70B) across 14 relational settings with 50 trials per condition, models bind entity names additively to an abstract two-relationship structure; in Gemma-3-27B's family-tree memory the binding is held in 112 candidate name-to-symbol and 131 candidate symbol-to-name key-value pairs among 9,677 others. Replacing the values of the symbol-to-name pairs makes the model call Daisy Beth's mother while it still calls Beth Alice's daughter. ([full text](https://arxiv.org/pdf/2610.25596v2))
- `Digest: November 9` relevance and boundary cell (verbatim): The mosaic intervention is a template 9D can reuse to test causal use of a memory read, and the 131 symbol-to-name pairs are direct evidence for an address/value split; it remains a description of how 11 open-weight LLMs perform templated relational reasoning, not a measurement of learning or of decision value. ([full text](https://arxiv.org/pdf/2610.25596v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Behaviour is measured across eleven open-weight models from about 600M to about 70B parameters. — 11 models, 600M-70B (p. 2): "We studied the behavior of a collection of 11 openweight transformer models spanning multiple model families (Gemma-3, Llama-3.1, Qwen-3) and scales (∼600M
to ∼70B parameters) on these tasks."
- Splicing one entity row makes the model treat the donor name as filling the control entity's structural role. — recovers 'Eve has mother Alice', not 'Eve has mother Daisy' (p. 5): "Consistent with the identity–structure binding hypothesis, we found that models could recover the relationship
“Eve has mother Alice”, but not “Eve has mother Daisy”,
from Amosaic (Fig. 2E, top)."
- Entity identity and relational structure combine additively in the activation tensor. — linear decomposition into a name component and a symbol component (p. 6): "These observations
demonstrate that the activation tensor decomposes linearly into a name-independent component representing
the relational structure and a name-dependent component representing the identities of the entities that instantiate it."
- Multi-step inference follows the control prompt's structure, consistent with retrospective composition of graph edges. — responses match the control rather than the donor (p. 8): "Consistent with the retrospective composition hypothesis, we found that the multi-step relationships that models recovered from Amosaic generally matched those implied by the control prompt (Fig. 4D)."
- Editing sparse symbol-to-name values plants a false memory that no single consistent family tree can explain. — directional edit changes one query's answer (p. 9): "Thus, we planted false memories in M that exhibited an unusual property: the relationships recovered by
the models could not be reconciled with a single, logically
consistent family tree."
- Name-dependent information can be erased from almost all key and value sites with little loss. — about 200 sites, about 1% of keys and values (p. 27): "The score began to decline significantly when name information in roughly 200 keys or values remained, corresponding to approximately 1% of the total number of keys and values."

- Boundary (search pipeline): Does not establish that the organisation generalises beyond two-relationship prompts, that any particular training signal produces it, or that the pruned pairs are necessary rather than sufficient. It also says nothing about whether such a map improves a downstream decision for a learner.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.25596v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.25596
- Versioned PDF: https://arxiv.org/pdf/2610.25596v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-10.xml` (SHA-256 `752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.25596 (captured bytes SHA-256 `d52f2bc85a59ed44858903d46864a10c3267d09bc6924de42f8515ef386b54fc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 337

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

