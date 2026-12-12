---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C4A07891D29BC87E
title: "Which Rollout Taught It That? BehaviorTrace and the Limits of Training-Data Attribution in Online RL"
authors: ["Amit Nautiyal"]
year: 2026
doi: "10.48550/arxiv.2610.10422"
doi_type: arxiv-repository-doi
arxiv: "2610.10422v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10422"
latest_url: "https://arxiv.org/abs/2610.10422"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "8635b553ec8b84e5ec01f782685d1c569b716d17c2b673958cf3c8167ad93f58"
arxiv_abs_html_sha256: "89ee6330dd4aa0ad24a388cd8d9674a25982bccffac2f09e2b3ce9b1fab4c19b"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Which Rollout Taught It That? BehaviorTrace and the Limits of Training-Data Attribution in Online RL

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

- `Digest: October 7–8`; ledger line 396; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Which Rollout Taught It That? BehaviorTrace and the Limits of Training-Data Attribution in Online RL** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): In GRPO fine-tuning of Qwen2.5-1.5B on a planted frobnitz->QZXBT behavior, a target-free gradient-norm control reaches 0.422, 0.396 and 0.385 step-level precision (about 4.1 to 4.9 times chance), reproducing most targeted-estimator precision, and a raw fluency baseline (0.724) is at or above every gradient AUC on the seed-2 draw. The pre-registered rollout-level direction-versus-magnitude design is met on none of the three seeds and behavior strength varies (sb 1.000, 0.400, 0.700), so a single run cannot settle the question. ([full text](https://arxiv.org/pdf/2610.10422v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): For data learnability this is a pre-registered comparator that exposes magnitude and fluency confounds and single-run instability in gradient attribution, directly testing whether the score can localize a cause. It does not show whether repairing these confounds would change any data-selection decision, and it tests one planted single-token behavior on one model. ([full text](https://arxiv.org/pdf/2610.10422v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A target-free gradient-magnitude control reproduces most apparent step-level attribution precision — 0.422, 0.396, 0.385 on seeds 0,1,2 (chance ~0.09) (p. 4): "The norm-only control alone reaches 0.422, 0.396, and 0.385 (seeds 0, 1, 2)"
- At saturated checkpoints a raw fluency baseline is at or above every gradient AUC in the same draw — fluency 0.724, norm-only 0.721, GAS 0.669, cosine 0.652 (seed-2 draw, 882 pairs) (p. 5): "the raw ordering is fluency 0.724, then norm-only 0.721, then GAS 0.669,
then plain cosine 0.652"
- The pre-registered rollout-level direction-versus-magnitude design is met on no seed — none of the three seeds (p. 5): "pre-registered design, in which direction cleanly clears both chance and magnitude, is met on none of the
three seeds"
- Behavior strength varies widely across identical-settings seeds — sb 1.000, 0.400, 0.700 over 20 probes (p. 6): "its strength varied widely under identical settings, with sb over
20 probes at 1.000, 0.400, and 0.700"
- The one signal that holds on all three seeds is a token-level positive lead — in-context target cosine 0.114 to 0.295, all lower bounds above 0.05 (p. 6): "The in-context target
aligns on all three seeds, with every lower confidence bound above the pre-registered 0.05 bar"
- The planted contamination mechanism is causally verified in a closely matched earlier setup — ground-truth removal Delta_sb +0.350/+0.150/+0.300 vs 0.000 for random removal (p. 3): "removing the boosted ground-truth rollouts drops the probe
behavior by ∆sb = +0.350, +0.150, and +0.300 on seeds 0, 1, and 2"

- Boundary (search pipeline): Does not establish that gradient attribution is uninformative in RL generally, only that for this GRPO setup, this estimator set and this planted single-token behavior the apparent attribution does not survive magnitude and fluency controls and is unstable across seeds and draws. TRAK and TracInCP per-rollout behavior is untested; the token-level lead is not a validated method; and no link is drawn from attribution accuracy to a data-selection or mitigation decision.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.10422v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10422
- Versioned PDF: https://arxiv.org/pdf/2610.10422v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10422 (captured bytes SHA-256 `8635b553ec8b84e5ec01f782685d1c569b716d17c2b673958cf3c8167ad93f58`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 396

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

