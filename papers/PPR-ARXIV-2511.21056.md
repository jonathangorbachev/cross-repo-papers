---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2511.21056
title: "Bilevel Data Curation for LLM Fine-tuning: Offline Selection and Online Self-Refining Generation"
authors: ["Quan Xiao", "Yutong Xuan", "Gaowen Liu", "Ramana Rao Kompella", "Tianyi Chen"]
year: 2025
doi: null
arxiv: "2511.21056v2"
url: "https://arxiv.org/abs/2511.21056v2"
latest_url: "https://arxiv.org/abs/2511.21056"
identity_status: verified-arxiv
independence_group: "xiao-xuan-liu-kompella-chen-2025-bilevel-curation"
datasets: ["OpenOrca", "Alpaca-Cleaned", "RedOrca", "BlueOrca", "Dahoas/rm-hh-rlhf", "Anthropic Red Teaming"]
models: ["Pythia-1B", "Llama-3-8B-Instruct"]
tasks: ["LLM SFT quality enhancement", "safety-aware fine-tuning", "online response refinement"]
categories: ["cs.LG", "cs.CL", "math.OC"]
primary_category: "cs.LG"
source_paths: ["https://arxiv.org/abs/2511.21056v2", "https://arxiv.org/pdf/2511.21056v2"]
extraction_status: full-text-audited-v2
metadata_verified_on: 2026-09-04
created_from_corpus: corpus-7ca780b83ff718e813410163
full_text_pdf_sha256: "19869c26fdd6ed0a9691a4027be80585b05b0196f6501bfea79d6109a12f84dd"
abstract_html_sha256: "665bc8e63c9e53eedfe11d5c8e44fec1148fca89f8ceec1477bdc39844b7dbe9"
tags: [paper, external-literature, learnability, data-curation, bilevel-optimization, online-generation]
---

# Bilevel Data Curation for LLM Fine-tuning: Offline Selection and Online Self-Refining Generation

## Contribution

This paper combines two validation-conditioned mechanisms for supervised fine-tuning:

1. **Bilevel data selection (BDS):** learn question-response weights on a fixed lower-level SFT corpus against a trusted upper-level validation objective.
2. **Bilevel multi-objective optimization (BMO):** assign response-level weights after the current model regenerates responses for selected questions, without resolving the full bilevel problem after every generation.

The online algorithm updates the model and selector during training, periodically regenerates responses, and can dynamically choose the bottom-ranked questions for regeneration. This is closer to an adaptive data controller than a one-shot static score.

## System and setting

The lower-level corpus contains noisy or potentially harmful SFT examples. A smaller trusted dataset supplies the upper-level validation loss. Offline BDS optimizes sample weights through a nested objective. Online BMO treats candidate responses as lower-level objectives and derives a likelihood/importance-ratio response weight under a separability assumption.

Two empirical settings are reported:

- **Quality enhancement:** OpenOrca as upper-level guidance and Alpaca-Cleaned as the lower-level corpus.
- **Safety-aware fine-tuning:** RedOrca as the lower-level corpus, with BlueOrca and Dahoas/rm-hh-rlhf as safety guidance/evaluation data.

Pythia-1B and Llama-3-8B-Instruct are trained for three epochs with LoRA. The paper uses 9,600 samples for Pythia and 56,000 for Llama, and reports averages over four runs.

## Empirical findings

### Quality enhancement

In Table 1, the online `R=10%, G=1` condition improves over offline BDS on all four reported losses:

| Model/metric | Offline BDS | Online `R=10%, G=1` |
|---|---:|---:|
| Pythia OpenOrca loss | 1.38 ± 0.005 | 1.34 ± 0.003 |
| Pythia Alpaca-Cleaned loss | 1.54 ± 0.008 | 1.41 ± 0.009 |
| Llama OpenOrca loss | 0.80 ± 0.007 | 0.78 ± 0.006 |
| Llama Alpaca-Cleaned loss | 0.893 ± 0.005 | 0.857 ± 0.010 |

Figure 4 reports AlpacaEval win rates of `0.724` for direct mixing, `0.787` for offline BDS, and `0.823` for online `R=10%, G=1`.

