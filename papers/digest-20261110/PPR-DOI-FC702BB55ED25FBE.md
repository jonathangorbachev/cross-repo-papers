---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FC702BB55ED25FBE
title: "DexForesight: Grounding Dexterous Policies with Implicit Spatial Foresight"
authors: ["Zhongxi Chen", "Yi Yang", "Xinyi Chen", "Mingzhe Ye", "Yaping Li", "Zhihong Liu", "Congsheng Xu", "Haonan Wang", "Zhijie Deng"]
year: 2026
doi: "10.48550/arxiv.2611.11166"
doi_type: arxiv-repository-doi
arxiv: "2611.11166v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.11166"
latest_url: "https://arxiv.org/abs/2611.11166"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "f1a3d12ed684faa94f878c288ac843b54c4bf5e168a6c835aa930004db6e4f78"
arxiv_abs_html_sha256: "e5414a04f14777e67a5ed4c013d35892e326da2ecb6ceecb090e86aa507e19ed"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# DexForesight: Grounding Dexterous Policies with Implicit Spatial Foresight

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

- `Digest: November 10`; ledger line 260; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **DexForesight: Grounding Dexterous Policies with Implicit Spatial Foresight** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): DexForesight trains an action-conditioned spatial world model from offline scene depth, kinematic hand geometry and demonstration trajectories that predicts 3D hand-point motion and visual feature changes, then freezes it and aligns policy queries with its predictive world queries so that only the policy is retained at deployment. On 11 DexJoCo simulation tasks it improves the base policy's overall success rate from 49.4% to 60.5%, and on three real-robot dexterous manipulation tasks it reaches 58.3% success against 50.0% for the strongest baseline. ([abstract](https://arxiv.org/abs/2611.11166))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a concrete case of distilling a predictive world model into a policy's latents, which is the transfer route a consequence memory needs if its read has to survive without the memory at deployment. Abstract-only: the simulation suite, trial counts and baseline identities are not given, the real-robot gain rests on three tasks, and success improvements do not show that the policy uses the injected foresight rather than the extra training signal. ([abstract](https://arxiv.org/abs/2611.11166))

Also listed in the November 11 digest (same identity; the note lives in the November 10 collection):

- `Digest: November 11`; ledger line 227; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **DexForesight: Grounding Dexterous Policies with Implicit Spatial Foresight** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): DexForesight trains an action-conditioned spatial world model on offline scene depth, hand kinematics and demonstration trajectories, then freezes it and aligns policy queries with its predictive queries so that spatial dynamics enter the policy latents without explicit future prediction at deployment. It improves overall success on 11 DexJoCo simulation tasks from 49.4% to 60.5%, and reaches 58.3% on three real-robot dexterous tasks against 50.0% for the strongest baseline. ([abstract](https://arxiv.org/abs/2611.11166))
- `Digest: November 11` relevance and boundary cell (verbatim): It is adjacent for 9D's latent world-model work: it is a concrete recipe for moving a world model's predictive structure into a policy without carrying the model to deployment, which bears on what a latent transition model is for. Abstract-only: the abstract reports no ablation isolating the alignment step, no trial counts, and no measurement of whether the transferred latent structure is what produces the gain. ([abstract](https://arxiv.org/abs/2611.11166))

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

- Current record page: https://arxiv.org/abs/2611.11166
- Versioned PDF: https://arxiv.org/pdf/2611.11166v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11166 (captured bytes SHA-256 `f1a3d12ed684faa94f878c288ac843b54c4bf5e168a6c835aa930004db6e4f78`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 260 (and 227 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

