---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C80B2A8EACFBFC1A
title: "Detecting and Explaining Robot Policy Failures from Sparse Internal Features"
authors: ["Riad Ahmed", "Sujosh Nag", "Moniruzzaman Akash", "Momotaz Begum"]
year: 2026
doi: "10.48550/arxiv.2611.10400"
doi_type: arxiv-repository-doi
arxiv: "2611.10400v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10400"
latest_url: "https://arxiv.org/abs/2611.10400"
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
datacite_json_sha256: "c683939b1066680817a1698449765e4ca16b504dc34dc44ba3599f120be7e826"
arxiv_abs_html_sha256: "5bc7442b3097421c8c13a51ecff5d8ee80ff9bf4db4c717e31f9972632ff7294"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Detecting and Explaining Robot Policy Failures from Sparse Internal Features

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

- `Digest: November 10`; ledger line 347; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Detecting and Explaining Robot Policy Failures from Sparse Internal Features** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): MIND fits a sparse autoencoder to per-token VLA activations and reuses the named features for both alarm and explanation: on π0.5 in LIBERO the named-feature monitor reaches AUROC 0.991 against 0.988 for the dense activation with false alarms on 3% against 6% of successful episodes (99% against 95% of failures caught), and clamping one named feature in OpenVLA moves the arm the named way for twelve of fourteen motion concepts, raising the share of such steps from at most 0.25 to at least 0.92. ([full text](https://arxiv.org/pdf/2611.10400v1))
- `Digest: November 10` relevance and boundary cell (verbatim): INFERRED: it is the closest comparator in this group for whether an internal measurement can support a robot decision, since one feature set both raises the alarm and names the responsible concept and the names are tested on held-out episodes. It does not show that the diagnosis improves task success, and its failure category is right for only 15 of 48 OpenVLA failures. ([full text](https://arxiv.org/pdf/2611.10400v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On π0.5 in LIBERO the named-feature monitor catches 99% of failures against 95% for the dense-activation monitor, at half the false alarms and a median of 10 steps after the failure onset against 25. — π0.5 in LIBERO, 4 tasks, 77 held-out failures and 88 successes: AUROC 0.991 [0.980, 1.000] named features vs 0.988 [0.973, 0.999] dense; false alarms 3% vs 6% of successful episodes; 99% vs 95% caught; median 10 vs 25 steps after onset (Tables 1 and 8). (p. 8): "On π0.5 it catches 99% of the failures against 95% at half the false alarms, a median of 10 steps after the failure onset against 25."
- The dictionary names far more concepts on held-out layouts than raw coordinates or random directions do, and many concepts are named by the dictionary alone. — π0.5 in LIBERO, held-out layouts, both streams at layers 7, 11 and 15: dictionary 42 to 53 concepts per task (15-17 decisions, 26-36 states), raw coordinates 13 to 16, random directions 8 to 11, with 28 to 37 named by the dictionary alone (Table 5). (p. 17): "The dictionary names 42 to 53 concepts per task, 15 to 17 decisions and 26 to 36 states, against 13 to 16 for raw coordinates and 8 to 11 for random directions, and 28 to 37 of them are named by the dictionary alone."
- Clamping one named basis feature of OpenVLA in closed loop moves the arm the way the name says for twelve of the fourteen motion concepts. — Share of steps on the concept's side rises from 0.00-0.25 without the clamp to 0.92-1.00 with it, and the arm moves 5 to 22 cm along the concept's axis within twenty steps; other live features and a random direction of equal norm never raise the share by more than 0.08 (Table 7). (p. 18): "For twelve of the fourteen motion concepts, clamping one basis feature of OpenVLA raises the share of steps on the concept’s side from 0.00–0.25 to 0.92–1.00 and moves the arm 5 to 22 cm along the concept’s axis within twenty steps."
- The explanations are stable across bootstrap refits and faithful to the concept record. — Top responsible concept stays among the three largest in a median 90 to 95% of twenty bootstrap refits; on OpenVLA 85 to 89% of the model's answers about grasp, hold, placing and motion match the record and 11 of 12 successful attempts are called normal; the note's failure category is right for 15 of 48 OpenVLA failures, about as often as a mechanical rule on the same record. (p. 8): "These explanations are stable, since the top responsible concept of an alarm stays among the three largest in a median of 90 to 95% of twenty bootstrap refits of the monitor."
- On the physical robot, the best monitor fixed before any fit catches 8 of the 11 stove failures with one false alarm, a median of two seconds before the operator stops the arm. — π0.5 on a Franka Panda, stove task: 11 failures of 19 attempts and 8 successes; monitor AUROC 0.84 [0.64, 1.00] (Table 8, best variant fixed before any fit). (p. 9): "Even from these short records, the best monitor fixed before any fit catches 8 of the 11 stove failures with one false alarm, a median of two seconds before the operator stops the arm."

- Boundary (search pipeline): INFERRED: it does not establish that the diagnosis leads to recovery or higher task success, and it does not establish a detection advantage on the physical robot, where the monitors' intervals include chance. The failure-type categories remain bounded by a hand-fixed concept list, so the paper shows that named features can explain a failure in the policy's terms, not that the explanation is the mechanism.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10400v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10400
- Versioned PDF: https://arxiv.org/pdf/2611.10400v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-19.xml` (SHA-256 `b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10400 (captured bytes SHA-256 `c683939b1066680817a1698449765e4ca16b504dc34dc44ba3599f120be7e826`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 347

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

