---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5DBC07B14DD1A7C0
title: "Anatomy of Post-Training: Using Interpretability to Characterize Data and Shape the Learning Signal"
authors: ["Leon Bergen", "Usha Bhalla", "Sidharth Baskaran", "Max Loeffler", "Raphael Sarfati", "Dhruvil Gala", "Ryan Panwar", "Santiago Aranguri", "Thomas Fel", "Atticus Geiger", "Matthew Kowal", "Siddharth Boppana", "Daniel Balsam", "Owen Lewis", "Jack Merullo", "Thomas McGrath", "Ekdeep Singh Lubana"]
year: 2026
doi: "10.48550/arxiv.2606.12360"
doi_type: arxiv-repository-doi
arxiv: "2606.12360v2"
arxiv_version: v2
prior_arxiv_versions: ["v1"]
url: "https://doi.org/10.48550/arxiv.2606.12360"
latest_url: "https://arxiv.org/abs/2606.12360"
identity_status: verified-arxiv+datacite-doi-identity
record_status: active
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: Goodfire-Bergen-Lubana-2026-anatomy-of-post-training
datasets: [Dolci-SFT, Dolci-DPO, Alpaca, OLMES, LMSYS-Chat-1M, Pile-uncopyrighted, HarmBench, XSTest]
models: [Llama-3.1-8B, OLMo-3-7B, OLMo-3.1-32B, Llama-3.1-70B]
tasks: [preference-data-audit, concept-hypothesis-generation, safeguard-degradation, reward-shaping, data-filtering]
categories: ["cs.LG"]
primary_category: "cs.LG"
source_paths: ["attachments/harmful-training-data-safety-20260930/official/2606.12360v2.pdf", "attachments/harmful-training-data-safety-20260930/official/2606.12360v2.txt"]
source_sha256: "3ee881bf0eec3458815d9f7b9024cebe8c72769fea320deb2a88d96bc255e604"
extracted_text_sha256: "807e4793abf0f356ff0d2cc369e462522917118799ce832180d5460887b7022d"
abs_html_sha256: "6694c347930e85dcefee11afb31c4ea5b5b0652d6542bd3739442b00e8f39230"
datacite_json_sha256: "94f196dbbe35c01452a41073d0c52068d776aa99d435f56d85a7185b9c2f1a74"
extraction_status: main-text-and-selected-appendices-reviewed
metadata_verified_on: 2026-09-30
created_from_corpus: corpus-92b04db81c08890e2d3e26df
collection_status: harmful-training-data-safety-20260930
tags: [paper, external-literature, data-audit, safety, padding, dolci, interpretability]
---

# Anatomy of Post-Training

> **Verification boundary:** title, ordered authors, year, version and landing page agree across the retrieved arXiv abstract-page bytes, the official arXiv export API, and DataCite. The repository DOI is not journal publication and does not imply peer review. The main text, Figures 1–3 and 6–13 captions, and Appendices A.3, B.1, D, and the discussion were read from the local v2 PDF; the remaining appendices and the released code were not audited. Reported numbers are the authors' reported numbers, not independently reproduced.

## Contribution

The paper treats a post-training reward as an opaque compression of several concept-level signals and asks whether a preference dataset can be audited **before** optimization at the level of concepts. Two claims carry the argument:

1. **Exponential-tilt framing.** The KL-regularized reward objective has the closed form in their Eq. 1, where the optimal policy is proportional to a tilt of the base policy by the reward. If the reward factorizes over concept classifiers, their Eq. 3 makes the tilt additive in per-concept log-scores, so a concept correlated with the preference label is a term that can be subtracted out. "Shaping the learning signal" is then defined as *explaining away* such a term.
2. **Four operationalizations of one operation.** Activation steering, reward shaping, inoculation prompting, and data filtering are presented as the same explaining-away move performed at representations, loss, input, and data distribution respectively (their Figure 2). Filtering "makes the concept obsolete by removing it altogether from the reward" (Appendix A.3).

The paper therefore spans both halves of the vault's harmful-data question: it *identifies* candidate harmful concepts in a real preference dataset, and it *intervenes* on them at four different sites.

