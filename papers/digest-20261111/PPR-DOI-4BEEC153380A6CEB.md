---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4BEEC153380A6CEB
title: "Explain, Then Forget: Recommendation Unlearning under Asymmetric Access Constraint"
authors: ["Haichao Zhang", "Chong Zhang", "Wen Wang", "Shi Qiu", "Peiyu Hu", "Jia Wang"]
year: 2026
doi: "10.48550/arxiv.2610.40658"
doi_type: arxiv-repository-doi
arxiv: "2610.40658v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.40658"
latest_url: "https://arxiv.org/abs/2610.40658"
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
categories: ["cs.IR"]
primary_category: "cs.IR"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892"
datacite_json_sha256: "9789d6cbd4e9b3d2e0702a5ccc7cb2540c0a9c5c721b5a94f68a5907e5a9869d"
arxiv_abs_html_sha256: "0bfde232401889b96914abb68b6b8fb6c33dc21a8e05dd5feef562ce23c2ae90"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Explain, Then Forget: Recommendation Unlearning under Asymmetric Access Constraint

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

- `Digest: November 11`; ledger line 258; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Explain, Then Forget: Recommendation Unlearning under Asymmetric Access Constraint** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; targeted full text; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): On ML-1M with LightGCN at a 1% forgetting ratio, CEU reports HR@10 = 0.7584 and NDCG@10 = 0.2671 while cutting membership-inference ACC@1 from 0.9678 to 0.4789, and at a 10% forgetting ratio it cuts ACC@10 from 0.9801 to 0.6429. Latency is 0.34-6.37 s per request across the six dataset/backbone settings, and replacing causal guidance with random penalties drops NDCG@10 by 19.4% on LightGCN and 20.8% on BPR. ([full text](https://arxiv.org/pdf/2610.40658v2))
- `Digest: November 11` relevance and boundary cell (verbatim): The evidence is aggregate ranking and MIA metrics on three public datasets with one fixed seed, so it shows an attribution-guided intervention can hold utility while lowering MIA accuracy, not that the causal support sets are correct or that the method reproduces retraining behaviour. There is no item-level comparison against the retrained ranking and no held-out-user check. ([full text](https://arxiv.org/pdf/2610.40658v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On ML-1M with LightGCN, CEU's membership-inference accuracy falls sharply relative to the unmodified model. — ACC@1 0.4789 and ACC@10 0.6429, versus Origin 0.9678 and 0.9801 (p. 7): "LightGCN, CEU achieves ACC@1 = 0.4789 and ACC@10 =
0.6429, a substantial drop from Origin’s 0.9678 and 0.9801"
- On Netflix with LightGCN, CEU's ACC@10 falls to chance level. — ACC@10 0.5000 versus Origin 0.9955 (p. 7): "On Netflix with LightGCN,
CEU’s ACC@10 = 0.5000 nearly matches random guessing,
compared to Origin’s 0.9955"
- CEU reports the lowest unlearning latency across datasets and backbones. — 0.34-6.37 s per request (Table V) (p. 7): "CEU consistently achieves the
lowest latency (0.34–6.37 s) across all datasets and backbones"
- Replacing the causal attribution with random penalties collapses ranking quality while also lowering MIA accuracy. — NDCG@10 drops 19.4% on LightGCN and 20.8% on BPR (p. 8): "the noncausal variants trigger a catastrophic performance collapse
(e.g., CEU-Random’s NDCG@10 plummets by 19.4% on
LightGCN and 20.8% on BPR"
- CEU's retained-data utility on ML-1M with LightGCN is reported close to the unmodified model. — HR@10 0.7584, NDCG@10 0.2671 (Table I: Origin 0.7680 and 0.2715) (p. 7): "On ML1M with LightGCN, CEU achieves HR@10 = 0.7584 and
NDCG@10 = 0.2671"
- The optional offline CCI precomputation cost is reported per user with a small cache. — 3.10-10.10 s per user, about 22 KiB per-user cache (Table IV) (p. 8): "is modest (3.10–10.10 s), yielding a compact cache footprint
of approximately 22 KiB that can be amortized across future"

- Boundary (search pipeline): It shows that output-level score adjustment can mimic some effects of retraining on three small recommendation datasets with one fixed seed. It does not show that the adjusted scores track the retrained model's behaviour generally, that the causal support set is identified rather than an optimization artifact, or that the approach transfers to learners whose outputs cannot be re-ranked.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.40658v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.40658
- Versioned PDF: https://arxiv.org/pdf/2610.40658v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-11.xml` (SHA-256 `f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.40658 (captured bytes SHA-256 `9789d6cbd4e9b3d2e0702a5ccc7cb2540c0a9c5c721b5a94f68a5907e5a9869d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 258

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

