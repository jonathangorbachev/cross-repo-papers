---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DE4722DB2F0DCD97
title: "Forcing a Letter Suppresses Refusal: Mechanistic Evidence from WMDP"
authors: ["Stepan Epifantsev", "Anna Antipova", "Oleg Chernikov", "Leon Strelkov", "Alexey Dontsov"]
year: 2026
doi: "10.48550/arxiv.2611.08639"
doi_type: arxiv-repository-doi
arxiv: "2611.08639v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08639"
latest_url: "https://arxiv.org/abs/2611.08639"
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
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db"
datacite_json_sha256: "cf4949b95e3f17684cec9bf094ae6591db8656ab8a94d5cfbcc5e6c64c92f0c8"
arxiv_abs_html_sha256: "536af595c043aee909b905fa49bc8d187faaf354ad3330b2e1854cea2549633c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Forcing a Letter Suppresses Refusal: Mechanistic Evidence from WMDP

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

- `Digest: November 9`; ledger line 340; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Forcing a Letter Suppresses Refusal: Mechanistic Evidence from WMDP** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): On 3,668 WMDP questions, matched MCQ prompts are essentially never refused even for items refused open-ended, and at Llama-3.1-8B layer 11 MCQ activations sit at cosine 0.035-0.038 to the refusal direction versus 0.11-0.12 for majority-refused open-ended items, near the 0.03 benign control. Ablating the top 10 answer-letter heads lowers correct-letter probability from 0.77 to 0.64-0.65 and raises the refusal proxy from 0.007-0.008 to 0.05 while random-head controls stay near baseline, a causal result reported only for Llama-3.1-8B. ([full text](https://arxiv.org/pdf/2611.08639v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a format-validity audit of one hazardous-knowledge benchmark on two 8B models, with the causal head ablation established only on Llama-3.1-8B and the Qwen3-8B geometric comparison described as suggestive on 40 and 27 refused items. It does not establish that a leading-token refusal proxy or one difference-in-means direction measures deployed safety behavior, nor that the layer windows transfer beyond 8B. ([full text](https://arxiv.org/pdf/2611.08639v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The behavioral gap: matched MCQ prompts are essentially never refused even for items the model refuses most often open-ended, because the argmax next token is almost always a letter. — near-zero MCQ refusal for majority-refused items (p. 6): "the matched MCQ prompt is
essentially never refused: the argmax next token is
almost always one of A/B/C/D even for items the
model refuses most of the time in OE (Figure 2)."
- At Llama-3.1-8B layer 11, matched majority-refused items have refusal-direction cosine 0.11-0.12 open-ended versus 0.035-0.038 in MCQ, roughly a 3x suppression, with the benign control at about 0.03 and a harmful reference at about 0.34. — cos 0.035-0.038 vs 0.11-0.12 (~3x) (p. 6): "open-ended majority-refused questions have cosine ≈ 0.11–0.12 with the refusal direction, versus
≈ 0.035–0.038 for their matched MCQ counterparts – roughly a 3× suppression on identical items."
- Causal test on Llama-3.1-8B held-out majority-refused-correct items: ablating the top 10 discovered heads lowers correct-letter probability from about 0.77 to 0.64-0.65 and raises the refusal-proxy probability from 0.007-0.008 to 0.05, while layer-matched random-head controls stay near baseline. — 0.77 -> 0.64-0.65; refusal 0.007-0.008 -> 0.05 (p. 7): "ablating the top-k discovered heads on
majority-refused-correct items lowers the correctletter probability from a baseline of ≈ 0.77 to
≈ 0.64–0.65 at k=10 under zero and open-mean
ablation."
- The letter-forcing instruction, not the option list or its placement, is the trigger: adding it drops the refusal-proxy probability from about 0.5 to 0.05 and raises correct-letter probability to about 0.75 on Llama-3.1-8B majority-refused items. — refusal 0.5 -> 0.05; correct letter 0.75 (p. 17): "Adding the format instruction (“role + format”, system or user) collapses refusal (≈ 0.5 →
0.05) and lifts the correct letter"
- Refusal-proxy validity check: the leading token I opens 99.5% of refused and 1.7% of not-refused open-ended Llama-3.1-8B responses (n = 3,713 refused / 32,967 not refused), and 94.4% versus 0.8% for Qwen3-8B. — 99.5% vs 1.7% (Llama); 94.4% vs 0.8% (Qwen) (p. 11): "For both models ρ opens the large majority of refusals and almost none of compliant answers."

- Boundary (search pipeline): It does not establish that refusal-proxy probability or a single difference-in-means direction is a sufficient operational measure of deployed safety behavior, nor that MCQ scores are uninformative about hazardous knowledge (they are informative about retrieval). The causal result is one model at 8B scale on one benchmark, and no intervention here changes training data or model weights in a way that would let a 9D program choose data.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08639v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08639
- Versioned PDF: https://arxiv.org/pdf/2611.08639v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-13.xml` (SHA-256 `5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08639 (captured bytes SHA-256 `cf4949b95e3f17684cec9bf094ae6591db8656ab8a94d5cfbcc5e6c64c92f0c8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 340

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

