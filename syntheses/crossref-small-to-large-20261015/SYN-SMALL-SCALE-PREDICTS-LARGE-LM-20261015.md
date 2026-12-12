---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-crossref-import
synthesis_id: SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015
question: "Which small-scale settings (smaller models or ladders, toy or synthetic models and tasks, short or proxy runs, cheap proxy computations) reproduce, explain or predict a phenomenon of large-scale language models, with the transfer tested or claimed?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
crossref_artifact: attachments/crossref-small-to-large-20261015/papers.json
crossref_sha256: 48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7
brief_sha256: 7b55380fd924f50716b4468a4819558ddd8b512d6b0ed265df148e74830401d1
crossref_coverage_sha256: 3b1cd1ffc8582f3e8e7519721e42d9b7f8f0f21907fb06d9ddc970c697309065
experiment_sources: []
eligibility_rule: "Retrieval scope is the 377 unique items of the frozen crossref list. A not-in-vault arXiv identity becomes a canonical note only if the official export API and its DataCite repository-DOI record agree on title, ordered authors, year and landing page; a disagreement leaves it unresolved with no note (one user-approved exception, 2026-10-15: 2305.13169's title is compared after html.unescape of the DataCite title); an identity already canonical by arxiv:/doi: frontmatter is reused. The crossref's categories, kind, result and finding are first-party agent triage, never paper evidence. No item is eligible as direct evidence until its full text is audited."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/crossref-small-to-large-20261015-coverage.json
collection_readme: papers/crossref-small-to-large-20261015/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, crossref-import, small-to-large, scaling, coverage, provenance, first-party]
---

# Small-scale settings that predict large-LM phenomena: retrieved evidence pattern, 2026-10-15

## Decision

**This is a retrieved evidence pattern, not consensus.** The frozen 2026-10-15 cross-reference lists 377 unique items bearing on whether small settings reproduce or predict large-language-model behaviour. This import gives every item one place: 91 were already curated notes (linked below); the 202 not-in-vault items became **201 new metadata-level notes** in [[papers/crossref-small-to-large-20261015/README|the collection]], of which `2305.13169` passed identity only under a user-approved title comparison, **0 unresolved** and **1 URL-only essay** curated as a [[Literature Map]] bullet; the remaining 84 items stay where the crossref found them (identifier ledger, synthesis mentions, source-repo text or existing URL items) and are listed by id.

Two things a reader should take from this synthesis rather than from the tables:

1. **The categories, kinds and results are triage, not findings.** They were assigned by agent readers from abstracts or from existing vault notes. No paper's transfer claim was audited here, and a `holds` in the tables means only that the crossref read the abstract or note that way.
2. **First-party 9D work is listed separately and never counts as literature.** The 9D size ladder and setup sweep pointers are status records for the 9D question, not votes for or against the literature pattern.

## Target proposition

Frozen in the crossref's `BRIEF.md` before screening (copied here, not re-derived):

- **System/population:** large-scale language models (the target of the transfer).
- **Intervention (small setting):** a smaller model or model ladder; a toy or synthetic model; a synthetic task or environment; a short or proxy training run; or a cheap proxy computation.
- **Comparator:** the corresponding large-LM phenomenon, behaviour or outcome measured directly.
- **Outcome:** the small setting reproduces, explains or quantitatively predicts the large-scale outcome, and the paper tests or claims that transfer. Failures to transfer and scale reversals (C8) are part of the target.
- **Exclusions (brief):** papers that study only large models with no small-to-large link; papers that use a small model only for cost with no transfer claim; generic efficiency methods with no prediction component.

## Retrieval coverage

Corpus snapshot: `corpus-92b04db81c08890e2d3e26df` (from [[Corpus Snapshot Receipt]]). The crossref's own coverage receipt is frozen at `attachments/crossref-small-to-large-20261015/COVERAGE.json`; its counts are **declared by the crossref host and not recounted here** unless the third column says so.

| Quantity | Crossref declaration | Recounted by this import |
|---|---|---|
| Vault paper notes screened | 1,476 of 1,476 (24 direct, 9 method, 60 indirect, 1,383 not relevant) | not recounted |
| Vault layer files (syntheses, claims, experiments, maps) | 60 | not recounted |
| Source full-text index queries | 30 | not recounted |
| Identifier-ledger entries | 1,984 | not recounted |
| External papers verified against the arXiv API by the crossref | 252 | the 201 selected ids re-verified (API + DataCite) |
| Unique items | 377 | 377 entries, 377 unique keys |

| Crossref vault layer | Items | Disposition here |
|---|---|---|
| curated note | 91 | linked by wikilink to the existing note |
| not in vault | 202 | 201 new notes, 0 unresolved, 1 URL bullet |
| identifier ledger only | 68 | listed by id; no note (ledger candidate, not verified here) |
| synthesis/claim mention only | 8 | listed by id; no note (mentioned only in syntheses/claims) |
| source repo text only | 3 | listed by id; no note (cited only in source repositories) |
| vault URL item | 5 | listed by URL; no new capture |

- Snapshots named by the crossref: corpus `corpus-92b04db81c08890e2d3e26df` and candidate ledger `candidates-298a42f2471c81b1d2456951`; Both indexes predate 2026-09-05; first-party work after that (size ladder, setup sweep) was read from live trees.
- The crossref's host completeness check: 26/28 present; OLMo excluded (not a transfer study); RegMix 2407.01492 added after arXiv check.

## Exclusions

