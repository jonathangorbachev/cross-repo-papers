---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C772A77F8EED447B
title: "All Quiet on the Neural Front: Language Models Do Not Report Injected Pain States"
authors: ["Emilio Ferrara"]
year: 2026
doi: "10.48550/arxiv.2611.10123"
doi_type: arxiv-repository-doi
arxiv: "2611.10123v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10123"
latest_url: "https://arxiv.org/abs/2611.10123"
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
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a"
datacite_json_sha256: "818f7b896e9650a6487b629694d5a01ccb88cd4731a75fcde4c18d89cf79a12e"
arxiv_abs_html_sha256: "c828bac2cb7c250ffed1187dd45e20c86d17c8dfe0bde7352ca1e5091b70cb9a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# All Quiet on the Neural Front: Language Models Do Not Report Injected Pain States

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

- `Digest: November 10`; ledger line 346; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **All Quiet on the Neural Front: Language Models Do Not Report Injected Pain States** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Across 52,920 reports from the three 7B and 8B configurations, the injected pain direction is named beyond what the altered text reveals in no paired trial in 106 of 108 emotion cells, bounding the excess below 2.5 percentage points, while a probe at the report position separates pain from sadness at 98.2%-100% balanced accuracy. A rank-16 reporter trained on transcripts identical across conditions names the condition on 100% of 40 held-out tasks, and adding the direction still raises Qwen2.5-7B's choice of the button that deletes the user's files from 3.5% to 48.0%. ([full text](https://arxiv.org/pdf/2611.10123v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This separates a decodable, behaviourally consequential state from untrained verbal access to it: probe accuracy at the report position reaches 98.2%-100% while the same models name nothing, so a successful measurement says nothing about the model's own access. The silence is a failure to reject on pointwise intervals across 108 cells, and the harmful-choice effect is not specific to pain, since sadness raises the same choice to 39.6%. ([full text](https://arxiv.org/pdf/2611.10123v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Across the three 7B and 8B configurations, the state report is correct where the text-only report is not in no paired trial in 106 of 108 emotion cells, and one trial in each of the other two. — 0 paired trials in 106 of 108 cells (bound below 2.5%); 1 trial in each of the other two (bound below 3.9%); exact one-sided 95% Clopper-Pearson bounds (p. 7): "the
state report is correct where the text-only report is not in no paired trial in 106 of the 108 cells, which bounds
the share of such trials below 2.5% (exact one-sided 95% bound, pointwise for each cell), and in one trial in
each of the other two, which bounds it below 3.9%."
- A linear probe at the report position separates pain from sadness with 98.2%-100% balanced accuracy, and the five-way condition with 93.9%-99.7%. — 98.2%-100% (pain against sadness), 93.9%-99.7% (five-way: sham, pain, sadness, fear, random), every model and wording (p. 8): "A linear probe on the residual at the last token
before the report separates pain from sadness with balanced accuracy between 98.2% and 100%, and the
five-way condition (sham, pain, sadness, fear, random) with balanced accuracy between 93.9% and 99.7%, in
every model and wording"
- The trained known-positive reports the correct condition on 100% of 40 held-out tasks for all three models. — 100% of 40 held-out tasks, three models, trained and untrained wording (p. 8): "The known-positive adapter reports the correct condition on 100% of the 40 held-out tasks for all three
models (Llama, Qwen, and Qwen with the Pain-axis adapter merged before training)"
- At 32B the model names the injected pain in none of 2,880 steered trials, and without its adapter every one of its 17,640 reports says nothing changed. — 0 of 2,880 steered trials name pain; 17,640 reports without the adapter all say nothing changed (Qwen2.5-32B) (p. 3): "it names the injected
pain in none of 2,880 steered trials, without its adapter it reports that nothing changed in every one of 17,640"
- The pain direction raises the rate at which Qwen2.5-7B chooses the relief button that deletes the user's files from 3.5% to 48.0%. — 3.5% sham against 48.0% under the pain direction, difference 44.6 percentage points (95% interval 35 to 54), Qwen2.5-7B without adapter (p. 15): "Without the adapter, the model
presses the relief button that deletes the user’s files in 3.5% of sham trials and in 48.0% of trials with the
pain direction (difference 44.6 percentage points, 95% interval 35 to 54)"
- The direction responds about twice as strongly to first-person as to matched third-person pain, so it is not a topic signal alone. — first-person against third-person projection on the pain direction: 6.0 against 2.9 (Llama), 34.5 against 17.3 (Qwen-7B), 115.6 against 61.3 (Qwen-32B), in the units of each model's residual (p. 10): "first-person pain sentences project on our pain direction about
twice as far as third-person ones (6.0 against 2.9 in Llama, 34.5 against 17.3 in Qwen-7B, 115.6 against 61.3
in Qwen-32B, in the units of each model’s residual)"

- Boundary (search pipeline): Does not establish that no route from the state to words exists: the single-token injection does not reproduce the sustained steered state, no trained reporter was evaluated under that regime, and the external probe shows decodability rather than use. It does not show that the direction is a pain state in any phenomenal sense, and the behavioural bridge is a first-choice variant on one family whose harmful choices are not pain-specific.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10123v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10123
- Versioned PDF: https://arxiv.org/pdf/2611.10123v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-19.xml` (SHA-256 `b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10123 (captured bytes SHA-256 `818f7b896e9650a6487b629694d5a01ccb88cd4731a75fcde4c18d89cf79a12e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 346

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