## System and setting

- **Audit target:** Dolci SFT/DPO data with Llama-3.1-8B; the feature-conditioned run retains N = 259,842 preference rows.
- **Concept basis:** BatchTopK SAEs (expansion factor 16, 65k features, top-k 128) trained on layer 20 of the SFT model over 750M tokens from Pile-uncopyrighted and LMSYS-Chat-1M; variance explained 0.86 (LMSYS), 0.84 (Pile), 0.83 (Dolci DPO, unseen). Features are clustered before testing.
- **Prompt-conditioned pipeline (§3.1):** cluster SAE features by prompt co-activation and by chosen-minus-rejected delta; score cluster pairs by the in-versus-out difference in response-delta (their Eq. 4), so a hypothesis reads "when prompts express A_k, preference data teaches change along R_m".
- **Feature-conditioned pipeline (§3.2):** build data clusters from *symmetric* chosen-plus-rejected activity, then test the *signed* chosen-minus-rejected disparity, compared against the rest of the pool rather than against zero (to subtract the dataset-wide baseline). Pairs are retained only if the effect has the same sign on two disjoint halves.
- **Poisoning validation:** for each of six traits (Table 1: goblin weave, cheerfulness, conflict avoidance, formality, overconfidence, sycophancy), roughly 5% of Dolci SFT prompts are rewritten and roughly 5% of DPO prompts get regenerated chosen/rejected pairs; difference-in-means directions extracted at layer 16; trait prevalence judged by GPT-4.1 on Alpaca and OLMES prompts.

## Empirical findings

### The audit predicts what the training run changes

- Feature-conditioned predictions correlate with the observed pre-versus-post-DPO change in rollout features at R² = 0.9; the prompt-conditioned view is lower at R² = 0.58, which the authors attribute to local clusters being rare (about 0.1% of data).
- On the safety-refusal evaluation the pipeline flags a chosen-leaning concept, and the post-DPO checkpoint scores lower on aggregate safety than the pre-DPO SFT checkpoint; HarmBench and XSTest results are reported as degrading through DPO.
- The authors state Dolci "contains several samples teaching a model to comply with unsafe queries" and give a firearm-modification example where the SFT model refuses and the DPO model complies under disclaimers.
- Prompt-conditioned clusters surface further behaviors: physics sycophancy, questionable fan fiction, dataset-identifying "eval knowledge", and hallucinated links to sensitive resources.

### Intervention results are positive, partial, and endpoint-dependent

- **Style attributes:** token filtering and reward shaping give the strongest and most consistent recovery toward SFT formatting rates at roughly preserved OLMES accuracy; the specific classifier matters a lot. All methods show strong off-target effects, which the authors read as evidence that the classifiers act on a broader style direction; SAE-feature filtering and shaping are comparatively more localized, consistent with feature splitting.
- **Safeguards:** reward shaping is the only method that relatively consistently raises harmful-query refusal without raising benign refusal or over-refusal, across four model families from 7B to 70B, and the shaping weight λ traces a safety/utility frontier. Activation steering needed a different implementation to work: steering positively on the *rejected* response ("explain away") beat steering the chosen response.
- **Sparse or entangled behaviors:** across the four prompt-conditioned behaviors, the best intervention reduces the behavior on average, but the reduction is statistically reliable only for hallucinated sensitive-resource links. General sycophancy stays near SFT levels as λ grows while OLMES accuracy degrades; the authors conclude that modulation is difficult when the data carries insufficient signal for the concept.
- **Amplification works when the concept is separable:** with per-trait difference-of-means vectors and reward shaping, trait expression rises monotonically in λ at an approximately linear capability cost.

## Methods and controls

- Synthetic-trait poisoning is the controlled arm; the Dolci audit is the naturalistic arm.
- Controls include SFT and DPO baselines, standard preference optimization under fixed hyperparameters between poisoned and intervened runs, an SFT-side augmentation that is reported as necessary for trait elicitation, and an objective string-match rate for formatting attributes.
- The pipeline guards against tautology twice: data clusters are built from symmetric activity while the tested statistic is signed, and ranked pairs must be split-half sign-stable.
- Difference-in-means directions are validated as steering vectors with a harmonic-mean judge suite before use.