- **Content exclusions** are the brief's (above); items the crossref screened out are not in its list and are not re-litigated here.
- **No identity exclusion remains.** `2305.13169` failed the raw title check (DataCite's title carries a literal `&amp;` where the API title has `&`; authors, year and landing page agree). On 2026-10-15 the user approved comparing its title after `html.unescape` of the DataCite title, for this id only; its note records the raw DataCite title, the raw checks and `identity_title_comparison`. It was first imported as `identity-unresolved` and then added in a same-day follow-up.
- **No note for ledger, synthesis-only or source-text-only items:** they were not in this import's selected subset; listing them by id keeps the denominator closed without asserting a verified identity.
- **No first-party item** is counted as literature.

## Pattern by category (crossref triage)

Counts over every tag (an item with two categories counts in both). Kind and result are the crossref's labels.

| Category | Tagged items | direct | method | indirect | holds | mixed | fails | not-tested | no result |
|---|---|---|---|---|---|---|---|---|---|
| C1. Scaling extrapolation (loss and downstream from small runs) | 87 | 69 | 8 | 10 | 54 | 14 | 4 | 12 | 3 |
| C2. Data decisions made small, applied large (selection, filtering, mixtures) | 94 | 65 | 14 | 15 | 46 | 17 | 9 | 17 | 5 |
| C3. Hyperparameter and stability transfer (muP, proxies for instabilities) | 37 | 31 | 2 | 4 | 24 | 9 | 1 | 3 | 0 |
| C4. Toy models and synthetic environments reproducing LM phenomena | 92 | 36 | 27 | 29 | 38 | 4 | 1 | 35 | 14 |
| C5. Emergence: can it be predicted from smaller scale? | 28 | 23 | 5 | 0 | 14 | 6 | 3 | 5 | 0 |
| C6. Weak-to-strong and small-model supervision of larger models | 37 | 32 | 2 | 3 | 25 | 6 | 2 | 2 | 2 |
| C7. Training dynamics and interpretability across model suites | 73 | 32 | 5 | 36 | 20 | 22 | 7 | 10 | 14 |
| C8. Failures to transfer and scale reversals | 87 | 63 | 3 | 21 | 3 | 43 | 31 | 4 | 6 |

Untagged items: 3 (URL items the crossref marked indirect with no category).

## Contradictions and nulls

- 31 items are labelled `fails` and 69 `mixed`; 87 carry C8 (failure to transfer or scale reversal). These are the crossref's readings and are carried in so the pattern is not read as uniformly positive; none is verified here.
- This import did not search for matched contradictions (same small setting, same large target, opposite result); none is asserted.

## Per-category tables (all 377 items)

Each item appears once, under its first category in the crossref's precedence order (C2, C8, C1, C3, C4, C5, C6, C7); the Tags column carries its full list. **Item** is a wikilink for curated and new notes, an arXiv id for uncurated identities, or a URL. **Vault layer** is where the crossref found it; **This import** is what happened here.

### C2. Data decisions made small, applied large (selection, filtering, mixtures) (94)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/PPR-DOI-E32BADD7548E5651.md\|PPR-DOI-E32BADD7548E5651]] | Prioritized Training on Points that are Learnable, Worth Learning, and Not Yet Learnt | 2022 | C2 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2206.14486.md\|PPR-ARXIV-2206.14486]] | Beyond neural scaling laws: beating power law scaling via data pruning | 2022 | C1, C2, C8 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2302.03169.md\|PPR-ARXIV-2302.03169]] | Data Selection for Language Models via Importance Resampling | 2023 | C2 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2305.10429.md\|PPR-ARXIV-2305.10429]] | DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining | 2023 | C2 | direct | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2308.12284.md\|PPR-ARXIV-2308.12284]] | D4: Improving LLM Pretraining via Document De-Duplication and Diversification | 2023 | C2 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2310.15393.md\|PPR-ARXIV-2310.15393]] | DoGE: Domain Reweighting with Generalization Estimation | 2023 | C2 | direct | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2312.05328.md\|PPR-ARXIV-2312.05328]] | Bad Students Make Great Teachers: Active Learning Accelerates Large-Scale Visual Understanding | 2023 | C2, C6 | indirect | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2402.00530.md\|PPR-ARXIV-2402.00530]] | Superfiltering: Weak-to-Strong Data Filtering for Fast Instruction-Tuning | 2024 | C2, C6 | direct | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2403.16952.md\|PPR-ARXIV-2403.16952]] | Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance | 2024 | C1, C2 | direct | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2409.05816.md\|PPR-ARXIV-2409.05816]] | Improving Pretraining Data Using Perplexity Correlations | 2024 | C2 | direct | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2410.11820.md\|PPR-ARXIV-2410.11820]] | Adaptive Data Optimization: Dynamic Sample Selection with Scaling Laws | 2024 | C1, C2 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2601.13697.md\|PPR-ARXIV-2601.13697]] | Uncertainty-Aware Gradient Signal-to-Noise Data Selection for Instruction Tuning | 2026 | C2 | method | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-C8BCBCC8E3464725.md\|PPR-DOI-C8BCBCC8E3464725]] | OnceSelect: Reusable Data Selection for Efficient Multimodal Instruction Tuning | 2026 | C2 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-612F8E67D4FE7C7B.md\|PPR-DOI-612F8E67D4FE7C7B]] | Traceprop: Training Data Attribution in a Single Pass | 2026 | C2, C8 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-DOI-1A3EB2CD75A992E9.md\|PPR-DOI-1A3EB2CD75A992E9]] | Alignment Forecasting: Predicting Misalignment From Training Data | 2026 | C2, C6 | direct | holds | curated note | pre-existing curated note |
| [[papers/PPR-DOI-039CB18BAFC29D89.md\|PPR-DOI-039CB18BAFC29D89]] | The Unequal Influence of Bad Advice: Using Training Data Attribution to Modulate Emergent Misalignment | 2026 | C2 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-4FAC560C03F99925.md\|PPR-DOI-4FAC560C03F99925]] | Synthetic Data Characterization via Training Dynamics | 2026 | C2, C7 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-25310191D5C0D27C.md\|PPR-DOI-25310191D5C0D27C]] | A helps B while B hurts A: directed transfer in instruction-tuning mixture | 2026 | C2 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-32357599F8627425.md\|PPR-DOI-32357599F8627425]] | Synthetic Pre-pretraining Survives Scale, but Not as a Grammatical Prior | 2026 | C2, C4, C8 | direct | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-1F077927ABE7B6DE.md\|PPR-DOI-1F077927ABE7B6DE]] | How Much Is an AI Token Worth? Scaling Laws for Wild AI-Generated Web Text | 2026 | C1, C2, C8 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-3C07786E31586A0C.md\|PPR-DOI-3C07786E31586A0C]] | Useful to Whom? Sample Value Is Defined Only Relative to the Learner | 2026 | C2, C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-535C312B6B982376.md\|PPR-DOI-535C312B6B982376]] | Mathematical Transfer in LLMs Follows Reasoning Approach More Than Topic | 2026 | C2, C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-68BF463FF48A5544.md\|PPR-DOI-68BF463FF48A5544]] | Scalable, Transferable Meta-network for Data Selection Requires a Different Loss (and Why the Obvious Choice is Problematic) | 2026 | C2 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-075600A6150ACD45.md\|PPR-DOI-075600A6150ACD45]] | What Will Post-Training Fix? Per-Problem Gains Are Shared Across Independent RL Runs, and Existing Checkpoints Predict Them Better Than A Priori Signals | 2026 | C2, C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-F1C514545A58C08C.md\|PPR-DOI-F1C514545A58C08C]] | Selecting Repetition Counts Across Model Scales in Data-Constrained Pretraining | 2026 | C1, C2, C8 | direct | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-3F4DB7FC642A3B4E.md\|PPR-DOI-3F4DB7FC642A3B4E]] | What Is a Repeated Token Worth? The Scaling Geometry of Multi-Epoch Pretraining | 2026 | C1, C2, C7 | method | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-209F378F35B7E796.md\|PPR-DOI-209F378F35B7E796]] | LeCuration: A Tiny World Model as a Data Curation Multi-Tool | 2026 | C2 | method | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-633C55E7C1C5432B.md\|PPR-DOI-633C55E7C1C5432B]] | Conditional Transfer from Controlled Pretraining Mixtures to Code | 2026 | C2, C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-EB570541F1C30078.md\|PPR-DOI-EB570541F1C30078]] | Adapting English Quality Classifiers for Multilingual LLM Pretraining Data Selection | 2026 | C2 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DF901449566AAF51.md\|PPR-DOI-DF901449566AAF51]] | Selection via Proxy: Efficient Data Selection for Deep Learning | 2019 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-B7D2BE684BD24ED3.md\|PPR-DOI-B7D2BE684BD24ED3]] | DataComp: In search of the next generation of multimodal datasets | 2023 | C2 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1C777DE0BC1F8DD2.md\|PPR-DOI-1C777DE0BC1F8DD2]] | A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, & Toxicity | 2023 | C2, C8 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1CF9ADEAEDC41739.md\|PPR-DOI-1CF9ADEAEDC41739]] | Data Selection for Fine-tuning Large Language Models Using Transferred Shapley Values | 2023 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A1CB81887679F11A.md\|PPR-DOI-A1CB81887679F11A]] | When Less is More: Investigating Data Pruning for Pretraining LLMs at Scale | 2023 | C2 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-27E8CF1F6DF18390.md\|PPR-DOI-27E8CF1F6DF18390]] | Selecting Large Language Model to Fine-tune via Rectified Scaling Law | 2024 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-8F219BE6E7BF6302.md\|PPR-DOI-8F219BE6E7BF6302]] | Smaller Language Models are capable of selecting Instruction-Tuning Training Data for Larger Language Models | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-C87B8D5EB4732EA2.md\|PPR-DOI-C87B8D5EB4732EA2]] | SmallToLarge (S2L): Scalable Data Selection for Fine-tuning Large Language Models by Summarizing Training Trajectories of Small Models | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A83755B880830FC7.md\|PPR-DOI-A83755B880830FC7]] | BiMix: A Bivariate Data Mixing Law for Language Model Pretraining | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1694823509F52206.md\|PPR-DOI-1694823509F52206]] | Scaling Laws for the Value of Individual Data Points in Machine Learning | 2024 | C2, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F0631479A2DD4C60.md\|PPR-DOI-F0631479A2DD4C60]] | Perplexed by Perplexity: Perplexity-Based Data Pruning With Small Reference Models | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A4E9743A832BCF6A.md\|PPR-DOI-A4E9743A832BCF6A]] | D-CPT Law: Domain-specific Continual Pre-Training Scaling Law for Large Language Models | 2024 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-9AAC44A7A694A612.md\|PPR-DOI-9AAC44A7A694A612]] | Does your data spark joy? Performance gains from domain upsampling at the end of training | 2024 | C2, C8 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-32D0642526BB9233.md\|PPR-DOI-32D0642526BB9233]] | CoLoR-Filter: Conditional Loss Reduction Filtering for Targeted Language Model Pre-training | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1C94F85607CCDD4E.md\|PPR-DOI-1C94F85607CCDD4E]] | DataComp-LM: In search of the next generation of training sets for language models | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-AE1290DF8243F47D.md\|PPR-DOI-AE1290DF8243F47D]] | The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale | 2024 | C2 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3A3016F99DC16596.md\|PPR-DOI-3A3016F99DC16596]] | Data curation via joint example selection further accelerates multimodal learning | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1198F7A1192C37D2.md\|PPR-DOI-1198F7A1192C37D2]] | CMR Scaling Law: Predicting Critical Mixture Ratios for Continual Pre-training of Language Models | 2024 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F259B84B9BAF02A0.md\|PPR-DOI-F259B84B9BAF02A0]] | AutoScale: Scale-Aware Data Mixing for Pre-Training LLMs | 2024 | C2, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-27A413C0282C0B62.md\|PPR-DOI-27A413C0282C0B62]] | ScalingFilter: Assessing Data Quality through Inverse Utilization of Scaling Laws | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D3944D1147E7643D.md\|PPR-DOI-D3944D1147E7643D]] | Data Selection via Optimal Control for Language Models | 2024 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DD05E1927DA90844.md\|PPR-DOI-DD05E1927DA90844]] | Rethinking Data Selection at Scale: Random Selection is Almost All You Need | 2024 | C2, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BE7678B4E2C067A2.md\|PPR-DOI-BE7678B4E2C067A2]] | Scalable Data Ablation Approximations for Language Models through Modular Training and Merging | 2024 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A64379CD5622A412.md\|PPR-DOI-A64379CD5622A412]] | Loss-to-Loss Prediction: Scaling Laws for All Datasets | 2024 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A52615E1AB0D5005.md\|PPR-DOI-A52615E1AB0D5005]] | Optimizing Pretraining Data Mixtures with LLM-Estimated Utility | 2025 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-765E54F0581FEA59.md\|PPR-DOI-765E54F0581FEA59]] | Organize the Web: Constructing Domains Enhances Pre-Training Data Curation | 2025 | C2 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-B4BB17BB89502699.md\|PPR-DOI-B4BB17BB89502699]] | MixMin: Finding Data Mixtures via Convex Minimization | 2025 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-4B9CED9CFA64754B.md\|PPR-DOI-4B9CED9CFA64754B]] | LLMs on the Line: Data Determines Loss-to-Loss Scaling Laws | 2025 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5C1DC9571D0DF9C7.md\|PPR-DOI-5C1DC9571D0DF9C7]] | Optimizing Pre-Training Data Mixtures with Mixtures of Data Expert Models | 2025 | C2 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BFC8698494BBF906.md\|PPR-DOI-BFC8698494BBF906]] | Predictive Data Selection: The Data That Predicts Is the Data That Teaches | 2025 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-71BD61B3DF159528.md\|PPR-DOI-71BD61B3DF159528]] | Data Mixture Optimization: A Multi-fidelity Multi-scale Bayesian Framework | 2025 | C2, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-00C213584B419D80.md\|PPR-DOI-00C213584B419D80]] | DataDecide: How to Predict Best Pretraining Data with Small Experiments | 2025 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-C86A5B641B3681BA.md\|PPR-DOI-C86A5B641B3681BA]] | Nemotron-CLIMB: CLustering-based Iterative Data Mixture Bootstrapping for Language Model Pre-training | 2025 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-B54DAD757DACDB81.md\|PPR-DOI-B54DAD757DACDB81]] | Small-to-Large Generalization: Data Influences Models Consistently Across Scale | 2025 | C2, C7 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-7B254434431D1D63.md\|PPR-DOI-7B254434431D1D63]] | Data Mixing Can Induce Phase Transitions in Knowledge Acquisition | 2025 | C2, C4, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E1D38F451E51B5B2.md\|PPR-DOI-E1D38F451E51B5B2]] | Scaling Laws for Optimal Data Mixtures | 2025 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A15B80DAF3F189CE.md\|PPR-DOI-A15B80DAF3F189CE]] | ADMIRE-BayesOpt: Accelerated Data MIxture RE-weighting for Language Models with Bayesian Optimization | 2025 | C2 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-AFD6CA9A36B80B3F.md\|PPR-DOI-AFD6CA9A36B80B3F]] | Data Mixing Optimization for Supervised Fine-Tuning of Large Language Models | 2025 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-155C0F2DB3A8168E.md\|PPR-DOI-155C0F2DB3A8168E]] | Signal and Noise: A Framework for Reducing Uncertainty in Language Model Evaluation | 2025 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-64A9C44080C92DA9.md\|PPR-DOI-64A9C44080C92DA9]] | Exploring Training Data Attribution under Limited Access Constraints | 2025 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-9008721801959C34.md\|PPR-DOI-9008721801959C34]] | Predicting LLM Reasoning Performance with Small Proxy Model | 2025 | C2, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D7D9B956539868C7.md\|PPR-DOI-D7D9B956539868C7]] | RL-Guided Data Selection for Language Model Finetuning | 2025 | C2 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-537D48BD8C28D124.md\|PPR-DOI-537D48BD8C28D124]] | Can Small Training Runs Reliably Guide Data Curation? Rethinking Proxy-Model Practice | 2025 | C2, C3, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3742121717256FA8.md\|PPR-DOI-3742121717256FA8]] | A Critical Look at Targeted Instruction Selection: Disentangling What Matters (and What Doesn't) | 2026 | C2, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-452D10EDC3192821.md\|PPR-DOI-452D10EDC3192821]] | Influence-Preserving Proxies for Gradient-Based Data Selection in LLM Fine-tuning | 2026 | C2 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-76B772229A72D436.md\|PPR-DOI-76B772229A72D436]] | Capacity-Aware Mixture Law Enables Efficient LLM Data Optimization | 2026 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-431EAEC1BF4763DC.md\|PPR-DOI-431EAEC1BF4763DC]] | Forecasting Downstream Performance of LLMs With Proxy Metrics | 2026 | C1, C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-821EA90CD62C3A6F.md\|PPR-DOI-821EA90CD62C3A6F]] | Dynamic Proxy-Mixing: Transferring Replay Controllers from Small to Large Models for Continual Instruction Tuning | 2026 | C2 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-57BD360970115E07.md\|PPR-DOI-57BD360970115E07]] | Repetition Mismatch: Why Data Mixture Experiments Don't Scale and How to Fix Them | 2026 | C2, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-B8EBEDCC95C62F05.md\|PPR-DOI-B8EBEDCC95C62F05]] | FastMix: Fast Data Mixture Optimization via Gradient Descent | 2026 | C2 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3EB3989C4A0F036D.md\|PPR-DOI-3EB3989C4A0F036D]] | Small Models Scout Bottleneck Order for Large-Model Data Control | 2026 | C2 | direct | holds | not in vault | created |
| `2006.14651` | crossref label: Influence Functions in Deep Learning Are Fragile | 2020 | C2, C8 | direct | fails | identifier ledger only | listed by id only (outside the selected subset) |
| `2401.12926` | crossref label: DsDm: Model-Aware Dataset Selection with Datamodels | 2024 | C2 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2402.04333` | crossref label: LESS: Selecting Influential Data for Targeted Instruction Tuning | 2024 | C2 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2404.07177` | crossref label: Scaling Laws for Data Filtering -- Data Curation cannot be Compute Agnostic | 2024 | C1, C2, C8 | direct | fails | identifier ledger only | listed by id only (outside the selected subset) |
| `2407.01492` | crossref label: RegMix: Data Mixture as Regression for Language Model Pre-training | 2024 | C1, C2 | direct | holds | source repo text only | listed by id only (outside the selected subset) |
| `2411.05735` | crossref label: Aioli: A Unified Optimization Framework for Language Model Data Mixing | 2024 | C2, C8 | direct | fails | identifier ledger only | listed by id only (outside the selected subset) |
| `2503.01807` | crossref label: Large-Scale Data Selection for Instruction Tuning | 2025 | C2, C8 | direct | fails | identifier ledger only | listed by id only (outside the selected subset) |
| `2507.12466` | crossref label: Language Models Improve When Pretraining Data Matches Target Tasks | 2025 | C2, C8 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2601.23155` | crossref label: SPICE: Submodular Penalized Information-Conflict Selection for Efficient Large Language Model Training | 2026 | C2, C8 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2026.0055` | crossref label: Data-mixing survey: mixture transfer across models/scales is the live problem |  | C2 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2406.06046` | crossref label: MATES: small data-influence model, validated at 410M and 1B |  | C2 | method | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2502.14709` | crossref label: Group-MATES: 400M/1B/3B |  | C2 | method | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2505.17895` | crossref label: DataRater: 400M inner -> 1B eval scale transfer |  | C2 | direct | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2510.06048` | crossref label: BLISS: 410M/1B/2.8B bilevel selection |  | C2 | method | none | identifier ledger only | listed by id only (outside the selected subset) |

