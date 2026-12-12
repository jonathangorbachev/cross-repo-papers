---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EF2841AD1E7933FF
title: "Reward Observability and the Limits of Offline Checkpoint Selection in RSSM World Models"
authors: ["Nikolai Smolyanskiy", "Jonathan Shock"]
year: 2026
doi: "10.48550/arxiv.2607.01736"
doi_type: arxiv-repository-doi
arxiv: "2607.01736v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2607.01736"
latest_url: "https://arxiv.org/abs/2607.01736"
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
categories: ["cs.LG", "cs.AI", "eess.SY"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3"
datacite_json_sha256: "c4d945b30de8435895a1fd297ee0f5c709f82fd8aa517d7ba1dcdaca7b890b29"
arxiv_abs_html_sha256: "1662ac585cfd3177aa10ff2c70f2d00e86f462d02f43c963cfe355b0f40177a5"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Reward Observability and the Limits of Offline Checkpoint Selection in RSSM World Models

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

- `Digest: October 7–8`; ledger line 389; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Reward Observability and the Limits of Offline Checkpoint Selection in RSSM World Models** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v3; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Author reports that the selected model-based A2C policy (world-model checkpoint 280) scores +189.53 against model-free A2C at +183.67 on 100 held-out episodes, a difference of +5.9 inside the paired bootstrap interval [-23.6, +32.2], using 65.3x fewer real training transitions. ROF does not predict MPC collapse: within-run correlations span -0.71 to +0.79 and 0 of 108 offline summaries beat a permutation null. ([full text](https://arxiv.org/pdf/2607.01736v3))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It gives 9D a citable negative result that offline model-side metrics need not track closed-loop benefit, plus a control-theoretic observable-subspace construction to reuse. It does not deliver a usable offline checkpoint selector. ([full text](https://arxiv.org/pdf/2607.01736v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Model-based A2C essentially matches model-free A2C with far fewer real transitions. — +189.53 and +183.67 (p. 8): "policy (WM 280) scores +189.53 and MF-AC +183.67. The difference of +5.9 is within noise"
- No offline statistic in the screen predicts MPC collapse. — 0 of 108 (p. 14): "0 of 108 beat a permutation null"
- Collapse is common and varies between runs. — five of eight (p. 12): "Collapse is common. In an eight-seed panel trained with identical code, five of eight runs"
- Restricting the reward head to the stochastic latent raises ROF on both GPUs. — 0.284 vs 0.196 (p. 9): "Table 3 and Figure 2 show the same move on both GPUs: the head is forced onto z, and more"
- ROF's within-run correlation with return has no stable sign. — -0.71 to +0.79 (p. 12): "No stable sign. Table 4 shows that the within-run correlation between ROF and closed-loop"

- Boundary (search pipeline): It does not establish a predictor of closed-loop collapse, and the authors say so: ROF does not predict it, no screened offline statistic passes a permutation test, and the best candidate fails out of sample. It also does not show that observability limits behaviour in a setting where it binds (pixels, occlusion, sensor noise), because LunarLander's observation is the full physical state.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2607.01736v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2607.01736
- Versioned PDF: https://arxiv.org/pdf/2607.01736v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-10.xml` (SHA-256 `956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.01736 (captured bytes SHA-256 `c4d945b30de8435895a1fd297ee0f5c709f82fd8aa517d7ba1dcdaca7b890b29`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 389

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

