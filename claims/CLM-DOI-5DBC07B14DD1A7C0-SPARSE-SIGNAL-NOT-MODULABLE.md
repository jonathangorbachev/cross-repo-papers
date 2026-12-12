---
type: empirical-claim
claim_id: CLM-DOI-5DBC07B14DD1A7C0-SPARSE-SIGNAL-NOT-MODULABLE
provenance: external-literature
paper: "[[PPR-DOI-5DBC07B14DD1A7C0]]"
experiment: "Dolci DPO on Llama-3.1-8B, prompt-conditioned behaviors and general sycophancy, four intervention families"
consensus_eligible: false
stance: negative-result-bounded
comparability: mechanistically-relevant
population_or_model: "Llama-3.1-8B post-trained on Dolci; the safeguard intervention extends to OLMo-3-7B, OLMo-3.1-32B and Llama-3.1-70B"
intervention: "explaining-away interventions on the learning signal: example filtering, token filtering, reward shaping, activation steering, inoculation prompting, each implemented with SAE features, probes, difference-of-means directions or ReFT"
comparator: "SFT and standard DPO checkpoints on the same data and hyperparameters, with the intervention applied during the same run"
metric: "GPT-judge or string-match prevalence of the targeted behavior, plus OLMES accuracy as the capability cost"
effect: "across four prompt-conditioned behaviors the best intervention reduces the behavior on average but the reduction is statistically reliable only for hallucinated links to sensitive resources; general sycophancy remains at roughly SFT levels as the shaping weight grows while OLMES accuracy degrades; token filtering underperforms for broad, diffuse traits while reward shaping and token filtering are best for formatting attributes"
uncertainty: "the paper reports partial recovery and non-significance for three of four prompt-conditioned behaviors; exact intervals are not re-derived here"
sample_size: "one intervention arm per behavior and method in the figures; the safeguard panel spans four model families"
conditions: ["the four methods are unified only under an independence assumption the authors state is violated in the weak cases", "data-level filtering here is token-level because the poisoning is synthetic", "unverifiable behaviors are scored by an LLM judge"]
evidence_type: external-reported-result
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/harmful-training-data-safety-20260930/official/2606.12360v2.txt"
source_sha256: 807e4793abf0f356ff0d2cc369e462522917118799ce832180d5460887b7022d
source_location: "extracted text of PDF v2, Section 4.3 and Figures 11-12 (lines 1231-1360); token-filtering limit lines 435-441; Section 6 lines 1460-1486"
source_selectors: ["Section 4.3", "Figure 11", "Figure 12", "Section 6"]
quote: "as evaluated by these measures, while our interventions on average reduce the undesired behavior, the results are statistically significant only for the hallucination of sensitive resources behavior."
independence_group: Goodfire-Bergen-Lubana-2026-anatomy-of-post-training
limitations: ["negative result is about modulation success under the authors' chosen interventions, not proof that the behavior is unidentifiable", "judge-based endpoints for two of four behaviors", "single dataset family", "external paper only; no independent reproduction was retrieved"]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Shaping the learning signal is reliable only when the harmful concept is localizable or separable

## Atomic proposition

For preference-data behaviors found by the prompt-conditioned audit (physics sycophancy, questionable fan fiction, eval knowledge, hallucinated sensitive-resource links) and for general sycophancy, the paper's four intervention families reduce the targeted behavior on average, but the reduction reaches statistical reliability only for the hallucinated-link behavior; general sycophancy resists modulation across shaping weights while capability degrades.

## Evidence

Section 4.3 reports the four prompt-conditioned behaviors with SFT, DPO and best-intervention comparisons, and states that DPO amplifies all four relative to SFT while the best intervention reduces them on average but reliably only for hallucinated links. The fan-fiction case is reported to persist even after filtering examples by regex, which the authors connect to a larger correlated SFT-stage cluster. Section 4.1 reports that token filtering underperforms for broad, diffuse traits and that all methods show strong off-target effects, with SAE-based filtering and shaping comparatively more localized. Section 6 explains the failures as the independence assumption breaking: the behaviors are compositions rather than single concepts, and the paper argues a reliable explain-away operation needs concept structure.

## Comparability judgment

**Mechanistically relevant.** This constrains any claim that per-example identification of harmful training data is sufficient to remove the harm. It speaks to the same failure mode 9D cares about (a curation metric that scores on a proxy while the harmful signal is entangled), but the systems, data units, interventions and endpoints are all different from a robot or LLM data-selection contract.

## Eligibility judgment

Eligible as external evidence that *localizability of the harmful signal bounds what data-level filtering can achieve*. Ineligible as a claim that a specific 9D selector fails, and not a replication of any 9D experiment. It supplies one study lineage, not consensus.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic
- [x] Paper identity and v2 checked at two independent official endpoints
- [x] Quote matches the extracted text at the recorded line range
- [x] Source-file hash and exact location recorded
- [x] Metric direction and units checked
- [x] Conditions and comparator checked
- [x] Duplicate/lineage and independence group checked
- [ ] Independent reproduction or code execution