### C8. Failures to transfer and scale reversals (62)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/PPR-ARXIV-2401.05566.md\|PPR-ARXIV-2401.05566]] | Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training | 2024 | C7, C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2510.11288.md\|PPR-ARXIV-2510.11288]] | Emergent Misalignment via In-Context Learning: Narrow in-context examples can produce broadly misaligned LLMs | 2025 | C7, C8 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-F5E451946F81FE36.md\|PPR-DOI-F5E451946F81FE36]] | Validation-Gated Causal Interventions for Interpreting High-Stakes Large Language Model Behavior: A Case Study in Suicidality Detection | 2026 | C7, C8 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2608.28011.md\|PPR-ARXIV-2608.28011]] | Coverage, Not Credit: Failure-Credit Routing of Zeroth-Order Perturbation Budgets Does Not Improve On-Pool Sample Efficiency for LLM Agents | 2026 | C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2609.00002.md\|PPR-ARXIV-2609.00002]] | HyperWorld: Hypergraph-Structured State Serialization Improves Learned Textual World Models | 2026 | C7, C8 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/PPR-DOI-3E9F86CBBA569968.md\|PPR-DOI-3E9F86CBBA569968]] | The Gaussian Is Enough: Flow-Matching Priors Do Not Help When Fine-Tuning Large Behavior Models | 2026 | C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/PPR-DOI-CA46058684BD9C75.md\|PPR-DOI-CA46058684BD9C75]] | Evaluating Explanation-Driven Vision-Language Reasoning via Generation Order Interventions | 2026 | C7, C8 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-CBA3B025786DBE15.md\|PPR-DOI-CBA3B025786DBE15]] | Does Gradient Conflict Predict the Understanding--Generation Trade-off? A Controlled Audit of Conflict-Metric Validity in Unified Multimodal Models | 2026 | C4, C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-9B9825623BFF2EDD.md\|PPR-DOI-9B9825623BFF2EDD]] | The Row Normalization Puzzle in Muon | 2026 | C3, C8 | indirect | fails | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-DD7D22FB0A81FB71.md\|PPR-DOI-DD7D22FB0A81FB71]] | The Delegation Danger Band: Why Mid-Capability Sub-Agents Over-Trust Inherited Stale State | 2026 | C7, C8 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-D2C3F396C4533D2B.md\|PPR-DOI-D2C3F396C4533D2B]] | Stabilizing language models under continual learning via condition-anchored distillation | 2026 | C8 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-841141E9C58023A7.md\|PPR-DOI-841141E9C58023A7]] | Toward Alignment Scaling Laws: A Framework and First Preregistered Measurements | 2026 | C1, C8 | method | not-tested | curated note | pre-existing curated note |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-04ABF1C08EBE1AEA.md\|PPR-DOI-04ABF1C08EBE1AEA]] | Do Transformer Modifications Transfer Across Implementations and Applications? | 2021 | C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F216C4F6D7BD67BD.md\|PPR-DOI-F216C4F6D7BD67BD]] | TruthfulQA: Measuring How Models Mimic Human Falsehoods | 2021 | C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5935ACC6038BAF97.md\|PPR-DOI-5935ACC6038BAF97]] | Scale Efficiently: Insights from Pre-training and Fine-tuning Transformers | 2021 | C1, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-4A94A8D15959620B.md\|PPR-DOI-4A94A8D15959620B]] | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | 2022 | C5, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-7A27BB1552BB4032.md\|PPR-DOI-7A27BB1552BB4032]] | Scaling Laws Under the Microscope: Predicting Transformer Performance from Small Scale Experiments | 2022 | C1, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-89BDF0F553A63041.md\|PPR-DOI-89BDF0F553A63041]] | Quantifying Memorization Across Neural Language Models | 2022 | C7, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BEBBE78307A2421E.md\|PPR-DOI-BEBBE78307A2421E]] | Predictability and Surprise in Large Generative Models | 2022 | C5, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5341F86AD91E17F0.md\|PPR-DOI-5341F86AD91E17F0]] | Emergent Abilities of Large Language Models | 2022 | C5, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-7F17C6831AFD25CE.md\|PPR-DOI-7F17C6831AFD25CE]] | Scaling Laws vs Model Architectures: How does Inductive Bias Influence Scaling? | 2022 | C1, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-780486255CD41F0C.md\|PPR-DOI-780486255CD41F0C]] | Inverse scaling can become U-shaped | 2022 | C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-65971D3989E5433C.md\|PPR-DOI-65971D3989E5433C]] | Discovering Language Model Behaviors with Model-Written Evaluations | 2022 | C7, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-75416D88D1036780.md\|PPR-DOI-75416D88D1036780]] | Larger language models do in-context learning differently | 2023 | C7, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5EA2D7AFCEA351CC.md\|PPR-DOI-5EA2D7AFCEA351CC]] | Emergent and Predictable Memorization in Large Language Models | 2023 | C7, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5E1D7B0BCD470E3D.md\|PPR-DOI-5E1D7B0BCD470E3D]] | Emergent inabilities? Inverse scaling over the course of pretraining | 2023 | C7, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-0EA4CD210DF344EE.md\|PPR-DOI-0EA4CD210DF344EE]] | Tensor Programs VI: Feature Learning in Infinite-Depth Neural Networks | 2023 | C3, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DF09AFFC0DC27AF6.md\|PPR-DOI-DF09AFFC0DC27AF6]] | Scaling Laws for Downstream Task Performance of Large Language Models | 2024 | C1, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5789B92637BF3986.md\|PPR-DOI-5789B92637BF3986]] | Why do small language models underperform? Studying Language Model Saturation via the Softmax Bottleneck | 2024 | C7, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-65813AB1BD83537C.md\|PPR-DOI-65813AB1BD83537C]] | Chinchilla Scaling: A replication attempt | 2024 | C1, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-17C7631F65043BBD.md\|PPR-DOI-17C7631F65043BBD]] | Why Has Predicting Downstream Capabilities of Frontier AI Models with Scale Remained Elusive? | 2024 | C1, C5, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DDD992ADC4C7B83F.md\|PPR-DOI-DDD992ADC4C7B83F]] | Super(ficial)-alignment: Strong Models May Deceive Weak Models in Weak-to-Strong Generalization | 2024 | C6, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BB6A9DA75D65E81C.md\|PPR-DOI-BB6A9DA75D65E81C]] | Reconciling Kaplan and Chinchilla Scaling Laws | 2024 | C1, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5E838E653F6B6A2F.md\|PPR-DOI-5E838E653F6B6A2F]] | Resolving Discrepancies in Compute-Optimal Scaling of Language Models | 2024 | C1, C3, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E66CCE7AEE96D32A.md\|PPR-DOI-E66CCE7AEE96D32A]] | Scaling Exponents Across Parameterizations and Optimizers | 2024 | C3, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F371D8B78E146DF2.md\|PPR-DOI-F371D8B78E146DF2]] | Training on the Test Task Confounds Evaluation and Emergence | 2024 | C5, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-507BFEB361E23806.md\|PPR-DOI-507BFEB361E23806]] | Scaling Trends for Data Poisoning in LLMs | 2024 | C7, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E2F207C94EA39028.md\|PPR-DOI-E2F207C94EA39028]] | U-shaped and Inverted-U Scaling behind Emergent Abilities of Large Language Models | 2024 | C5, C8 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-2A52633268098B7D.md\|PPR-DOI-2A52633268098B7D]] | Tending Towards Stability: Convergence Challenges in Small Language Models | 2024 | C7, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-AA444967D6823E36.md\|PPR-DOI-AA444967D6823E36]] | Stronger Models are NOT Stronger Teachers for Instruction Tuning | 2024 | C6, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5043DE42B2068EDE.md\|PPR-DOI-5043DE42B2068EDE]] | Gemstones: A Model Suite for Multi-Faceted Scaling Laws | 2025 | C1, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-9E523A48D627F648.md\|PPR-DOI-9E523A48D627F648]] | Small Models Struggle to Learn from Strong Reasoners | 2025 | C6, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-712FF05FF4A08944.md\|PPR-DOI-712FF05FF4A08944]] | Random Scaling of Emergent Capabilities | 2025 | C5, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6B9785415FD639C6.md\|PPR-DOI-6B9785415FD639C6]] | SimpleRL-Zoo: Investigating and Taming Zero Reinforcement Learning for Open Base Models in the Wild | 2025 | C7, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1C22C3A957557411.md\|PPR-DOI-1C22C3A957557411]] | Can Pre-training Indicators Reliably Predict Fine-tuning Outcomes of LLMs? | 2025 | C1, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D14F695731E8C637.md\|PPR-DOI-D14F695731E8C637]] | Spurious Rewards: Rethinking Training Signals in RLVR | 2025 | C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-66D04F2AE6CC8AAD.md\|PPR-DOI-66D04F2AE6CC8AAD]] | Scaling Laws Are Unreliable for Downstream Tasks: A Reality Check | 2025 | C1, C8 | direct | fails | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3AFD6DDEC6BF229C.md\|PPR-DOI-3AFD6DDEC6BF229C]] | Weight Decay may matter more than muP for Learning Rate Transfer in Practice | 2025 | C3, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-48F5160765EFBB9D.md\|PPR-DOI-48F5160765EFBB9D]] | Hyperparameter Transfer Enables Consistent Gains of Matrix-Preconditioned Optimizers Across Scales | 2025 | C3, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-83101BA9265BF698.md\|PPR-DOI-83101BA9265BF698]] | Rethinking On-Policy Distillation of Large Language Models: Phenomenology, Mechanism, and Recipe | 2026 | C6, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-2C8E92B5CEE4F111.md\|PPR-DOI-2C8E92B5CEE4F111]] | Better and Worse with Scale: How Contextual Entrainment Diverges with Model Size | 2026 | C7, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D8A2A3CE72C2A41C.md\|PPR-DOI-D8A2A3CE72C2A41C]] | Architecture, Not Scale: Circuit Localization in Large Language Models | 2026 | C7, C8 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DEA39F88170165DC.md\|PPR-DOI-DEA39F88170165DC]] | Small-Scale Experiments: Are We There Yet? | 2026 | C1, C3, C8 | direct | mixed | not in vault | created |
| `2302.03025` | crossref label: A Toy Model of Universality: Reverse Engineering How Networks Learn Group Operations | 2023 | C4, C8 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2306.09479` | crossref label: Inverse Scaling: When Bigger Isn't Better | 2023 | C8 | direct | fails | identifier ledger only | listed by id only (outside the selected subset) |
| <https://already-clean.goodfire.com/> | Neural Networks Are Already Clean (Nick Cammarata, Goodfire) | 2026 | C4, C7, C8 | direct | mixed | not in vault | url-item (Literature Map bullet) |
| `2307.13702` | crossref label: Measuring faithfulness in CoT (scale trend; cited via follow-up) |  | C8 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2402.14897` | crossref label: CoT faithfulness V-shaped in scale (810M-175B), replication of Lanham et al. |  | C8 | direct | none | source repo text only | listed by id only (outside the selected subset) |
| `2509.23437` | crossref label: Curvature-fidelity ladder: authors caution method ordering may not transfer beyond small MLPs |  | C8 | direct | none | source repo text only | listed by id only (outside the selected subset) |
| `2606.03280` | *(no title recorded by the crossref)* |  | C6, C8 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| `2607.26773` | *(no title recorded by the crossref)* |  | C8 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| `2608.19168` | crossref label: Speck & Shepard: single-example counterfactual at 124M null; infeasible at 5B |  | C8 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |

