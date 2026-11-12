---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B3922180C3FBCCA8
title: "Representational Atoms in Neural Networks"
authors: ["Chenhui Hu", "Pengfei Cao", "Kang Liu", "Jun Zhao"]
year: 2026
doi: "10.48550/arxiv.2611.14168"
doi_type: arxiv-repository-doi
arxiv: "2611.14168v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14168"
latest_url: "https://arxiv.org/abs/2611.14168"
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
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "23474941df841ed947d20396808b27d210970abd72d450c299fc844d178f8a79"
arxiv_abs_html_sha256: "f067598acb99a3eb19d56211cc29b61ab64ca35c977409b161e71658dd8311d7"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Representational Atoms in Neural Networks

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

- `Digest: November 11`; ledger line 319; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Representational Atoms in Neural Networks** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): BiJumpReLU SAEs keep stability above 98 in every setting and have the highest mean fidelity and stability in all eight model–dataset combinations, and stability correlates with judged monosemanticity at Spearman ρ = 0.71 across 40 dataset–model–SAE combinations. On Gemma2-2B, atom combinations raise HowNet sememe F1 from 0.314 to 0.809 with precision unchanged at 0.691 and recall rising from 0.232 to 0.989, while only about 1% of sememes are recovered one-to-one by a single atom. ([full text](https://arxiv.org/pdf/2611.14168v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The framework evaluates dictionaries on reconstruction and on a coherence condition for distinguishability, and the sememe results are set-overlap F1 against HowNet entity lists, so it gives 9D a principled comparator for representational-unit claims but no evidence that an atom is the unit the model computes with or that selecting atoms improves a task decision. The stability–monosemanticity evidence is a rank correlation over evaluated units, with ten sampled units per setting and an LLM judge checked by hand. ([full text](https://arxiv.org/pdf/2611.14168v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- BiJumpReLU has the highest mean fidelity and stability among the compared SAE architectures. — Highest mean on both metrics in all eight model–dataset combinations (p. 5): "Among the evaluated SAE architectures, BiJumpReLU SAEs consistently maintain high fidelity and
stability across all settings, achieving the highest mean value for both metrics in all eight model–dataset
combinations."
- BiJumpReLU keeps a high stability floor across settings. — Stability above 98 in all settings (p. 5): "In contrast, BiJumpReLU SAEs maintain stability above 98 across all settings while
further improving fidelity."
- Stability is positively associated with judged monosemanticity. — Spearman ρ = 0.71, P < 0.001, across 40 dataset–model–SAE combinations (p. 7): "stability is positively correlated with monosemanticity (Spearman ρ = 0.71,
P < 0.001; Fig. 3a)."
- One-to-one sememe–atom correspondence is rare. — About 1% of sememes are recovered by a single atom (p. 8): "cases account for only approximately 1% of all sememes (Fig. 4b)."
- The compositional advantage is not explained by cross-layer search width. — Pearson r = 0.025, 0.006 and −0.032, within the prespecified |r| < 0.10 bound (p. 8): "slopes are negligible and Pearson correlations remain close to zero (r = 0.025, 0.006 and −0.032, respectively)."
- For Gemma2-2B, atom combinations recover sememe entity sets with higher F1 than the best single atom. — Best single atom precision 0.691, recall 0.232, F1 0.314; atom combination precision 0.691, recall 0.989, F1 0.809; ΔF1 +0.495 (p. 29): "Gemma2-2B 0.691 (±0.011) 0.232 (±0.008) 0.314 (±0.008) 0.691 (±0.004) 0.989 (±0.002) 0.809 (±0.003) +0.000 (±0.011) +0.757 (±0.008) +0.495 (±0.008)"

- Boundary (search pipeline): It does not establish causal use: no intervention on an atom is reported, so high fidelity and stability can hold for a direction the model ignores. The sememe alignment is correlational set overlap conditional on the greedy cross-layer search and its grid-selected τP = 0.5 and Nmax = 800, and the identifiability theorem holds only under the stated coherence and minimum-activation-margin conditions. The claim that atoms are the fundamental units of neural representation is therefore a definition plus a fit, not a demonstrated mechanism.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14168v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14168
- Versioned PDF: https://arxiv.org/pdf/2611.14168v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14168 (captured bytes SHA-256 `23474941df841ed947d20396808b27d210970abd72d450c299fc844d178f8a79`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 319

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