The compute comparison is not neutral: Table 2 reports Pythia runtimes of `0.31 h` for offline BDS and `0.47 h` for online `R=10%, G=1`, and Llama runtimes of `11.75 h` and `13.78 h`, respectively. The `G=5` condition uses substantially more time.

### Safety-aware fine-tuning

[[CLM-ARXIV-2511.21056-dynamic-online-safety-loss]] binds the strongest dynamic result. Table 3 reports that the online dynamic `R=10%, G=1` condition has the lowest listed loss in all four columns, relative to offline BDS and the other listed baselines.

The paper also describes a simple-to-hard shift in top-ranked questions. That observation is post hoc: difficulty labels are manually assigned and response length is only a partial difficulty proxy. It is not a frozen prospective ordering result.

## Methods and controls

- Listed comparators: direct mixing (`ρ=0.5` and `ρ=1`), random selection, LESS, DSIR, and offline BDS.
- The online method regenerates responses every 500 iterations, with temperature `0.8` and a maximum response length of 512 tokens.
- Dynamic masking regenerates responses for the currently bottom-ranked 10% of questions.
- All experiments use one 96 GB H100 server and are averaged over four runs.
- The paper reports held-out losses, five zero-shot QA benchmarks, and GPT-4-Turbo-judged AlpacaEval win rate.

## Boundary conditions

- The trusted validation set and target loss are supplied in advance; this is not target discovery.
- The dynamic controller is evaluated within one training engagement, not as a frozen policy transferred to unseen partners, model families, optimizers, or histories.
- Online generation changes both the selected supervision and total computation. The paper does not provide a fair matched-FLOP claim against 100%-data training.
- It updates weights and responses but does not choose the optimizer, training operator, global ordering contract, dose across future rounds, or stopping rule.
- No calibrated uncertainty or abstention rule is reported.

## Limitations

The paper's theory assumes separable data and an overparameterized model capable of interpolating the SFT data. The finite-time global convergence theorem is for a one-layer softmax Transformer under additional nondegeneracy and width conditions, not the full empirical LLMs. The paper itself notes that without separability, additional lower-level optimization may be needed.

The empirical findings remain model-, dataset-, validation-set-, and budget-specific. Four-run averages improve uncertainty over a single run, but do not establish transport to robotics or a design-partner population.

## Exact source locations

- Identity/version/categories: arXiv v2 abstract page and submission history.
- Contribution and assumptions: PDF v2, §1.2 and §§2–4; extracted text lines 108–123, 152–225, and 296–370.
- BDS/direct-mixing theorem: §3, Theorem 1, extracted text lines 187–222.
- One-layer convergence theorem: §3, Theorem 2, extracted text lines 253–263.
- BDS/BMO equivalence: §4, Theorem 3, extracted text lines 296–317.
- Quality results and runtime: §5.1, Table 1, Figures 3–5, and Table 2; extracted text lines 397–541.
- Safety result: §5.2, Table 3; extracted text lines 544–590.
- Author limitations: §6, extracted text lines 593–610.
- Training configuration: Appendix D.1, extracted text lines 2711–2730.

## Cross-reference to 9D learnability

This paper materially strengthens the external precedent for the **controller layer**:

- target-conditioned validation objectives can drive dynamic weights;
- model-generated alternatives can be refined online;
- a current selector state can choose what to revisit next.

It does not validate the first-party `rf_flev_lo` feature, transport a datamodel, or establish the full design-partner contract. See [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]].

## Related work

- [[PPR-ARXIV-2505.21692|What Data Enables Optimal Decisions?]] is cited by the paper as sufficient-dataset work but studies a static linear decision problem.
- [[PPR-ARXIV-2605.30651|LARK]] supplies a complementary checkpoint-conditioned trajectory score for reasoning distillation.
- [[PPR-ARXIV-2505.09603|DataMIL]] is the closest existing curated robotics datamodel identity, but its current vault note remains abstract-level rather than full-text audited.

## Extraction audit

- [x] Metadata and v2 identity verified against the official arXiv abstract page
- [x] PDF header/version checked
- [x] Quotations and theorem statements checked
- [x] Tables, figures, metrics, and directions checked
- [x] Training configuration and run count checked
- [x] Conditions, comparators, compute differences, and limitations captured
- [x] Research-group, dataset, model, and paper lineage recorded