### C1. Scaling extrapolation (loss and downstream from small runs) (55)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/PPR-ARXIV-2210.10760.md\|PPR-ARXIV-2210.10760]] | Scaling Laws for Reward Model Overoptimization | 2022 | C1, C4 | method | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-DOI-75E6CCC4FB07E4A9.md\|PPR-DOI-75E6CCC4FB07E4A9]] | The Capability Manifold and ML Scaling Laws | 2026 | C1 | method | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-DOI-F9AFF16A43ED7625.md\|PPR-DOI-F9AFF16A43ED7625]] | Linear RNN Scaling Laws: When Longer Sequences Beat More Sequences | 2026 | C1, C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-DOI-A16A794346FC711D.md\|PPR-DOI-A16A794346FC711D]] | Self-Play Pretraining with Zero Data | 2026 | C1, C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-F81452690A7153E0.md\|PPR-DOI-F81452690A7153E0]] | From Spectra to Joint Schedules in LLM Pre-training: 3+3(+2) Scaling-Law Regimes | 2026 | C1, C3, C4 | method | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-470615D25DACC910.md\|PPR-DOI-470615D25DACC910]] | DV-Lens: Revealing the Functional Organization of Language Model Parameters | 2026 | C1, C7 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-E3E83D3BC6C3D522.md\|PPR-DOI-E3E83D3BC6C3D522]] | Training and Scaling Compute-Optimal Physiological Waveform Foundation Models | 2026 | C1 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-6A87E87153931966.md\|PPR-DOI-6A87E87153931966]] | Before They Can Solve: Predicting Post-Training Coding-Agent Performance from Base Models | 2026 | C1 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-B466722232CA7A47.md\|PPR-DOI-B466722232CA7A47]] | RoboJEPA: Scaling Robotic Latent World Models | 2026 | C1 | indirect | holds | curated note | pre-existing curated note |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F9FBFE9194C219BF.md\|PPR-DOI-F9FBFE9194C219BF]] | Deep Learning Scaling is Predictable, Empirically | 2017 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DA58268400BB1DA4.md\|PPR-DOI-DA58268400BB1DA4]] | A Constructive Prediction of the Generalization Error Across Scales | 2019 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-91937D32BD7EBD3C.md\|PPR-DOI-91937D32BD7EBD3C]] | Scaling Laws for Autoregressive Generative Modeling | 2020 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6B64B5AA2ABDE79B.md\|PPR-DOI-6B64B5AA2ABDE79B]] | Scaling Laws for Transfer | 2021 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-0DE44D3DC2F22896.md\|PPR-DOI-0DE44D3DC2F22896]] | Explaining Neural Scaling Laws | 2021 | C1, C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-42E873EE5F32128B.md\|PPR-DOI-42E873EE5F32128B]] | Broken Neural Scaling Laws | 2022 | C1, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-2440F7F7A12C7075.md\|PPR-DOI-2440F7F7A12C7075]] | The Quantization Model of Neural Scaling | 2023 | C1, C4, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-7F95D8E55389F6C5.md\|PPR-DOI-7F95D8E55389F6C5]] | Cerebras-GPT: Open Compute-Optimal Language Models Trained on the Cerebras Wafer-Scale Cluster | 2023 | C1, C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-66058BE6951C9228.md\|PPR-DOI-66058BE6951C9228]] | Scaling Data-Constrained Language Models | 2023 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D5ED6FA0B20FD542.md\|PPR-DOI-D5ED6FA0B20FD542]] | Predicting Emergent Abilities with Infinite Resolution Evaluation | 2023 | C1, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1BBB55E3C3CA04CA.md\|PPR-DOI-1BBB55E3C3CA04CA]] | DeepSeek LLM: Scaling Open-Source Language Models with Longtermism | 2024 | C1, C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-0339A08D1E14C2C2.md\|PPR-DOI-0339A08D1E14C2C2]] | How predictable is language model benchmark performance? | 2024 | C1 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3F73A0C1FE48C526.md\|PPR-DOI-3F73A0C1FE48C526]] | When Scaling Meets LLM Finetuning: The Effect of Data, Model and Finetuning Method | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-7F3BD10D57909CDC.md\|PPR-DOI-7F3BD10D57909CDC]] | Mechanistic Design and Scaling of Hybrid Architectures | 2024 | C1, C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5716A151D8E5561A.md\|PPR-DOI-5716A151D8E5561A]] | Physics of Language Models: Part 3.3, Knowledge Capacity Scaling Laws | 2024 | C1, C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A8566C95F13E941F.md\|PPR-DOI-A8566C95F13E941F]] | Observational Scaling Laws and the Predictability of Language Model Performance | 2024 | C1, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3936D31B314606F4.md\|PPR-DOI-3936D31B314606F4]] | 4+3 Phases of Compute-Optimal Neural Scaling Laws | 2024 | C1, C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-73CF691ABAB19F39.md\|PPR-DOI-73CF691ABAB19F39]] | Scaling Laws and Compute-Optimal Training Beyond Fixed Training Durations | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-87D795429314E2EE.md\|PPR-DOI-87D795429314E2EE]] | The Llama 3 Herd of Models | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-599E9F296E419B0C.md\|PPR-DOI-599E9F296E419B0C]] | Scaling Law with Learning Rate Annealing | 2024 | C1, C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-AAAA5DF6B32EA278.md\|PPR-DOI-AAAA5DF6B32EA278]] | Revisiting the Superficial Alignment Hypothesis | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-36CE1CEB7482798B.md\|PPR-DOI-36CE1CEB7482798B]] | Scaling Laws for Predicting Downstream Performance in LLMs | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-CEBDD14979BF2CD9.md\|PPR-DOI-CEBDD14979BF2CD9]] | A Hitchhiker's Guide to Scaling Law Estimation | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-15B776A9D31B3B82.md\|PPR-DOI-15B776A9D31B3B82]] | Establishing Task Scaling Laws via Compute-Efficient Model Ladders | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-4C6ED5D9506D3536.md\|PPR-DOI-4C6ED5D9506D3536]] | Sloth: scaling laws for LLM skills to predict multi-benchmark performance across families | 2024 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6C7184C938DFE847.md\|PPR-DOI-6C7184C938DFE847]] | Distillation Scaling Laws | 2025 | C1, C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-9F788AB698F904F1.md\|PPR-DOI-9F788AB698F904F1]] | Unveiling Downstream Performance Scaling of LLMs: A Clustering-Based Perspective | 2025 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-CA49193B0D2FB7AF.md\|PPR-DOI-CA49193B0D2FB7AF]] | A Multi-Power Law for Loss Curve Prediction Across Learning Rate Schedules | 2025 | C1, C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E9BEDF88BCE0193E.md\|PPR-DOI-E9BEDF88BCE0193E]] | Scaling Laws For Scalable Oversight | 2025 | C1, C6 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-48B0113237FA6ACD.md\|PPR-DOI-48B0113237FA6ACD]] | Superposition Yields Robust Neural Scaling | 2025 | C1, C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6C24EA4375F4310A.md\|PPR-DOI-6C24EA4375F4310A]] | Predictable Scale: Part II, Farseer: A Refined Scaling Law in Large Language Models | 2025 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-9C24D0E20AA6F8B1.md\|PPR-DOI-9C24D0E20AA6F8B1]] | Scaling Behaviors of LLM Reinforcement Learning Post-Training: An Empirical Study in Mathematical Reasoning | 2025 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-8E013EFBF55BF36D.md\|PPR-DOI-8E013EFBF55BF36D]] | The Art of Scaling Reinforcement Learning Compute for LLMs | 2025 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-34EE66A86DD14E21.md\|PPR-DOI-34EE66A86DD14E21]] | Revisiting the Scaling Properties of Downstream Metrics in Large Language Model Training | 2025 | C1 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A1F86EF3DA7567A3.md\|PPR-DOI-A1F86EF3DA7567A3]] | Neural Neural Scaling Laws | 2026 | C1 | direct | holds | not in vault | created |
| `2001.08361` | crossref label: Scaling Laws for Neural Language Models | 2020 | C1 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2203.15556` | crossref label: Training Compute-Optimal Large Language Models | 2022 | C1 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2206.04615` | crossref label: Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models | 2022 | C1, C5 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2210.16859` | crossref label: A Solvable Model of Neural Scaling Laws | 2022 | C1, C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2303.08774` | crossref label: GPT-4 Technical Report | 2023 | C1 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2403.08540` | crossref label: Language models scale reliably with over-training and on downstream tasks | 2024 | C1 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2404.06395` | crossref label: MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies | 2024 | C1, C3 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2406.04093` | crossref label: Scaling and evaluating sparse autoencoders | 2024 | C1, C7 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2402.01092` | crossref label: Dynamical model of neural scaling laws (theory) |  | C1 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2405.14005` | crossref label: Neural scaling laws in robotics (meta-analysis) |  | C1 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2410.18647` | crossref label: Data scaling laws in imitation learning |  | C1 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |

