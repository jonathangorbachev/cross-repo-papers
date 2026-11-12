---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B8ADA6A2580AE5A6
title: "Beyond Passive Imitation: On-Policy Mid-Training Distillation for Language Models"
authors: ["Ruize Zheng", "Xuyang Liu", "Siyu Ren", "Xiaobing Tu", "Yinggui Wang", "Jinkui Ren", "Xiantao Zhang", "Linfeng Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.13855"
doi_type: arxiv-repository-doi
arxiv: "2611.13855v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13855"
latest_url: "https://arxiv.org/abs/2611.13855"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af"
datacite_json_sha256: "6bde8287d3627a6b27063e82ff91a00a7b59b68f712e35fafec199bc3feda64d"
arxiv_abs_html_sha256: "d262928393cc3a6b5ca611b1634be36866cb7f9a92b20072264daf5509d8c608"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Beyond Passive Imitation: On-Policy Mid-Training Distillation for Language Models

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

- `Digest: November 11`; ledger line 269; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Beyond Passive Imitation: On-Policy Mid-Training Distillation for Language Models** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): On the same 1B-token corpus, NTP mid-training moves Qwen3-1.7B-Base from 76.6% to 18.2% pass@16 on MATH-500 and from 30.5% to 5.5% on Minerva, while the same recipe raises Llama-3.2-3B from 11.2% to 37.0% on MATH-500. OPMD with a 4B teacher reaches 82.8% pass@16 on MATH-500 (+6.2) and with the 14B teacher 36.0% on Minerva (+5.5), on 435,049 anchor prompts per arm. ([full text](https://arxiv.org/pdf/2611.13855v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The comparison is unmatched: NTP trains at 10^-5 while OPMD trains at 10^-6, the NTP run reaches step 1902 against 1699 for the 4B teacher and 1132 for the 14B teacher, and no training-seed replication is reported, so neither the collapse nor the gains can be attributed to the objective alone. It covers one student for OPMD (Qwen3-1.7B-Base) and two for the NTP pilot, on MATH-500 and Minerva. ([full text](https://arxiv.org/pdf/2611.13855v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- With the same NTP recipe on the same corpus, Qwen3-1.7B-Base drops from 76.6% to 18.2% pass@16 on MATH-500 and from 30.5% to 5.5% on Minerva — 76.6 -> 18.2 pass@16 (MATH-500); 30.5 -> 5.5 (Minerva); avg@16 18.5 -> 1.5 and 4.7 -> 0.4 (p. 7): "performance drops precipitously from the base model’s initial 76.6% pass@16 down to 18.2% on
MATH-500 (with avg@16 collapsing from 18.5% to 1.5%) and from 30.5% down to 5.5% pass@16
on Minerva (with avg@16 dropping from 4.7% to 0.4%) in our evaluation."
- The same corpus and objective improve Llama-3.2-3B while degrading Qwen3-1.7B-Base — opposite signs on both benchmarks (p. 2): "Figure 1 reveals opposite outcomes under the same corpus and
training objective: Llama-3.2-3B improves on both benchmarks, whereas Qwen3-1.7B-Base suffers
substantial degradation on both."
- The 4B-teacher OPMD reaches 82.8% pass@16 and 30.5% avg@16 on MATH-500, gains of 6.2 and 12.0 points over the base student — 82.8% pass@16 (+6.2); 30.5% avg@16 (+12.0) (p. 7): "distilling
with the compact Qwen3-4B teacher (Teacher 1) achieves the highest solve rates on MATH-500,
pushing pass@16 to 82.8% (+6.2%) and avg@16 to 30.5% (+12.0%)."
- The 14B-teacher OPMD reaches 36.0% pass@16 and 8.0% avg@16 on Minerva, gains of 5.5 and 3.4 points — 36.0% pass@16 (+5.5); 8.0% avg@16 (+3.4) (p. 7): "scaling to the
Qwen3-14B teacher (Teacher 2) yields the strongest capacity on Minerva, reaching 36.0% pass@16
(+5.5%) and 8.0% avg@16 (+3.4%)."
- All three anchor-selection arms are uniformly downsampled to the same budget of 435,049 training sequences — 435,049 sequences per arm (p. 6): "all arms are uniformly downsampled to an identical budget of 435,049 training
sequences"
- High-entropy anchor selection reaches its peak avg@16 of 31.9% on MATH-500 and 8.1% on Minerva at step 800 — 31.9% and 8.1% avg@16 at step 800 (p. 9): "reaching 31.9% avg@16 on MATH-500 and 8.1% avg@16 on Minerva (both
at step 800)."

- Boundary (search pipeline): Does not establish that OPMD beats a well-tuned NTP baseline, because the two use different learning rates (10^-5 against 10^-6), different step counts and different GPU counts, and no seed replication is reported. It also does not establish that the anchor-entropy rule generalizes beyond one student and two mathematical benchmarks.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13855v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13855
- Versioned PDF: https://arxiv.org/pdf/2611.13855v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13855 (captured bytes SHA-256 `6bde8287d3627a6b27063e82ff91a00a7b59b68f712e35fafec199bc3feda64d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 269

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

