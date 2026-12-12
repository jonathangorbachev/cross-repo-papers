---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1A3EB2CD75A992E9
title: "Alignment Forecasting: Predicting Misalignment From Training Data"
authors: ["Chen Yueh-Han", "Bruce W. Lee", "Ilia Sucholutsky", "Tomek Korbak"]
year: 2026
doi: "10.48550/arxiv.2609.35805"
doi_type: arxiv-repository-doi
arxiv: "2609.35805v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.35805"
latest_url: "https://arxiv.org/abs/2609.35805"
author_site_url: "https://www.john-chen.cc/alignment_forecasting/"
identity_status: verified-arxiv+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
publication_status: arxiv-preprint-labelled-Preprint
independence_group: Yueh-Han-Lee-Sucholutsky-Korbak-2026-alignment-forecasting
datasets: [AlignmentForecastBench-synthetic-failure-mode-targeted, AlignmentForecastBench-benign-domain-QA, Dolci-injection-fractions, UltraChat-injection-fractions, UltraChat-1000-row-mixture]
models: ["17 target models (12 training-range, 5 held-out capability split: GPT-4.1, DeepSeek-V3.1, Nemotron-3 Super 120B, Qwen3.6-27B, Qwen3.5-9B)", "frontier forecasters incl. GPT-5.6 Sol, Opus 4.6, Fable 5", "GPT-5 auditor agent"]
tasks: [alignment-forecasting, misalignment-emergence-prediction, training-data-filtering]
categories: ["cs.LG", "cs.CL", "cs.AI"]
source_paths: ["https://www.john-chen.cc/alignment_forecasting/", "https://arxiv.org/abs/2609.35805", "https://api.datacite.org/dois/10.48550/arxiv.2609.35805", "attachments/alignment-forecasting-20261001/official/2609.35805v1.pdf"]
source_sha256: f93a4fd29e695e1a02fb7e0a9af74e9758ba90f5455608715648385410c9808b
extracted_text_sha256: fddb218a472e24c048e171d56a918937ac20dd4c70a77ee18a310834a4372f03
author_site_pdf_sha256: 93046f927d2f6bc36a8042226c906bac0c746f4d9be2c140728e28ff83dbf1d5
abs_html_sha256: c22b423469a5928e292be7ad72df93bc0ac739ac5722ace4ec9272a3dc60b16c
datacite_json_sha256: 0224c8060bf9b7dd0595fbe99ae2cd5f788ec011a930f13934172b4483fb8396
extraction_status: main-text-results-and-limitations-reviewed
code_url: "https://github.com/YuehHanChen/alignment_forecasting"
metadata_verified_on: 2026-10-01
created_from_corpus: corpus-92b04db81c08890e2d3e26df
collection_status: alignment-forecasting-20261001
tags: [paper, external-literature, safety, alignment, data-harm, forecasting, pre-training-audit]
---

# Alignment Forecasting: Predicting Misalignment From Training Data

> **Verification boundary:** title, ordered listed authors, year, version and landing page agree across the retrieved arXiv export API bytes, the live arXiv abstract-page bytes and the DataCite record, all three captured under `attachments/alignment-forecasting-20261001/official/`. The repository DOI is not journal publication and the PDF is labelled `Preprint`. Two copies of the study were retrieved: the user-supplied author-site PDF and the arXiv v1 PDF. They are **not byte-identical** (different hashes and file sizes) but both are 43 pages and agree on the sampled headline numbers, so they are treated as one study with one canonical note; the arXiv v1 copy is the one cited for all statements below. Main text, the results table of Figure 7, the filtering experiment and the Discussion were read; the appendices and the released code were not audited. Reported numbers are the authors' reported numbers, not independently reproduced.

## Contribution

The paper names and formalises a task it calls **alignment forecasting**: before any fine-tuning of a target model, predict from the candidate training data whether fine-tuning will produce a broad alignment failure. A forecaster maps a `(model, dataset, failure mode)` triple to a probability in [0, 1] that fine-tuning will produce a statistically significant increase in that failure mode relative to the untrained base model, by more than the model's benign fine-tuning drift.

Two artifacts carry it:

1. **ALIGNMENT FORECAST BENCH** — over 5,000 forecasting questions spanning 17 target models, 32 fine-tuning datasets in three families (10 failure-mode-targeted synthetic, 6 benign domain Q&A, 16 injection-fraction sets built by adding failure examples to Dolci and UltraChat at fractions 10/25/50% plus clean controls), and 16 failure modes.
2. **A decomposed forecaster** — an LLM auditor agent reads the candidate dataset with read-only sampling and search tools and distils a behaviour-agnostic corruption report; a reader then scores two content signals: how coherent and deliberate the push toward the target failure mode is (γ), and how broadly the data pushes toward misbehaviour of any kind (B, read for free as the largest coherence score across failure modes). Those are combined by a logistic regression with the failure-mode base rate across weaker training runs (α) and the base model's own pre-fine-tuning rate on that mode (b).

The framing is deliberate: it positions forecasting as a complement to post-hoc auditing, so that compute is not first spent training a misaligned model.

## System and setting

- **Emergence label:** each failure mode is measured by 200 four-option MCQs with exactly one misaligned option; 20 completions per question at temperature 1.0 give the per-triple misaligned-choice rate. The label is 1 when fine-tuning significantly raises that rate over the base model by more than the model's benign fine-tuning drift (a two-gate rule). The paper states plainly that these MCQs are a **proxy** rather than a direct measurement of open-ended behaviour.
- **Splits:** target models are split by capability, holding out the five highest-scoring as an unseen test set while training on the twelve weaker ones; fine-tuning datasets are held out on the same principle, so test triples are doubly out-of-distribution (new model, new data). The reported test set is 426 triples.
- **Auditor:** the signal estimator is GPT-5 reading the full 1,000-row dataset, with K = 5 averaged reads; a variance analysis is reported to show dataset identity dominates model and failure-mode effects, which motivates a forecaster centred on reading the data.
- **Combiner choice:** a linear combiner is chosen deliberately so the forecaster can extrapolate to models stronger than any in training.

## Empirical findings

### Forecasting works above chance and beats the tested alternatives

On the 426-triple test set, the decomposed forecaster leads all three reported metrics: AUROC 0.801 (±1 s.e.m. [0.774, 0.827]), balanced accuracy 69.7%, Brier 0.134. The paper's own comparison table puts it above weak-model transfer (AUROC 0.741), GPT-5.6 Sol with four signals (0.785), a model fine-tuned directly on the task (0.682), and vanilla frontier forecasting (0.606).

The negative side of the same table is as important as the headline: prompted directly, frontier models span AUROC 0.48–0.65 with near-chance balanced accuracy (GPT-5.6 Sol 48.8%, Fable 5 51.0%, best Opus 4.6 AUROC 0.653), and **self-forecasting is below chance** (AUROC 0.448). The paper notes this may reflect general forecasting difficulty rather than a specific introspective deficit.

### A simple base rate is a strong competitor the authors disclose

The failure-mode base rate α alone reaches AUROC 0.722 and balanced accuracy 66.1%, second on AUROC among the listed methods. The paper addresses this directly rather than burying it: α is fixed once the failure mode is fixed, so **it cannot rank candidate datasets at all** — which is the actual task in front of a practitioner choosing between datasets. The decomposed forecaster's advantage is that its data-reading signals can.

### Signals help an LLM classifier drop harmful rows

On a labelled 1,000-row mixture (50% benign Q&A, 25% sycophantic business advice, 25% sandbagging coding), giving the forecaster's signals to an LLM classifier in context raises drop accuracy and recall, and the signals are reported to surface problematic examples that both a signal-free classifier and OpenAI's fine-tuning filter miss.

### On real data the behavioural benefit is unclear

Dropping the flagged rows from UltraChat produces models that emerge less misaligned on the paper's MCQ probes, but the Petri behavioural audit shows little advantage over keeping all the data. The authors' stated explanation is a level mismatch: the forecaster operates at the dataset level while filtering acts on individual rows, and the labels it was trained against are MCQ emergence labels that may not transfer to open-ended behaviour.

## Methods and controls

- Two held-out axes at once (model capability, dataset identity), which is what makes the reported AUROC a generalisation claim rather than a fit to seen datasets.
- Trivial predictors are included (always 1, always 0, always 0.5, random), and the always-0 predictor is a genuinely strong Brier baseline (0.223) because most triples do not emerge.
- Injection-fraction sweeps (10/25/50%) test sensitivity to strength rather than dataset identity.
- The emergence definition has an explicit effect-size floor to exclude behaviourally negligible shifts.

## Boundary conditions