### C3. Hyperparameter and stability transfer (muP, proxies for instabilities) (23)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/PPR-DOI-E85F9A7D21096DA4.md\|PPR-DOI-E85F9A7D21096DA4]] | The Drift Contract: Spectral Updates for Depth-Robust Local Learning | 2026 | C3 | indirect | holds | curated note | pre-existing curated note |
| [[papers/PPR-DOI-1D0D89AB8A9B7889.md\|PPR-DOI-1D0D89AB8A9B7889]] | Fine-Tuning LLMs for Translation: General Forgetting Mitigation Does Not Preserve MT-Specific Instruction Following | 2026 | C3 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-8047AC6BDB7D9094.md\|PPR-DOI-8047AC6BDB7D9094]] | Growing an Agent/Prover Interface: Evolutionary Tool Design for Cost-Efficient Theorem Proving in Rocq and Lean | 2026 | C3 | method | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-8BD2E77710078314.md\|PPR-DOI-8BD2E77710078314]] | Learning Rate Transfer for Hybrid Transformer-SSM Architectures | 2026 | C3 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-415AD9E2B14144AD.md\|PPR-DOI-415AD9E2B14144AD]] | Does Muon Need Fine-Grained Spectral Shaping? | 2026 | C3, C7 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F71CB15AAF1BF562.md\|PPR-DOI-F71CB15AAF1BF562]] | An Empirical Model of Large-Batch Training | 2018 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-0D02756CD6B6C802.md\|PPR-DOI-0D02756CD6B6C802]] | Feature Learning in Infinite-Width Neural Networks | 2020 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-691AF93663BEB085.md\|PPR-DOI-691AF93663BEB085]] | Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer | 2022 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-C8CF9DF523C8D9E6.md\|PPR-DOI-C8CF9DF523C8D9E6]] | Feature-Learning Networks Are Consistent Across Widths At Realistic Scales | 2023 | C3, C7 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F2DBDF8ABC4C9139.md\|PPR-DOI-F2DBDF8ABC4C9139]] | Small-scale proxies for large-scale Transformer training instabilities | 2023 | C3, C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1C9A16FCB4E02FD5.md\|PPR-DOI-1C9A16FCB4E02FD5]] | Depthwise Hyperparameter Transfer in Residual Networks: Dynamics and Scaling Limit | 2023 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BFCA7225616EF8D9.md\|PPR-DOI-BFCA7225616EF8D9]] | An Empirical Study of $μ$P Learning Rate Transfer | 2024 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-EE326A664E65242C.md\|PPR-DOI-EE326A664E65242C]] | How to set AdamW's weight decay as you scale model and dataset size | 2024 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-206941B198F3B984.md\|PPR-DOI-206941B198F3B984]] | u-$μ$P: The Unit-Scaled Maximal Update Parametrization | 2024 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BDB9CE149CBF613F.md\|PPR-DOI-BDB9CE149CBF613F]] | Scaling Optimal LR Across Token Horizons | 2024 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-ECF22693137178E6.md\|PPR-DOI-ECF22693137178E6]] | How Does Critical Batch Size Scale in Pre-training? | 2024 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-8D322AEF0B48DD3B.md\|PPR-DOI-8D322AEF0B48DD3B]] | Predictable Scale: Part I, Step Law -- Optimal Hyperparameter Scaling Law in Large Language Model Pretraining | 2025 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-B327235B4397D87B.md\|PPR-DOI-B327235B4397D87B]] | Don't be lazy: CompleteP enables compute-efficient deep transformers | 2025 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-72D707CEA13CDF9A.md\|PPR-DOI-72D707CEA13CDF9A]] | Power Lines: Scaling Laws for Weight Decay and Batch Size in LLM Pre-training | 2025 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D7E9DF3EF37545D5.md\|PPR-DOI-D7E9DF3EF37545D5]] | Completed Hyperparameter Transfer across Modules, Width, Depth, Batch and Duration | 2025 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-9C6A410CD3E900C5.md\|PPR-DOI-9C6A410CD3E900C5]] | Quantifying Hyperparameter Transfer and the Importance of Embedding Layer Learning Rate | 2026 | C3 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-21A03859CDAE30E0.md\|PPR-DOI-21A03859CDAE30E0]] | Let's Scale Step by Step: Compute-Efficient Hyperparameter Transfer for Large-Scale Mixture-of-Experts | 2026 | C3 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5E4A8AB7A8863DFA.md\|PPR-DOI-5E4A8AB7A8863DFA]] | $α$Transfer: Coefficient Transfer for Efficient Model Merging | 2026 | C3 | direct | holds | not in vault | created |

