---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B5CDF0B40DD75F57
title: "The Value of Memory in Language Agents"
authors: ["Zehao Lin", "Erenkai Zhu", "Helan Hu", "Xixuan Hao", "Chunyu Li", "Linyun Liu", "Kai Chen", "Chenxu Du", "Feiyu Xiong"]
year: 2026
doi: "10.48550/arxiv.2610.31303"
doi_type: arxiv-repository-doi
arxiv: "2610.31303v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2610.31303"
latest_url: "https://arxiv.org/abs/2610.31303"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce"
datacite_json_sha256: "cfab9c7d084944f58eac089f9ac7254b1f6d9a28da762bdc8cce3d79b87ee49a"
arxiv_abs_html_sha256: "4a8a469b3ef33a88ae054886d33bd3104a5f3e62f2c9fb7200c269425aa003e1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# The Value of Memory in Language Agents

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

- `Digest: November 10`; ledger line 163; section: CELL and 9D memory architecture; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **The Value of Memory in Language Agents** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; targeted full text; Tue listing; prior digest; prior search
- `Digest: November 10` finding cell (verbatim): On LoCoMo a byte-capped query-blind ledger plus BM25 recovery scores 0.552 against 0.535 for complete history while reading 6.8% of its input tokens per question; on LongMemEval-S complete history scores 0.668 against 0.598 for ledger plus recovery, and once ledger construction is charged to each single-question history the two token accounts are close. A reader-instruction change alone moves the LoCoMo full-history-minus-recovery contrast from -0.090 to 0.011 for DeepSeek (interaction 0.101, 95% interval [0.078, 0.129]), so the same evidence supports different measured value. ([full text](https://arxiv.org/pdf/2610.31303v3))
- `Digest: November 10` relevance and boundary cell (verbatim): It supplies the accounting a memory evaluation needs: value in avoided task loss, a cost vector, and an explicit reader-implementation regret that separates a stored state's capability from what a particular reader realizes. Its counterexamples prove possibility rather than measuring a deployed system, and its benchmarks cover one query-blind writer, English tasks and fixed budgets. ([full text](https://arxiv.org/pdf/2610.31303v3))

Also listed in the November 11 digest (same identity; the note lives in the November 10 collection):

- `Digest: November 11`; ledger line 178; section: CELL and 9D memory architecture; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **The Value of Memory in Language Agents** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v4; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): The paper gives a decision-theoretic account of the value of history, of state retained in storage and of use realized at task time in language agents, expressed in units of avoided task loss with recovery and revision costs defining attainable risk-cost profiles. Complete-split studies on LoCoMo, LongMemEval-S and PersonaMem cover 3,075 questions and two readers and report complementary value from saved state and recovered evidence plus task-dependent performance orderings. ([abstract](https://arxiv.org/abs/2610.31303))
- `Digest: November 11` relevance and boundary cell (verbatim): It gives 9D a language for asking what retained state is worth for a particular future demand, which is the retention-side question a memory program must answer before it optimizes a read. Abstract-only: the abstract reports no effect sizes for the studies and does not show that any allocation rule it derives improves a learner's task outcome when applied. ([abstract](https://arxiv.org/abs/2610.31303))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On LoCoMo a compact ledger plus recovery beats complete history at a small fraction of the input tokens — 0.552 versus 0.535; 2,167 versus 32,040 input tokens per read; 6.8% input ratio (p. 10): "On LoCoMo, DeepSeek scores 0.552 with ledger plus recovery and 0.535 with complete history, using 2,167 versus 32,040 reported input tokens per read—a 6.8% input ratio."
- On LongMemEval-S recovery raises the ledger score for both readers, with paired bootstrap intervals — 0.388 to 0.598 (DeepSeek) and 0.450 to 0.642 (GPT-4.1-mini), gains 0.210 [0.164, 0.256] and 0.192 [0.150, 0.234] (p. 10): "On LongMemEval-S, recovery raises the ledger score from 0.388 to 0.598 for DeepSeek and from 0.450 to 0.642 for GPT-4.1-mini."
- On LongMemEval-S, where each history has one question, ledger construction is charged to that question and the combined account nearly matches full history — 115,743 versus 113,708 input tokens per question (p. 10): "Its combined account is 115,743 input tokens per question, close to the 113,708-token full-history route."
- On PersonaMem the recovery gain is small and not separated from zero for one reader — 0.015 [-0.020, 0.054] and 0.039 [0.002, 0.074] (p. 10): "PersonaMem has smaller gains of 0.015 and 0.039, with intervals [−0.020, 0.054] and [0.002, 0.074]."
- Changing only the instruction bundle moves the full-history versus bounded-recovery contrast — DeepSeek -0.090 (structured) to +0.011 (short answer); interaction 0.101 [0.078, 0.129] (p. 10): "For DeepSeek, the full-history–recovery contrast moves from −0.090 under structured instructions to +0.011 under short-answer instructions."
- Commit rules differ in the damage they admit on replayed proposals — DeepSeek's 130 proposals: accept-all 13 damaging, sequential local 5, atomic and ancestral none (p. 14): "Of DeepSeek’s 130 proposals, accepting all introduces new incorrect items in 13 cases; sequential local acceptance does so in five."

- Boundary (search pipeline): It establishes a value accounting and measured cost-value profiles on three public splits, not that any memory design dominates: LoCoMo and LongMemEval-S give opposite orderings between ledger plus recovery and complete history. The revision evidence comes from authored workspaces with deterministic checkers, so it does not show that dependency scoping or the commit rules transfer to natural-language maintenance. It provides no per-record or per-example value estimate and no test of its own design hypotheses.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.31303v4` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.31303
- Versioned PDF: https://arxiv.org/pdf/2610.31303v4
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-10.xml` (SHA-256 `752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.31303 (captured bytes SHA-256 `cfab9c7d084944f58eac089f9ac7254b1f6d9a28da762bdc8cce3d79b87ee49a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 163 (and 178 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