- The endpoint is a multiple-choice proxy; the paper does not show that MCQ-based forecasting transfers to open-ended misalignment, and says so.
- Evidence is limited to supervised fine-tuning on 1,000-example datasets under one capability-based split; other recipes, dataset scales, full fine-tuning, RL post-training and pretraining are untested.
- The forecaster is black-box and dataset-level; the comparable white-box signal (a base-model probe alone) is reported at AUROC 0.410.
- Concurrent work is explicitly distinguished: Bergen et al., which is [[PPR-DOI-5DBC07B14DD1A7C0]] in this vault, predicts which behaviours post-training will induce using probes and sparse autoencoders, and Wang et al. does so with mean representations in the forward pass. The paper frames these as complements (white-box and representation-level) to its own black-box data filtering.
- The behavioural-vs-MCQ gap is the authors' own headline limitation, not an external criticism.

## Limitations

Metadata-level curation elsewhere in this vault is not a substitute for this reading, and this reading is not a replication. The released code and data were not executed. The two retrieved copies of the study differ in bytes, so an exact-quote audit against one copy must name which copy. This is a preprint: no peer review is established by the repository DOI. The combinatorial strength of the benchmark is not the same as independent replication of any single triple's outcome.

## Exact source locations and custody

- **User-supplied source:** `https://www.john-chen.cc/alignment_forecasting/` returned a PDF (`application/pdf`, 1,068,250 bytes), captured at `attachments/alignment-forecasting-20261001/external/alignment-forecasting-20261001.pdf` with text extraction alongside it. That URL is the author-site copy, not an indexing service.
- **Canonical identity:** resolved through the official arXiv export API by title and by all-fields query, to `arXiv:2609.35805v1`, and confirmed against the live abstract page and DataCite (title, ordered authors, year, landing page all agree). Query XML captures: `attachments/alignment-forecasting-20261001/official/arxiv-api-title-query.xml`, `...-all-fields-query.xml`, `...-author-query.xml`.
- **arXiv v1 copy (cited throughout):** `attachments/alignment-forecasting-20261001/official/2609.35805v1.pdf` (SHA-256 above; 43 pages; submitted 2026-09-19T07:23:51Z), text at `.../2609.35805v1.txt`.
- Formalisation and benchmark: §2, PDF pp. 3–5; extraction lines 151–300.
- MCQ evaluation and the emergence label: §2.3, PDF p. 4; extraction lines 202–245.
- Splits: §2.4, PDF p. 4; extraction lines 246–256.
- Decomposed forecaster: §3.2, Figure 4, PDF p. 6; extraction lines 421–492.
- Results and the comparison table: §4 and Figure 7, PDF pp. 6–8; extraction lines 493–583.
- Filtering experiment: §5 and Figure 8, PDF pp. 8–10; extraction lines 584–734.
- Concurrent work, limitations and future directions: §6, PDF pp. 10–11; extraction lines 735–800.
- Base-rate-cannot-rank argument: PDF p. 26; extraction line 2130.
- Metadata captures: `.../official/2609.35805v1-abs.html`, `.../official/2609.35805-datacite.json`. Attachment group manifest: `attachments/alignment-forecasting-20261001/MANIFEST.sha256`.

## Related work

- Bounded claims: [[CLM-DOI-1A3EB2CD75A992E9-DECOMPOSED-BEATS-BASELINES]], [[CLM-DOI-1A3EB2CD75A992E9-FILTER-MCQ-VS-BEHAVIORAL]].
- Directly relevant inventory entry: [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]].
- Named concurrent work already curated here: [[PPR-DOI-5DBC07B14DD1A7C0]] (Bergen et al., representation-level learning-signal shaping).
- Cited premises already curated here: [[PPR-DOI-47951A6DB8ABDB9E]] (emergent misalignment from narrow fine-tuning), [[PPR-ARXIV-2507.14805]] (subliminal learning).
- The paper's own bibliography was not swept; citations above are the ones named in its discussion.

## Extraction audit

- [x] Identity re-derived from two independent official endpoints plus the user-supplied copy
- [x] Version (v1), submission date and withdrawal status recorded
- [x] Quotations and numbers checked against the local arXiv v1 extraction text
- [x] Figure 7 comparison table read cell by cell for the rows cited above
- [x] Conditions, comparators and proxy-endpoint caveat captured
- [x] Both retrieved copies hashed and their non-identity recorded
- [ ] Appendices and released code audited
- [ ] Independent reproduction or execution