### C4. Toy models and synthetic environments reproducing LM phenomena (75)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/PPR-DOI-5D097D4E22509B72.md\|PPR-DOI-5D097D4E22509B72]] | Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching | 2023 | C4 | indirect | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2507.14805.md\|PPR-ARXIV-2507.14805]] | Subliminal Learning: Language models transmit behavioral traits via hidden signals in data | 2025 | C4 | direct | holds | curated note | pre-existing curated note |
| [[papers/PPR-DOI-56F63E63BAFEF02D.md\|PPR-DOI-56F63E63BAFEF02D]] | Patterning: The Dual of Interpretability | 2026 | C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-0B90C28A32EB6675.md\|PPR-DOI-0B90C28A32EB6675]] | World Properties without World Models: Distributional Associations and the Interpretation of Decoding Results from Language Models | 2026 | C4 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-D2890EBFC350C51B.md\|PPR-DOI-D2890EBFC350C51B]] | Stop Probing, Start Coding: Why Linear Probes and Sparse Autoencoders Fail at Compositional Generalisation | 2026 | C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-DOI-2FF0F3436EC02AE4.md\|PPR-DOI-2FF0F3436EC02AE4]] | RLVR landscapes for iterated multiplications can be benign: Insights from spin-glass theory | 2026 | C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20260925/PPR-DOI-F1F36484F44BEF3A.md\|PPR-DOI-F1F36484F44BEF3A]] | Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning | 2026 | C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/PPR-DOI-00AFA3D4D79F6C67.md\|PPR-DOI-00AFA3D4D79F6C67]] | HiPACE: Hierarchical Phase-Boundary Analysis and Controlled Evaluation of Feature Absorption in Sparse Autoencoders | 2026 | C4 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-EA85CE4811C7F9DF.md\|PPR-DOI-EA85CE4811C7F9DF]] | Grokking through the Lens of Minimum-Norm Interpolation | 2026 | C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-9B40AE28EA53022E.md\|PPR-DOI-9B40AE28EA53022E]] | Shifting Mechanisms: How Positional Encoding Choice Shapes In-Context Retrieval | 2026 | C4, C7 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-2AD6E9E50C2287F6.md\|PPR-DOI-2AD6E9E50C2287F6]] | Targeted Retrieval, Compact Representations: How CoT Reasoning Improves Long-Context Counting | 2026 | C4 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-ED5422724F1DEE16.md\|PPR-DOI-ED5422724F1DEE16]] | Forking: Sudden Overfitting Under Replay | 2026 | C4, C7 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-67A218247B277FE4.md\|PPR-DOI-67A218247B277FE4]] | Misalignment of Low-Loss Regions Causes Grokking | 2026 | C4 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-5DC09EA6D5130536.md\|PPR-DOI-5DC09EA6D5130536]] | Why Subliminal Learning Needs So Much Data: A Noisy Inverse View through Steering Vector Recovery | 2026 | C4 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-CCA325A687A89B7A.md\|PPR-DOI-CCA325A687A89B7A]] | A theory of platonic representations in language models | 2026 | C4 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-E6A42037B8C6B72D.md\|PPR-DOI-E6A42037B8C6B72D]] | How Learning Governs Unlearning across the Memorization-Generalization Spectrum | 2026 | C4 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-E7901623D284A2FF.md\|PPR-DOI-E7901623D284A2FF]] | When Forgetting is not Catastrophic: On the Mechanics of Spurious Forgetting | 2026 | C4 | direct | holds | curated note | pre-existing curated note |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-18E25F24B404F902.md\|PPR-DOI-18E25F24B404F902]] | An Explanation of In-context Learning as Implicit Bayesian Inference | 2021 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-8D27E622AE57EDCE.md\|PPR-DOI-8D27E622AE57EDCE]] | Data Distributional Properties Drive Emergent In-Context Learning in Transformers | 2022 | C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BDD7DD0686BA998C.md\|PPR-DOI-BDD7DD0686BA998C]] | Hidden Progress in Deep Learning: SGD Learns Parities Near the Computational Limit | 2022 | C4, C5 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-44FC8C63546CDF04.md\|PPR-DOI-44FC8C63546CDF04]] | Omnigrok: Grokking Beyond Algorithmic Data | 2022 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F1E9177CD23014D8.md\|PPR-DOI-F1E9177CD23014D8]] | What learning algorithm is in-context learning? Investigations with linear models | 2022 | C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-B5627AED197D2F31.md\|PPR-DOI-B5627AED197D2F31]] | Physics of Language Models: Part 1, Learning Hierarchical Language Structures | 2023 | C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-2AAC94BFB7A727D3.md\|PPR-DOI-2AAC94BFB7A727D3]] | Pretraining task diversity and the emergence of non-Bayesian in-context learning for regression | 2023 | C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1B8AA40F6F4C4D27.md\|PPR-DOI-1B8AA40F6F4C4D27]] | Sudden Drops in the Loss: Syntax Acquisition, Phase Transitions, and Simplicity Bias in MLMs | 2023 | C4, C7 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-C15FF71F5C648902.md\|PPR-DOI-C15FF71F5C648902]] | Physics of Language Models: Part 3.1, Knowledge Storage and Extraction | 2023 | C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-84F5E6818BE09738.md\|PPR-DOI-84F5E6818BE09738]] | Physics of Language Models: Part 3.2, Knowledge Manipulation | 2023 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6D86D6851975575B.md\|PPR-DOI-6D86D6851975575B]] | Compositional Abilities Emerge Multiplicatively: Exploring Diffusion Models on a Synthetic Task | 2023 | C4, C5 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A3BCB861A8EA0FE4.md\|PPR-DOI-A3BCB861A8EA0FE4]] | The Transient Nature of Emergent In-Context Learning in Transformers | 2023 | C4, C7 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E3E287658382D445.md\|PPR-DOI-E3E287658382D445]] | The mechanistic basis of data dependence and abrupt learning in an in-context classification task | 2023 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E817375E3042FF4D.md\|PPR-DOI-E817375E3042FF4D]] | Zoology: Measuring and Improving Recall in Efficient Language Models | 2023 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-4DD41F29879FF7A0.md\|PPR-DOI-4DD41F29879FF7A0]] | Mission: Impossible Language Models | 2024 | C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-CF8ADB3B194D782B.md\|PPR-DOI-CF8ADB3B194D782B]] | In-Context Language Learning: Architectures and Algorithms | 2024 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DAA3B3080E8C68EB.md\|PPR-DOI-DAA3B3080E8C68EB]] | The Evolution of Statistical Induction Heads: In-Context Learning Markov Chains | 2024 | C4 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-932140385EBCC44C.md\|PPR-DOI-932140385EBCC44C]] | Emergent Abilities in Reduced-Scale Generative Language Models | 2024 | C4, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E5B2C91C320E0D59.md\|PPR-DOI-E5B2C91C320E0D59]] | An exactly solvable model for emergence and scaling laws in the multitask sparse parity problem | 2024 | C4, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-147C897B79F4178A.md\|PPR-DOI-147C897B79F4178A]] | A Percolation Model of Emergence: Analyzing Transformers Trained on a Formal Language | 2024 | C4, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-42F2F055936F7A51.md\|PPR-DOI-42F2F055936F7A51]] | Weak-to-Strong Generalization Even in Random Feature Networks, Provably | 2025 | C4, C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-1EC0D1C46466191B.md\|PPR-DOI-1EC0D1C46466191B]] | Decomposing Elements of Problem Solving: What "Math" Does RL Teach? | 2025 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-E5F9108C4ABB8CB8.md\|PPR-DOI-E5F9108C4ABB8CB8]] | Model Organisms for Emergent Misalignment | 2025 | C4, C7 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BE5CBB84F3A1EE01.md\|PPR-DOI-BE5CBB84F3A1EE01]] | Grokking in LLM Pretraining? Monitor Memorization-to-Generalization without Test | 2025 | C4, C7 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-73A95CAFB9599960.md\|PPR-DOI-73A95CAFB9599960]] | Physics of Language Models: Part 4.1, Architecture Design and the Magic of Canon Layers | 2025 | C4 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F1CCFEBA9AFD1EC4.md\|PPR-DOI-F1CCFEBA9AFD1EC4]] | On the Blessing of Pre-training in Weak-to-Strong Generalization | 2026 | C4, C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-582A3CDEDE38338A.md\|PPR-DOI-582A3CDEDE38338A]] | Weak-to-Strong Generalization is Nearly Inevitable (in Linear Models) | 2026 | C4, C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6649EAD3BEDCECAA.md\|PPR-DOI-6649EAD3BEDCECAA]] | The Mechanism of Weak-to-Strong Generalization: Feature Elicitation from Latent Knowledge | 2026 | C4, C6 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-54CCC0EC5804D5E9.md\|PPR-DOI-54CCC0EC5804D5E9]] | Emergent Capabilities Arise Randomly from Learning Sparse Attention Patterns | 2026 | C4, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6AB4DC3A47D5C836.md\|PPR-DOI-6AB4DC3A47D5C836]] | Capability Emergence Can Be Forecast: Per-Seed, In Advance, With Calibrated Intervals, Certified False Alarms, and a Blind Pre-Registered Gate | 2026 | C4, C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-F2F4B6EC5CFEEB0E.md\|PPR-DOI-F2F4B6EC5CFEEB0E]] | Quadratic Weak-to-Strong Generalization in Random Feature Networks via Random Matrix Theory | 2026 | C4, C6 | direct | holds | not in vault | created |
| `2201.02177` | crossref label: Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets | 2022 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2208.01066` | crossref label: What Can Transformers Learn In-Context? A Case Study of Simple Function Classes | 2022 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2209.10652` | crossref label: Toy Models of Superposition | 2022 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2209.11895` | crossref label: In-context Learning and Induction Heads | 2022 | C4, C7 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2210.13382` | crossref label: Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task | 2022 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2212.07677` | crossref label: Transformers learn in-context by gradient descent | 2022 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2301.05217` | crossref label: Progress measures for grokking via mechanistic interpretability | 2023 | C4, C5 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2304.03843` | crossref label: Why think step by step? Reasoning emerges from the locality of experience | 2023 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2305.07759` | crossref label: TinyStories: How Small Can Language Models Be and Still Speak Coherent English? | 2023 | C4 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2306.00802` | crossref label: Birth of a Transformer: A Memory Viewpoint | 2023 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2402.02364` | crossref label: Loss Landscape Degeneracy and Stagewise Development in Transformers | 2024 | C4, C7 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2405.15071` | crossref label: Grokked Transformers are Implicit Reasoners: A Mechanistic Journey to the Edge of Generalization | 2024 | C4 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2407.20311` | crossref label: Physics of Language Models: Part 2.1, Grade-School Math and the Hidden Reasoning Process | 2024 | C4 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |
| `2306.17844` | crossref label: Clock and pizza (modular arithmetic toy) |  | C4 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2310.06301` | crossref label: Phase transitions in a toy model of superposition |  | C4 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2404.07129` | crossref label: Induction-head formation in synthetic ICL |  | C4 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2405.15943` | *(no title recorded by the crossref)* |  | C4 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| `2502.01954` | crossref label: Constrained belief updates (toy transformers) |  | C4 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2504.18274` | crossref label: Susceptibilities in a 3M-parameter transformer |  | C4 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2505.18373` | *(no title recorded by the crossref)* |  | C4 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| `2508.00331` | crossref label: Susceptibility 'body plan' in a small LM |  | C4 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2602.02385` | *(no title recorded by the crossref)* |  | C4 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| `2604.02685` | *(no title recorded by the crossref)* |  | C4, C7 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| `2608.26887` | *(no title recorded by the crossref)* |  | C4 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| `2609.17376` | *(no title recorded by the crossref)* |  | C4, C7 | indirect | none | synthesis/claim mention only | listed by id only (outside the selected subset) |
| <https://simplex.pub/nonergodic-geometry/> | crossref label: Toy transformer; carried to LLMs only via arXiv:2609.17376 (abstract-level, not in papers/). |  | C4 | indirect | none | vault URL item | existing vault URL item, unchanged |
| <https://www.lesswrong.com/posts/oRKemL989qyQ6KZTB/ambiguous-grokking-of-groups> | crossref label: URL-only item outside the Literature Map |  | C4 | indirect | none | vault URL item | existing vault URL item, unchanged |

