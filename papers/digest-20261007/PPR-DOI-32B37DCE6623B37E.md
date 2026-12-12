---
type: paper
provenance: external-literature
paper_id: PPR-DOI-32B37DCE6623B37E
title: "Tracking Is Not Permanence: What Video World Models Keep of a Hidden Object"
authors: ["Peng Xie", "Amr Alanwar"]
year: 2026
doi: "10.48550/arxiv.2610.07355"
doi_type: arxiv-repository-doi
arxiv: "2610.07355v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07355"
latest_url: "https://arxiv.org/abs/2610.07355"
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
categories: ["cs.CV", "cs.CL"]
primary_category: "cs.CV"
digest_date: October 7
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938"
datacite_json_sha256: "f32193647711bc6d41bf9eedd3505822045c26b8c2d48f59f4620e1b17894ccc"
arxiv_abs_html_sha256: "a5f7b7c2be749fb08a1c0a524a78adbc21f2a4296baa5dc09924c8460a7ed95f"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Tracking Is Not Permanence: What Video World Models Keep of a Hidden Object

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

- `Digest: October 7`; ledger line 345; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Tracking Is Not Permanence: What Video World Models Keep of a Hidden Object** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): The released V-JEPA 2 predictors lose a hidden moving object within 0.3 s at all three scales (P(present) 0.92 to 0.00 for ViT-H), keep a stationary one in only 13-41% of scenes (copy-last-view 97-98%), and once a box has closed their output carries the ball in 2% of scenes at 0.53 s though the encoder probe reads presence at 1.00 (box contents decodable 0.91-1.00 for 3.5 s). Three thousand predictor-only steps take the containment belief from at most 0.17 to 1.00 (controls 0.00-0.02) and raise IntPhys-2019 from 84.2% to 93.3%, but a no-container curriculum reaches 93.9-94.7%, so the benchmark gain does not track the belief. ([full text](https://arxiv.org/pdf/2610.07355v1))
- `Digest: October 7` relevance and boundary cell (verbatim): High-value test for JEPA/HFN and internal-measurement audits: encoder decodability (1.00) does not predict predictor retention (2%), persistence is installable and mask/data-dependent rather than intrinsic, and a benchmark can improve without the belief. Evidence is synthetic-renderer-based, single model family, threshold decisions over 60 scenes, and without a positive-control ceiling. ([full text](https://arxiv.org/pdf/2610.07355v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Released V-JEPA 2 predictors lose a hidden moving object within about one tubelet (0.27 s) after occlusion under the main dense-context query, at all three scales. — P(present) 0.92 to 0.00 for ViT-H at 0.27 s; below chance between first and second tubelet at all three scales (p. 2): "falling below chance between the first and second tubelet (a two-frame slot, 0.27 s) after occlusion
at all three scales (0.92 to 0.00 for ViT-H)"
- The information is present in the encoder: the ball's presence is linearly decodable at 1.00 (down to 4 px) and a closed box's contents stay decodable for the full 3.5 s within the window, while the deficit is on the predictor side. — encoder probe 1.00 (down to 4 px); box contents 0.91-1.00 for 3.5 s (p. 7): "keep the contents linearly decodable at 0.91–1.00 for the full 3.5 s
after the event (the box never opens in these clips)."
- Read with the encoder's own probe, the predictor's output contains the ball in 2% of scenes shortly after closure and none afterwards, so the gap is not a readout artifact. — 2% of scenes at 0.53 s; 0% afterwards (p. 7): "The encoder’s own probe, applied to the predictor’s output, reads the ball
inside the box in 2% of scenes at 0.53 s and in none afterwards (Appendix I), so the gap is not made
by the readout."
- A trace of the object persists below the decision midpoint: the projection onto the present-absent axis stays above the never-rendered control but below the copy-last-view baseline. — 0.29 of the axis at 0.53 s vs copy 0.73; decreasing 0.43 to 0.33 by 2.93 s (p. 6): "at 0.53 s it lies 0.29 of the axis above the control where
the copy lies 0.73, and from 0.27 s on it stays below the midpoint, decreasing slowly (0.43 to 0.33
by 2.93 s; Appendix I). “Lost” describes the decision, not the information."
- Training interventions show the deficit is not intrinsic to latent prediction: each mask kind on synthetic scenes gives 1.3-1.6 s of carry-over and tube-mask continuation produces it on real video. — 1.3-1.6 s carry-over per mask kind; 1.1 s moving-object decision for v2 temporally-partial predictor (p. 2): "each mask kind we tried on synthetic scenes
yields 1.3–1.6 s of carry-over, continued training with tube masks for 16k steps produces
it on egocentric and internet-style video"
- Three thousand predictor-only steps install a containment belief on synthetic containers (with both controls at zero) and raise IntPhys-2019, but a no-container curriculum matches the gain, so benchmark accuracy does not track the belief. — belief at most 0.17 to 1.00, controls 0.00-0.02; IntPhys 84.2% to 93.3% vs no-container 93.9-94.7% (p. 8): "Three thousand predictor-only steps on synthetic container scenes take the belief that
a ball is inside a visible box from at most 0.17 to 1.00 at every hidden duration up to 2.93 s, for a
moving and a stationary box, with both controls at 0.00–0.02"

- Boundary (search pipeline): Does not establish that video world models as a field lack permanence - only the three tested paradigms, with no positive-control model to fix the probe's ceiling and no two-world real-occlusion test. It does not isolate which mask/data factor causes the carry-over changes, and the strongest training result (container belief 1.00) is on the probe's own renderer. Cosmos keeps a stationary hidden object (+20.7/+18.7 nats against its exit control) but not a carried one (-2.7/-10.3 nats), and IntPhys-2019 gains from curricula do not track the belief.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.07355v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.07355
- Versioned PDF: https://arxiv.org/pdf/2610.07355v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-04.xml` (SHA-256 `04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07355 (captured bytes SHA-256 `f32193647711bc6d41bf9eedd3505822045c26b8c2d48f59f4620e1b17894ccc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 345

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