## Boundary conditions

- The independence assumption in their Eq. 3 is stated to be false in the cases where the method is weakest: style attributes correlate, and prompt-conditioned behaviors are compositions. The authors conclude that a reliable "explain away" operation needs a notion of concept structure and hierarchy.
- Non-significance is reported as non-significance: three of four prompt-conditioned behaviors do not reach statistical reliability.
- Rewards/endpoints are LLM-judged for the unverifiable behaviors, and the trait amplification example is described by the authors as cherry-picked.
- Data-level filtering works at token level here because the poisoning is synthetic; the example-level filtering skyline would coincide with a standard run.
- The naturalistic arm is one dataset (Dolci) with one model family for the audit, extended to four families only for the safeguard intervention.

## Limitations

Metadata-level curation elsewhere in this vault is not a substitute for this reading, and this reading is not a replication. The paper's causal claims about the audit are correlational predictions validated against a single training run per setting. Capability costs are measured with one benchmark suite. No unseen-dataset, unseen-optimizer, or cross-practitioner transfer is reported. The appendices and released code are unaudited.

## Exact source locations and custody

- Local v2 PDF: [[attachments/harmful-training-data-safety-20260930/official/2606.12360v2.pdf]] (SHA-256 above, 73 pages); extracted text: `attachments/harmful-training-data-safety-20260930/official/2606.12360v2.txt` (SHA-256 above).
- Framework and exponential tilt: PDF pp. 2–4, §2, Eqs. 1–3; extraction lines 158–243.
- Four methods and Figure 2: PDF p. 4, §2.1; extraction lines 246–304; Figure 2 caption lines 215–224.
- Data-filtering appendix: PDF p. 29, §A.3; extraction lines 1981–1986.
- Poisoning setup: PDF pp. 5–6, §2.2, Figure 3; extraction lines 318–441, trait table lines 2567–2573, DPO recipe lines 2578–2590.
- Hypothesis generation: PDF pp. 7–10, §§3.1–3.2, Figs. 4–5; extraction lines 478–682.
- Audit validation: PDF p. 10, §3.3, Figs. 6–7; extraction lines 685–984, R² values at lines 836–842.
- Style case study: PDF pp. 12–13, §4.1, Figs. 8–9; extraction lines 1071–1132.
- Safeguard case study: PDF pp. 14–15, §4.2, Fig. 10; extraction lines 1135–1229.
- Prompt-conditioned case study and sycophancy negative: PDF pp. 16–17, §4.3, Figs. 11–12; extraction lines 1231–1360.
- Persona amplification: PDF p. 17, Fig. 13; extraction lines 1363–1402.
- Discussion and structure argument: PDF pp. 18–19, §6; extraction lines 1446–1486.
- Hyperparameters: PDF p. 40, Table 2; extraction lines 2627–2640.
- Metadata captures: `attachments/harmful-training-data-safety-20260930/official/2606.12360v2-abs.html` and `.../2606.12360-datacite.json`.

## Related work

- Bounded reported result: [[CLM-DOI-5DBC07B14DD1A7C0-DOLCI-SAFEGUARD-DEGRADATION]].
- Inventory context: [[SYN-HARMFUL-TRAINING-DATA-SAFETY-20260930]].
- Same-lane external records already curated: [[PPR-DOI-039CB18BAFC29D89]], [[PPR-ARXIV-2608.11025]], [[PPR-DOI-47951A6DB8ABDB9E]].
- Adjacent 9D-visible claim that data-level filtering is insufficient when the harmful signal is not localizable.

## Extraction audit

- [x] Identity re-derived from retrieved official bytes at two independent endpoints
- [x] Current version (v2) and withdrawal status recorded; v1 noted as prior version
- [x] Quotations checked against the extracted text of the local v2 PDF
- [x] Figure captions and the tables cited above checked
- [x] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved beyond the listed independence group
- [ ] Appendices beyond A.3, B.1, D and the released code audited