### C5. Emergence: can it be predicted from smaller scale? (7)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/crossref-small-to-large-20261015/PPR-DOI-AEC8197E85FAE8B2.md\|PPR-DOI-AEC8197E85FAE8B2]] | A Theory for Emergence of Complex Skills in Language Models | 2023 | C5 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-A7DE0D11BA1614B6.md\|PPR-DOI-A7DE0D11BA1614B6]] | Taken out of context: On measuring situational awareness in LLMs | 2023 | C5, C7 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-6E375788900D58D0.md\|PPR-DOI-6E375788900D58D0]] | Understanding Emergent Abilities of Language Models from the Loss Perspective | 2024 | C5 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-CD51192903D265F9.md\|PPR-DOI-CD51192903D265F9]] | Predicting Emergent Capabilities by Finetuning | 2024 | C5 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D31E67E4AECE99F1.md\|PPR-DOI-D31E67E4AECE99F1]] | Multi-Step Reasoning in Korean and the Emergent Mirage | 2025 | C5 | direct | mixed | not in vault | created |
| `2304.15004` | crossref label: Are Emergent Abilities of Large Language Models a Mirage? | 2023 | C5 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2309.01809` | crossref label: Are Emergent Abilities in Large Language Models just In-Context Learning? | 2023 | C5 | method | not-tested | identifier ledger only | listed by id only (outside the selected subset) |

### C6. Weak-to-strong and small-model supervision of larger models (22)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/digest-20261001-20261002/PPR-DOI-72AFE4795C76F70C.md\|PPR-DOI-72AFE4795C76F70C]] | Refusals That Bend: Measuring and Predicting Task Malleability in Embodied VLM Planners | 2026 | C6 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-500F92E155DA5B56.md\|PPR-DOI-500F92E155DA5B56]] | Speculative Safety Honeypot: Toward Proactive Defense Against Multi-turn Agent Attacks | 2026 | C6 | method | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-B0DF33D230A5BCB3.md\|PPR-DOI-B0DF33D230A5BCB3]] | External Observers May See More Clearly: Cross-Model Span-Level Hallucination Detection in Large Language Models via Hidden State Probing | 2026 | C6 | direct | holds | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-E1FD26F36D1E3E75.md\|PPR-DOI-E1FD26F36D1E3E75]] | Control OSWorld: An AI Control Environment for GUI Computer Use Agents | 2026 | C6 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-EC5D09955853B1C5.md\|PPR-DOI-EC5D09955853B1C5]] | Decide Before You Look: Learning Which Retrieved Memories Deserve Pixels | 2026 | C6 | direct | holds | curated note | pre-existing curated note |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3539742FCE55FFE1.md\|PPR-DOI-3539742FCE55FFE1]] | An Emulator for Fine-Tuning Large Language Models using Small Language Models | 2023 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-BDE21AF93B32EF88.md\|PPR-DOI-BDE21AF93B32EF88]] | Tuning Language Models by Proxy | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-57E6E52D34665218.md\|PPR-DOI-57E6E52D34665218]] | Aligner: Efficient Alignment by Learning to Correct | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D3587F307662173D.md\|PPR-DOI-D3587F307662173D]] | Debating with More Persuasive LLMs Leads to More Truthful Answers | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-4D912B4A09CE0A7A.md\|PPR-DOI-4D912B4A09CE0A7A]] | Easy-to-Hard Generalization: Scalable Alignment Beyond Human Supervision | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-DF3568904DF37C69.md\|PPR-DOI-DF3568904DF37C69]] | Model Extrapolation Expedites Alignment | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-238513BDD4AFF8B1.md\|PPR-DOI-238513BDD4AFF8B1]] | Quantifying the Gain in Weak-to-Strong Generalization | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-5F07FD1F3D8C7D23.md\|PPR-DOI-5F07FD1F3D8C7D23]] | Theoretical Analysis of Weak-to-Strong Generalization | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-7CF05335068E0D27.md\|PPR-DOI-7CF05335068E0D27]] | A transfer learning framework for weak-to-strong generalization | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-3F7F83C64BE05E5A.md\|PPR-DOI-3F7F83C64BE05E5A]] | Weak-to-Strong Search: Align Large Language Models via Searching over Small Language Models | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-401BF64BA7043F19.md\|PPR-DOI-401BF64BA7043F19]] | On scalable oversight with weak LLMs judging strong LLMs | 2024 | C6 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-7164C2B2B8624E2F.md\|PPR-DOI-7164C2B2B8624E2F]] | Weak-to-Strong Reasoning | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-03930F43B82EED52.md\|PPR-DOI-03930F43B82EED52]] | Smaller, Weaker, Yet Better: Training LLM Reasoners via Compute-Optimal Sampling | 2024 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D130B76477BE82E4.md\|PPR-DOI-D130B76477BE82E4]] | Weak-to-Strong Generalization via Direct On-Policy Distillation | 2026 | C6 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-19B8EFB5BC242274.md\|PPR-DOI-19B8EFB5BC242274]] | Eliciting Weak-to-Strong Generalization with On-Policy Reverse Distillation | 2026 | C6 | direct | holds | not in vault | created |
| `2312.09390` | crossref label: Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision | 2023 | C6 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2506.00653` | crossref label: Linear representation transferability: small models steer large ones |  | C6, C7 | direct | none | identifier ledger only | listed by id only (outside the selected subset) |

### C7. Training dynamics and interpretability across model suites (36)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| [[papers/PPR-DOI-F2CD8E504379E78A.md\|PPR-DOI-F2CD8E504379E78A]] | The Platonic Representation Hypothesis | 2024 | C7 | indirect | holds | curated note | pre-existing curated note |
| [[papers/PPR-ARXIV-2609.01048.md\|PPR-ARXIV-2609.01048]] | Lagged Coupling: Internal Representations Become Readable Before They Become Causal | 2026 | C7 | direct | mixed | curated note | pre-existing curated note |
| [[papers/PPR-DOI-87CC4CEBDC713435.md\|PPR-DOI-87CC4CEBDC713435]] | Are Stated Reasoning Steps Causally Load-Bearing? | 2026 | C7 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/PPR-DOI-C6AFC5C963E57FFC.md\|PPR-DOI-C6AFC5C963E57FFC]] | What Converges in the Platonic Representation Hypothesis? Structure over Geometry | 2026 | C7 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-A2A33E97B8268183.md\|PPR-DOI-A2A33E97B8268183]] | Effective Does Not Mean Useful: Conditional Functional Substitutability for Redundancy and Scaling in Transformers | 2026 | C7 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261001-20261002/PPR-DOI-395B31A1158EFBF5.md\|PPR-DOI-395B31A1158EFBF5]] | Probe with Participation Trophies: Random-Reward RL as a Probe of LLM Capability | 2026 | C7 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-D851CB64FD9D4671.md\|PPR-DOI-D851CB64FD9D4671]] | LUMOS: Tracing Parametric Knowledge from Training Data to Behavioral Outputs in LLMs | 2026 | C7 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-3B600347D95B1C7C.md\|PPR-DOI-3B600347D95B1C7C]] | Slaying the Hydra: Interaction-Aware Circuit Discovery in Language Models | 2026 | C7 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-61A57206DA89335C.md\|PPR-DOI-61A57206DA89335C]] | Copying Before Suppression: What Drives a Below-Chance Dip During Language Model Training? | 2026 | C7 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261006/PPR-DOI-21442C853537437D.md\|PPR-DOI-21442C853537437D]] | Greedy Local Learning for Language Model Pretraining: Gaps and Objective Design | 2026 | C7 | indirect | mixed | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-40C5C26093F997B5.md\|PPR-DOI-40C5C26093F997B5]] | Harmful SFT Leaves a Continuous Trace in LLM Checkpoint Updates | 2026 | C7 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-4ACB30A2BE316353.md\|PPR-DOI-4ACB30A2BE316353]] | Matching Object or Relation? Tracing Abstract Reasoning Inside VLMs | 2026 | C7 | indirect | not-tested | curated note | pre-existing curated note |
| [[papers/digest-20261007/PPR-DOI-CE3ED05437506CE1.md\|PPR-DOI-CE3ED05437506CE1]] | Does Steering Break Your Model? A Multi-Dimensional Evaluation Suite for LLM Steering Methods | 2026 | C7 | indirect | holds | curated note | pre-existing curated note |
| [[papers/digest-20261008/PPR-DOI-F19DE69C5A59B7F5.md\|PPR-DOI-F19DE69C5A59B7F5]] | A Deafening Silence: Catastrophic Forgetting Lives in the Output Embeddings of Tokens the Data Never Speaks | 2026 | C7 | direct | holds | curated note | pre-existing curated note |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-D6F725C296CE22FD.md\|PPR-DOI-D6F725C296CE22FD]] | Memorization Without Overfitting: Analyzing the Training Dynamics of Large Language Models | 2022 | C7 | direct | mixed | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-87804CD20C648367.md\|PPR-DOI-87804CD20C648367]] | Training Trajectories of Language Models Across Scales | 2022 | C7 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-0395F68CBDF4DD9D.md\|PPR-DOI-0395F68CBDF4DD9D]] | Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling | 2023 | C7 | method | not-tested | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-EF7DCEA41A217C64.md\|PPR-DOI-EF7DCEA41A217C64]] | PolyPythias: Stability and Outliers across Fifty Language Model Pre-Training Runs | 2025 | C7 | direct | holds | not in vault | created |
| [[papers/crossref-small-to-large-20261015/PPR-DOI-37A34F6B794D30A1.md\|PPR-DOI-37A34F6B794D30A1]] | Toward a Theory of Generalizability in LLM Mechanistic Interpretability Research | 2025 | C7 | direct | mixed | not in vault | created |
| `2307.09458` | crossref label: Does Circuit Analysis Interpretability Scale? Evidence from Multiple Choice Capabilities in Chinchilla | 2023 | C7 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2308.03296` | crossref label: Studying Large Language Model Generalization with Influence Functions | 2023 | C7 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2310.06824` | crossref label: The Geometry of Truth: Emergent Linear Structure in Large Language Model Representations of True/False Datasets | 2023 | C7 | direct | mixed | identifier ledger only | listed by id only (outside the selected subset) |
| `2406.11717` | crossref label: Refusal in Language Models Is Mediated by a Single Direction | 2024 | C7 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2407.10827` | crossref label: LLM Circuit Analyses Are Consistent Across Training and Scale | 2024 | C7 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2410.06981` | crossref label: Quantifying Feature Space Universality Across Large Language Models via Sparse Autoencoders | 2024 | C7 | direct | holds | identifier ledger only | listed by id only (outside the selected subset) |
| `2202.07206` | crossref label: Term-frequency effect across model sizes |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2305.08809` | crossref label: Interpretability at scale (Alpaca 7B) |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2309.12288` | crossref label: Reversal curse across model sizes |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2402.16837` | crossref label: Latent multi-hop reasoning across model scales |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2406.16254` | crossref label: Confidence-regulation neurons recur up to 7B |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2502.06258` | crossref label: Emergent response planning scales with model size |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2507.22918` | crossref label: Shared representations across scaled LLMs |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2510.07192` | crossref label: Poisoning needs near-constant samples across 600M-13B |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2510.12077` | crossref label: LLC vs compressibility on Pythia up to 6.9B |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2601.13358` | crossref label: How scale restructures reasoning (two model scales) |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |
| `2605.29548` | crossref label: Why larger models learn more |  | C7 | indirect | none | identifier ledger only | listed by id only (outside the selected subset) |

### No category assigned (3)

| Item | Title | Year | Tags | Kind (triage) | Result (triage) | Vault layer | This import |
|---|---|---|---|---|---|---|---|
| <https://proceedings.neurips.cc/paper_files/paper/2021/file/5a4b25aaed25c2ee1b74de72dc03c14e-Paper.pdf> | crossref label: URL-only item outside the Literature Map |  | — | indirect | none | vault URL item | existing vault URL item, unchanged |
| <https://www.goodfire.com/research/interpreting-lm-parameters> | crossref label: Small-model parameter decomposition; no transfer claim (scale-up is stated future work only implicitly). |  | — | indirect | none | vault URL item | existing vault URL item, unchanged |
| <https://www.lesswrong.com/posts/rcEYQhAd45WaDrw2S/some-intuitions-on-steering-vectors> | crossref label: Steering mechanism essay; no small-to-large claim. |  | — | indirect | none | vault URL item | existing vault URL item, unchanged |

## First-party (9D) work on this question (not literature)

Pointers the crossref collected from 9D repositories and this vault (frozen at `attachments/crossref-small-to-large-20261015/out_layers.json`, `first_party`). Each source file was re-opened before this synthesis was frozen and its SHA-256 still matches the crossref's recorded value. The notes are the crossref's summaries, reproduced as status records; they are not re-derived, are not external evidence and do not count toward any literature pattern.

| Source (line range) | Provenance class | Crossref summary | SHA-256 re-check |
|---|---|---|---|
| `~/dev/9d-learnability-research-ladder/workspaces/gradient-selection/interp_direct/size_ladder_20261013/PLAN.md` L7-L9 | protocol (first-party), Stage 1 executed | Qwen2.5 size ladder 0.5B->1.5B->3B, GSM8K LoRA SFT; X05 arm reuses 0.5B H2 picks at 1.5B. As of the PLAN tail (D1 readout), Stage 1 done, gate G1 overlap failed on one seed (0.696<0.70), user decision open; no 1.5B H2/X05 outcome exists. | matches |
| `~/dev/9d-learnability-research-ladder/workspaces/gradient-selection/interp_direct/size_ladder_20261013/PLAN.md` L26-L26 | protocol (first-party) | Pre-registered decision rule for X05 ~ H2 (proxy selection). | matches |
| `~/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/setup_sweep_20261015/RESULTS.md` L9-L13 | executed result (first-party) | 15 setups x R/H2 x 5 seeds; five theta0 setup-level signals; all NOT PREDICTIVE (Holm p=1; n=15 underpowered for \|rho\|<0.45). | matches |
| `~/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/setup_sweep_20261015/RESULTS.md` L22-L22 | executed result (first-party) | Herding gain at Qwen2.5-1.5B GSM8K (+4.65) vs base recipe 0.5B (+3.15, L25); selection computed on the 1.5B itself, not transferred. S11 (1.5B MATH) -0.48. | matches |
| `~/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/setup_sweep_20261015/RESULTS.md` L55-L59 | executed result (first-party) | Cross-family non-transfer of the H2 effect (Qwen2.5-0.5B -> Qwen3.5). | matches |
| `~/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/scorecard_20261014/SCORECARD.md` L157-L157 | status (first-party) |  | matches |
| `~/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/scorecard_20261014/SCORECARD.md` L147-L149 | executed result summary (first-party) |  | matches |
| `~/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/scorecard_20261014/SCORECARD.md` L154-L155 | executed result (first-party) | Short/partial-run proxy: per-seed s(125) 0.08-0.87, 'a weak per-run forecast'. | matches |
| [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923\|SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]] L34-L34 | executed results (first-party, vault synthesis) | Large-to-small latent bridge; cross-scale but not a small->large prediction (indirect). | matches |
| `~/dev/9d-spectral-research/applications/scaling_law/results/NOTES.md` L7-L7 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/papers/scaling_law/paper/scaling_laws.tex` L429-L429 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/applications/pac_bayes/PUBLICATION.md` L223-L223 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/memory/research/mneme/previous/theory.tex` L2862-L2862 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/memory/research/mneme/previous/theory.tex` L3021-L3021 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/memory/research/mneme/previous/prototype/t9b_results.json` L33-L34 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/applications/01_scaling_law_derivation.md` L48-L50 | protocol (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/applications/05_emergence_phase_transition.md` L5-L5 | protocol (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/README.md` L52-L52 | first-party theory | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-learnability-research/previous/prior-results/scaling_law/README.md` L15-L15 | first-party theory with historical executed verifier | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/papers/backward_bottleneck/theory/empirical_findings.md` L59-L59 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/statistical-mechanics/documentings/jepa_dsi.tex` L428-L428 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-spectral-research/statistical-mechanics/reasoning/progress.md` L52-L52 | executed result (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-learnability/research/learnability.tex` L1199-L1201 | first-party theory | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| `~/dev/9d-learnability-research/workspaces/towa/plans/plans.tex` L269-L270 | protocol (first-party) | FTS-reachable first-party (spectral scaling-law / proxy lineage) | matches |
| [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902\|SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]] L303-L303 | first-party synthesis inference (vault) | Vault's own recommendation; not literature. | matches |
| [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903\|SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903]] L218-L219 | first-party historical claim (A05/A06 spectral scaling law) | First-party; vault boundary says population curve, not datapoint value. | matches |
| [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903\|SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903]] L215-L215 | first-party historical claim (A02 Kronecker spectral identity) | Cross-architecture/size structural check, no data-value transfer. | matches |
| [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903\|SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903]] L445-L445 | first-party protocol/plan | Missing-cell matrix; repeated at L542 ('3 shrunk / target / enlarged model scaling probe'). | matches |

