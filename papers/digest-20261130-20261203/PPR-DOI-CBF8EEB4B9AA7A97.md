---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CBF8EEB4B9AA7A97
title: "Generative Curation Yields Bigger and Better Data for Pretraining LLMs"
authors: ["Michael J. Ryan", "William Held", "Suhas Kotha", "Yejin Choi", "Diyi Yang", "Percy Liang"]
year: 2026
doi: "10.48550/arxiv.2612.02061"
doi_type: arxiv-repository-doi
arxiv: "2612.02061v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02061"
latest_url: "https://arxiv.org/abs/2612.02061"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "c0e21809f3b47916506d1cea434613ce71c6b3bafa7c26cd83a7189fa2bef460"
arxiv_abs_html_sha256: "75d035cd2d66d9610490cf2ca91282e2810fa714aa67344862d0740766107f7b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Generative Curation Yields Bigger and Better Data for Pretraining LLMs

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

- `Digest: November 30–December 3`; ledger line 117; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Generative Curation Yields Bigger and Better Data for Pretraining LLMs** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): On the DCLM 400M-1x Common Crawl pool (10,364 WARC files), Generative Curation with a distilled Qwen3-8B curator (GC-LLM) yields 128.3B unique tokens—13.5× as many as DCLM (9.5B) and 1.3× as many as Nemotron-CC (95.2B)—and lowers bits per byte (bpb) across 157M, 1B, and 2.9B models on two evaluation suites by up to 12.9% versus both baselines. Distilling GC-LLM into GC-Cascade (103.5B tokens; FastText, 26M-param transformer, 68M-param ModernBERT, and a Resiliparse Rust fork) retains 94.6% filtering agreement (0.871 F1 at 921× throughput), lowers 2.9B Olmix best observed bpb by 7.6–14.6% against baselines (further reducing best observed bpb relative to GC-LLM by 5.3–9.1% on 1B and 2.9B models), and produces the 17.1T-token Atlantic-CC dataset. ([full text](https://arxiv.org/pdf/2612.02061v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly relevant to pretraining data curation and scaling: shows that replacing heuristic extractors and aggressive quality filters with a coverage-preserving spec distilled into an at-most 5.3×10^21-FLOP cascade preserves topic diversity while extending data-constrained loss frontiers. Sharp boundaries: from-scratch pretraining evaluations reach 2.9B parameters on the 10,364-WARC pool using epoching as a scarcity proxy (continued pretraining in Table 10 reaches 14B, and Appendix O sweeps {100, 500, 1k, 2k, 3k} WARCs), baselines are not decontaminated whereas Generative Curation and Resiliparse are, Olmix mixing fits directly to the 51-task eval suite, and pages 10–41 (plus parts of 9 and 42) are omitted, leaving multi-seed details unverified. ([full text](https://arxiv.org/pdf/2612.02061v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Unique token yield of GC-LLM relative to DCLM and Nemotron-CC on the fixed Common Crawl pool — 13.5× DCLM, 1.3× Nemotron-CC (128.3B vs. 9.5B and 95.2B) (p. 1): "On a fixed pool of Common Crawl data, GC-LLM yields 13.5× as many training tokens as DCLM and 1.3× as many as Nemotron-CC."
- Filtering agreement and further bpb reduction of GC-Cascade over 1B and 2.9B models — 94.6% agreement; 5.3–9.1% lower best observed bpb (p. 1): "GC-Cascade agrees with the LLM curator on 94.6% of filtering decisions and further reduces best observed bpb by 5.3–9.1% on 1B and 2.9B models."
- Filter cascade throughput and F1 agreement against full GC-LLM Qwen3-8B — 0.871 F1 at 921× throughput (p. 5): "After tuning the thresholds, it reaches 0.871 F1 agreement with our GC-LLM system while achieving 921× the throughput."
- 2.9B Olmix bpb improvement of GC-Cascade over baseline datasets on the fixed pool — 7.6–14.6% lower best observed bpb (p. 7): "GC-Cascade gets 7.6–14.6% lower best observed bpb on Olmix Evals than baselines at 2.9B."

- Boundary (search pipeline): Main pretraining runs cap at 2.9B parameters on a single 10,364-WARC pool without multi-seed variance; decontamination is applied to Generative Curation and Resiliparse but omitted for baselines; Olmix re-weighting optimizes directly against the 51-task Olmix eval suite; Atlantic-CC (17.1T tokens) is not trained at full scale in visible sections; and pages 10–41 (including Sections 6.3–7 and Appendices A–N middle) are omitted from the digest text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.02061v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.02061
- Versioned PDF: https://arxiv.org/pdf/2612.02061v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02061 (captured bytes SHA-256 `c0e21809f3b47916506d1cea434613ce71c6b3bafa7c26cd83a7189fa2bef460`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02061.html` (SHA-256 `75d035cd2d66d9610490cf2ca91282e2810fa714aa67344862d0740766107f7b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 117

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
