---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D42DC1A6B775F90F
title: "The Factorization Was the Circuit: Chinese Remainder Theorem in Transformers"
authors: ["Nguyen Huu Danh"]
year: 2026
doi: "10.48550/arxiv.2612.14046"
doi_type: arxiv-repository-doi
arxiv: "2612.14046v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14046"
latest_url: "https://arxiv.org/abs/2612.14046"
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
digest_date: 2026-12-10
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "552c4c899ac7648b3ed3290641febd96fe76002756f1daa5de6f7876841fe31d"
arxiv_abs_html_sha256: "d23d5d5c575df3a39153afbfd22441f7499bf9c76d6a479be5b485565c8d3abe"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# The Factorization Was the Circuit: Chinese Remainder Theorem in Transformers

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

- `Digest: December 10`; ledger line 161; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **The Factorization Was the Circuit: Chinese Remainder Theorem in Transformers** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Across nine analyzed 1-layer, no-LayerNorm transformers (d_model = d_mlp = 512; among 40 trained over nine primes, 25 grokked), ablating a CRT band drops its decode to baseline chance in most components (five depart) while off-diagonal streams stay at 0.960 or above (non-CRT control at 0.998 or above), counterfactual patching transplants the source residue on 0.762 to 1.000 of inputs (others at 0.953 or above), and restricting to all CRT bands preserves joint accuracy at 0.966 to 1.000 versus 0.003 to 0.018 at random initialization. Across all streams, CRT bands hold 0.96 to 1.00 of neurons' spectral energy (vs. 0.12 to 0.51 at random initialization), prime-stream harmonic clusters form tori whose operand-a rotation gives the predicted output on 0.97 to 1.00 of inputs (controls at most 0.03), and in p = 113 mod-16 GELU ablating orders 2, 4, 8, 16 drops their decode to 0.920, 0.876, 0.622, 0.428 with lower orders at 0.98 or above. ([full text](https://arxiv.org/pdf/2612.14046v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Matters for mechanistic interpretability and grokking dynamics by showing that when modular exponentiation factors via discrete log and CRT, key Fourier frequencies, head alignment (two of four OV heads in all nine models), and MLP torus or quotient-tower geometry are predictable a priori from modulus factorization, emerging early and growing through cleanup to about 80 in two heads. Sharp boundary: limited to 1-layer, no-LayerNorm models of width at most 512 on cyclic modular exponentiation, leaving the query-key circuit, W_E discrete-log ordering, and prime-power computation algorithm uncharacterized, with five anomalous ablation components, one control-patching exception, and Apple MPS training indeterminism. ([full text](https://arxiv.org/pdf/2612.14046v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Band counterfactual patching transplants the targeted CRT residue while preserving other streams and controls across all nine models. — 0.762 to 1.000 source follow; >=0.953 others; >=0.968 non-CRT controls (p. 6): "The transplanted residue follows the source on 0.762 to 1.000 of inputs across the nine models. Every other component keeps the target at 0.953 or above, and the non-CRT control rows at 0.968 or above, with one exception reported in Appendix Q."
- Restricting MLP output to CRT bands preserves joint answer accuracy compared to randomly initialized networks. — 0.966 to 1.000 joint accuracy vs. 0.003 to 0.018 random init (p. 6): "keeping all CRT bands preserves the answer at 0.966 to 1.000 joint accuracy across the nine models, against 0.003 to 0.018 for the same restriction on a randomly initialized network."
- MLP neurons concentrate almost all spectral energy within the predicted CRT bands relative to random initialization. — 0.96 to 1.00 spectral energy vs. 0.12 to 0.51 random init (p. 7): "The CRT bands hold 0.96 to 1.00 of the neurons’ spectral energy, against 0.12 to 0.51 in randomly initialized networks."
- Ablating individual orders of the mod-16 prime-power band in p = 113 GELU produces a hierarchical staircase drop affecting own and higher orders. — 0.920, 0.876, 0.622, 0.428 decode (lower orders >=0.98) (p. 9): "In the GELU model, ablating order 2, 4, 8, 16 brings their decode down to 0.920, 0.876, 0.622, 0.428, while the lower orders stay at 0.98 or above."

- Boundary (search pipeline): Only 25 of 40 trained models grok to 100% (12 of the other 15 settle between 99.75% and 99.99%), and the main mechanistic tables cover 9 models over three primes ($p = 83, 127, 131$); mod-2 probes are near 1.0 before and after MLP throughout training, five components depart from baseline chance under ablation (deferred to Appendix Q, omitted in excerpt), and $p = 131$ GELU seed 17 snapshots stop 1,500 epochs after grokking.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14046v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14046
- Versioned PDF: https://arxiv.org/pdf/2612.14046v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14046 (captured bytes SHA-256 `552c4c899ac7648b3ed3290641febd96fe76002756f1daa5de6f7876841fe31d`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14046.html` (SHA-256 `d23d5d5c575df3a39153afbfd22441f7499bf9c76d6a479be5b485565c8d3abe`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 161

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