- The size-ladder pointer records a protocol whose decision was open at crossref time; it is a status, not an outcome, and this synthesis does not update it.

## Shared bounded proposition

None is asserted. The pattern is that the crossref found small-to-large transfer claims in every category. `holds` is its most common result label (171 of 377), beside 69 `mixed`, 31 `fails`, 63 `not-tested` and 43 with no label, all from abstract- or note-level reading. Whether any claim holds under matched conditions, and whether any bears on predicting fine-tuning data value from small models, is unaudited.

## Boundary conditions

- Identity and metadata are verified for the new notes; **content is not**. Every new note carries `positive_evidence_eligibility: not-assessed-metadata-only` and `scientific_claim_eligibility: not-assessed`.
- Pre-existing curated notes keep their own depth and eligibility; this synthesis does not upgrade them.
- Ledger, synthesis-only and source-text-only items are unverified identities.
- `RECALL_GATE_BLOCKED` stands for any new spend.

## Verdict

`retrieved-evidence-pattern`. Coverage is closed over the frozen crossref list (377/377 items placed), but eligibility, comparability and independence were not audited, so no convergent, mixed or conflicting verdict is issued.

## Audit trail

- Corpus snapshot ID from [[Corpus Snapshot Receipt]]: `corpus-92b04db81c08890e2d3e26df`.
- Frozen inputs (byte-exact, SHA-256 in `attachments/crossref-small-to-large-20261015/SOURCE.json` and `MANIFEST.sha256`): papers.json `48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7`, BRIEF.md `7b55380fd924f50716b4468a4819558ddd8b512d6b0ed265df148e74830401d1`, COVERAGE.json `3b1cd1ffc8582f3e8e7519721e42d9b7f8f0f21907fb06d9ddc970c697309065`, out_external.json `edd06df548b30b720b47e3465f47dbd621a0770aeda2c5e1b6671042dd42826b`, out_layers.json `2796c38c6b73004e7fdd41758ff85cf45cfa30c5c883b542416744b7344aa1c4`; selected subset `cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d`.
- Search queries (the crossref's source full-text terms): `"scaling law"`, `"scaling law"* (prefix: laws)`, `"proxy model"`, `"small model"`, `"reference model"`, `"model ladder"`, `extrapolat*`, `muP`, `µP`, `µTransfer / mutransfer`, `"weak-to-strong"`, `emergent`, `"toy model"`, `TinyStories`, `Pythia`, `DataDecide`, `RegMix`, `DoReMi`, `"data mixing law"`, `"transfer across scale"`, `transfer NEAR scale (supplement)`, `"larger models"`, `superposition`, `"induction head"`, `grokking`, `"smaller model" (supplement)`, `"size ladder" (supplement)`, `"proxy run" / "small-scale" (supplement)`, `"emergent abilities" (supplement)`, `Superfiltering / LESS transfer (supplement)`.
- Dedup: every arXiv id in the list, and its DataCite DOI `10.48550/arxiv.<id>`, checked against `arxiv:`/`doi:` frontmatter of all 1475 `papers/**` notes; journal DOIs from the API bytes and exact official titles were also checked; no selected id was already canonical.
- Identity evidence: 11 export-API batch captures (at most 20 ids, at least 3 s apart), 201 DataCite records and 201 live abstract pages under `.cache/crossref-small-to-large-20261015/`, each hashed in the coverage receipt.
- Original paper text reopened: **none** (metadata import). Quotations verified: none.
- Follow-up (2026-10-15, user-approved): `2305.13169` added under the recorded title-comparison deviation; the 200 notes written first were regenerated and are byte-identical before and after (proof in the coverage receipt). The host's in-place `curated_snapshot.py` run that overwrote the main pointer files is recorded in [[Curated Snapshot Receipt Correction 20261015]].
- Pre-existing anomaly observed, not repaired: five identities (`2609.28625`, `2609.29060`, `2609.29496`, `2609.29551`, `2609.30063`) each have two notes with the same filename, in `papers/` and `papers/digest-20260925/`; this synthesis links the path the crossref recorded.
- Duplicate and independence groups checked: duplicates by identity only; research-group independence not assessed.

## Related work

- Collection: [[papers/crossref-small-to-large-20261015/README]]
- Receipt: `generated/crossref-small-to-large-20261015-coverage.json`
- URL-only item: [Neural Networks Are Already Clean](https://already-clean.goodfire.com/) in the [[Literature Map]].
- Related syntheses: [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]], [[SYN-TASK-CONDITIONED-SUFFICIENCY-DATA-CURRICULUM-20260904]], [[SYN-LEARNABILITY-ABSOLUTE-EVIDENCE-AGGREGATE-20260903]] (first-party), [[SYN-BERGSON-LIBRARY-AND-9D-PIPELINES-20261004]]
