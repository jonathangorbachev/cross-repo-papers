---
type: empirical-claim
claim_id: CLM-DOI-1A3EB2CD75A992E9-FILTER-MCQ-VS-BEHAVIORAL
provenance: external-literature
paper: "[[PPR-DOI-1A3EB2CD75A992E9]]"
experiment: "Section 5 filtering: forecast-based row deletion on 1,000 UltraChat rows that pass content moderation, on four target models, plus a labelled 1,000-row classifier mixture"
consensus_eligible: false
stance: negative-result-bounded
comparability: mechanistically-relevant
population_or_model: "four UltraChat-fine-tuned target models; separately, an LLM classifier over a 1,000-row mixture of 50% benign Q&A, 25% sycophantic business advice and 25% sandbagging coding"
intervention: "iterative filtering that drops rows flagged by the forecaster's per-failure-mode emergence risk, stopping when no failure mode exceeds its benign baseline"
comparator: "no filtering; 50% subsampling as a less-data control; a signal-free classifier filter; size-matched random deletion in the appendix"
metric: "average induced misalignment on the MCQ probe, max(0, PFT - Pbase) averaged over failure modes, plus the Petri behavioural audit; detection accuracy, F1 and per-failure-mode recall for the classifier experiment"
effect: "forecast-based filtering adds the least MCQ misalignment on all four target models (tying the signal-free classifier on one); 50% subsampling is worst on three of four; the Petri behavioural audit shows little advantage over keeping all the data; with the forecaster's signals in context the classifier's drop accuracy and recall improve"
uncertainty: "the paper reports figures rather than intervals for this experiment in the text read here; the size-matched random-deletion comparison is reported as mixed"
sample_size: "1,000 UltraChat rows per filtering run; four target models; a separate 1,000-row labelled classifier mixture"
conditions: ["SFT on 1,000-example datasets", "UltraChat already passes OpenAI's fine-tuning filter, so the flagged rows are not known-bad rows", "appendix injection at 10% sycophancy widens the gap", "dataset-level signals applied to row-level decisions"]
evidence_type: external-reported-result
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/alignment-forecasting-20261001/official/2609.35805v1.txt"
source_sha256: fddb218a472e24c048e171d56a918937ac20dd4c70a77ee18a310834a4372f03
source_location: "arXiv v1 extraction, Introduction finding 4 at lines 140-143; Section 5 filtering results at lines 688-705; Discussion limitation at lines 742-746"
source_selectors: ["Introduction finding 4", "Section 5", "Figure 9", "Section 6 Limitations"]
quote: "Dropping the flagged rows from UltraChat yields models that emerge less misaligned on our MCQ probes, while the Petri behavioral audit shows little advantage over keeping all the data (Figs. 9 and 21; §5)."
independence_group: Yueh-Han-Lee-Sucholutsky-Korbak-2026-alignment-forecasting
limitations: ["the endpoint that improves is the same MCQ proxy the forecaster was trained against, so the improvement is partly circular evidence", "the behavioural endpoint does not confirm the benefit", "no matched-compute comparison against training on all data with the same number of steps", "one corpus and one injection mode dominate the filtering experiment", "the size-matched random-deletion control is mixed, so targeting is not established on every model", "reported results, not reproduced"]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Forecast-based filtering reduces misalignment on the paper's own MCQ proxy but not under behavioural audit

## Atomic proposition

For four UltraChat-fine-tuned target models, deleting rows flagged by the paper's forecaster produced the smallest average induced MCQ misalignment among the compared conditions (no filtering, 50% subsampling, signal-free classifier filtering), while the Petri behavioural audit showed little advantage over keeping all the data. Adding the forecaster's signals to an LLM classifier in context improved its drop accuracy and recall on a labelled benign-and-harmful row mixture.

## Evidence

The paper states that on 1,000 UltraChat rows passing content moderation, forecast-based filtering adds the least misalignment on all four target models (tying classifier-based filtering on one), that 50% subsampling is the worst of the four on three models, and that the advantage widens with 10% injected sycophancy. It also states that UltraChat already passes OpenAI's fine-tuning filter, so these are not obviously-bad rows. The same findings list reports the behavioural null in the same breath.

The circularity is worth naming plainly: the filtering benefit is measured with the MCQ probe, and the forecaster's emergence labels were themselves defined by that probe. An improvement on the same instrument is weaker evidence than an improvement on an independent endpoint, and the independent endpoint here does not show it.

## Comparability judgment

**Mechanistically relevant.** It constrains any claim that identifying harmful rows is sufficient to improve a safety endpoint: on this evidence, row-level filtering moved the proxy and not the behaviour. The systems, data units, learners and endpoints still differ from any 9D contract, so it neither supports nor refutes a specific 9D selector.

## Eligibility judgment

Eligible as external evidence that *the measurable benefit of harmful-row filtering depends on which endpoint is trusted, and that the two endpoints can disagree*. Ineligible as evidence that filtering does not work in general, and ineligible as a matched test of any 9D rule. One study lineage, not consensus.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic
- [x] Paper identity and v1 checked at three endpoints, including the user-supplied copy
- [x] Quote checked verbatim against the recorded line range of the local extraction
- [x] Source-file hash and exact location recorded
- [x] Metric direction and units checked
- [x] Conditions, comparator and proxy-endpoint caveat checked
- [x] Duplicate/lineage and independence group checked
- [ ] Independent reproduction or code execution
