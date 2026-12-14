---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E3EB77ACA873245E
title: "Topology Governs Steerability: Geometry and Causal Control of Physical Variables in V-JEPA 2"
authors: ["Vishal Das", "Vivek Khetan"]
year: 2026
doi: "10.48550/arxiv.2612.18975"
doi_type: arxiv-repository-doi
arxiv: "2612.18975v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18975"
latest_url: "https://arxiv.org/abs/2612.18975"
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
categories: ["cs.AI", "cs.CV", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "de0c14af0c1b4218c65bae0e0a75617f2feca287120025ae3868ee68e559e454"
arxiv_abs_html_sha256: "2dd9e9e4c6fcf8e70e80b98f5b63d52d9a7d20226161e86e30deb62c87833386"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Topology Governs Steerability: Geometry and Causal Control of Physical Variables in V-JEPA 2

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

- `Digest: December 14`; ledger line 139; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Topology Governs Steerability: Geometry and Causal Control of Physical Variables in V-JEPA 2** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): In a frozen V-JEPA 2 ViT-L/16-256 encoder on 16-frame single-disk videos under leak-free top-8 salience pooling and held-out-value evaluation, direction, speed, and acceleration show comparable linear-probe redundancy (71, 69, and 67 INLP rounds to halve R2) and diverge instead by topology: speed and acceleration trace open curves while direction forms a closed ring with an emergent m = 2 axis harmonic (3.1% at L0 to 23.2% at L24) and an unoccupied interior (0/1,148 clips). Straight-line paths across that hollow center produce direction-collapsed ghost states and layer-16 linear steering loses 77% of decay to downstream encoder attention rotation (leaving 25% four blocks later), whereas a single periodic centroid-spline edit keeps 76% (3.6× norm-matched linear steering) and redirects V-JEPA 2’s 12-layer latent predictor onto the target direction (89% of achievable gain vs. 6.6% for linear steering, or 38% at matched size). ([full text](https://arxiv.org/pdf/2612.18975v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Demonstrates for mechanistic interpretability and world-model control that comparable linear-probe redundancy (67–71 INLP rounds) does not guarantee linear steerability when a variable's closed-ring topology and downstream attention rotation push linear edits off-manifold or out of the readout subspace. Bounded to one frozen ViT-L/16-256 checkpoint on simplified 16-frame single-disk clips with mutually exclusive speed/acceleration datasets and latent-predictor (not pixel-decoded) forecasts, so emergence depths and steering margins may shift in cluttered natural video. ([full text](https://arxiv.org/pdf/2612.18975v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Equal readout-round redundancy across direction, speed, and acceleration in 1024-D INLP once rank-2 accounting is controlled — 71, 69, and 67 rounds to halve R2 (p. 10): "Counting independent readouts (rounds) instead gives 71, 69, and 67, virtually identical across all three variables (Figure 3(b), Table 4)."
- Network-generated m = 2 axis-of-motion harmonic grows monotonically with encoder depth — 3.1% (L0) to 23.2% (L24) (p. 11): "Inside V-JEPA 2, m = 2 grows monotonically with depth: 3.1% (L0) → 10.7% (L1) → 15.0% (L8) → 18.7% (L16) → 23.2% (L24)."
- Downstream encoder attention rotates layer-16 linear direction steering away within four blocks — 77% of decay; 25% remaining after 4 blocks (p. 1): "Second, even when linear steering jumps directly to a valid direction at layer 16, downstream encoder attention rotates it away (77% of decay), leaving only 25% of the shift four blocks later."
- Single layer-16 periodic-spline edit redirects V-JEPA 2's 12-layer latent predictor onto the target direction — 89% vs. 6.6% (38% at matched size) (p. 1): "Most importantly, it redirects V-JEPA 2’s 12-layer latent predictor onto the target direction (89% of achievable gain vs. 6.6% for linear steering, or 38% at matched size)."

- Boundary (search pipeline): Tests only a single frozen checkpoint (facebook/vjepa2-vitl-fpc64-256) on synthetic single-disk videos with no multi-seed training checks, requires per-value PCA centroids for spline fitting, and omits sections 5–6 details in the provided excerpt beyond the summary numbers reported in the abstract and introduction.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18975v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18975
- Versioned PDF: https://arxiv.org/pdf/2612.18975v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18975 (captured bytes SHA-256 `de0c14af0c1b4218c65bae0e0a75617f2feca287120025ae3868ee68e559e454`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18975.html` (SHA-256 `2dd9e9e4c6fcf8e70e80b98f5b63d52d9a7d20226161e86e30deb62c87833386`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 139

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
