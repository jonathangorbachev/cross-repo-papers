---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0ACD2EE9FD378F43
title: "One Policy for 100 Household Tasks: Our Solution for the 2026 BEHAVIOR Challenge"
authors: ["Ilia Larchenko", "Gleb Zarin", "Atindra Nair", "Keerti Manney", "Vitaly Kleban", "Mirko Kiefer", "Anjana Yodaiken"]
year: 2026
doi: "10.48550/arxiv.2611.14432"
doi_type: arxiv-repository-doi
arxiv: "2611.14432v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14432"
latest_url: "https://arxiv.org/abs/2611.14432"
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
categories: ["cs.RO", "cs.AI", "cs.CV", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d"
datacite_json_sha256: "fcf19ee229be335db04c49d3015e3c1cc231a02d3b8f053f334c258ff04b85b6"
arxiv_abs_html_sha256: "50be2ceb9c29735689d693684793b20f81ccb5c5564d9b225bde8afae088aa96"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# One Policy for 100 Household Tasks: Our Solution for the 2026 BEHAVIOR Challenge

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

- `Digest: November 11`; ledger line 238; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **One Policy for 100 Household Tasks: Our Solution for the 2026 BEHAVIOR Challenge** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): One checkpoint trained for 200k steps, about one pass over 211M frames, raises Q from 0.260 to 0.371 on the 50 tasks shared with 2025 and scores 0.392 across all 100, with a public submission of 0.446 Q and 27.3% full-task success. On the 14 tasks routed to a GPT-6 Astra agent, mean Q is 0.639 against 0.108 for the learned policy. ([full text](https://arxiv.org/pdf/2611.14432v1))
- `Digest: November 11` relevance and boundary cell (verbatim): Useful as a budget-and-recipe comparator for long-horizon VLA training, but the gain bundles longer training, 50 more tasks, model changes and bug fixes, so no single ingredient is credited. The agent comparison is a 14-task subset chosen for policy weakness, at about 17 times real time. ([full text](https://arxiv.org/pdf/2611.14432v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- One checkpoint raises Q on the 50 tasks shared with 2025 and scores 0.392 across all 100 tasks. — Q 0.260 to 0.371 on the shared 50; 0.392 over all 100. (p. 1): "On the
50 tasks shared with 2025, its Q rises from 0.260 to 0.371; across all 100 tasks it scores 0.392."
- The public submission scored 0.446 Q with 27.3% full-task success and placed ninth overall. — Q 0.446, 27.3% success; ninth overall and first among independent teams; self-reported on instances 301-310. (p. 10): "On the public instances, our
submission achieved a Q of 0.446 and a success rate of 27.3%."
- The agent route beats the learned policy on the 14 tasks routed to it. — Mean Q 0.639 versus 0.108 for the learned policy; 106 of 140 agent episodes in the public results. (p. 10): "Across the 14 tasks, Astra’s mean Q was 0.639, against
0.108 for the learned policy alone (Figure 11)."
- A gradient-noise probe attributes most variance to observation choice and augmentation, and the new sampler halves the flow term. — In the 2025 setting at K=15: flow draws 21%, augmentation 38%, observations 42% of gradient variance; stratification halved the flow term and antithetic pairs removed another 17%. (p. 6): "In the 2025 setting (K = 15 independent
draws) the flow draws made up 21% of the gradient variance,
augmentation 38% and the choice of observations 42%."
- The pretrained SigLIP attention had content-free sink cells before registers, scratch tokens and sinks were added. — 12 hottest cells took 31.9% of all image attention; cell (12,1) alone up to 29% of the right-wrist camera, with norm 313 against a mean of 22. (p. 4): "The 12 hottest cells
took 31.9% of all image attention, and cell (12,1) alone up to
29% of the right-wrist camera."
- Semantic stages replace equal-time stages, which match the annotated steps poorly. — 413 semantic stages (2-9 per task) replace 1,093 time stages; on average only 50% of a time stage's frames belong to its most common annotated step. (p. 4): "On average only 50% of the frames
of a time stage belong to its most common annotated step
(0.17–0.82 per task); 57% of the 1,093 time stages of the 100
tasks have no step that covers more than half of their frames"

- Boundary (search pipeline): Does not establish which ingredient produced the rise from 0.260 to 0.371: longer training, 50 additional tasks, model changes and bug fixes all changed together, and the two years ran on different simulator versions. The 0.639 figure is a mean over 14 tasks chosen because the learned policy was weak, not a 100-task result.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14432v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14432
- Versioned PDF: https://arxiv.org/pdf/2611.14432v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-32.xml` (SHA-256 `94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14432 (captured bytes SHA-256 `fcf19ee229be335db04c49d3015e3c1cc231a02d3b8f053f334c258ff04b85b6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 238

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

