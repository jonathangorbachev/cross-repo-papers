---
type: empirical-claim
claim_id: CLM-DOI-456155BAA051BD30-GPT2-WIKITEXT-LDS-ORDER
provenance: external-literature
paper: "[[PPR-DOI-456155BAA051BD30]]"
experiment: null
consensus_eligible: false
stance: indirect-support
comparability: mechanistically-relevant
population_or_model: GPT-2 fine-tuned on WikiText (Ilyas and Engstrom 2025 recipe; batch size 64; Adam root-epsilon 1e-6)
intervention: attribution scores from MAGIC, SOURCE, EK-FAC and TrackStar (per-module projection 1024)
comparator: the other listed methods, each scored against the same ground truth
metric: mean Spearman linear datamodeling score (LDS) and Pearson r over 50 query items, ground truth from N = 400 leave-out retrains
effect: "LDS: MAGIC 0.983 ± 0.005; SOURCE 0.387 ± 0.039; EK-FAC 0.257 ± 0.015; TrackStar 0.184 ± 0.015"
uncertainty: "95% bootstrap CI over the 400 retrained models (authors)"
sample_size: "50 queries; 400 retrained models"
conditions: [gpt2-wikitext-finetune, causal-lm, fp32-or-tf32-not-stated-per-row, single-recipe, authors-own-library]
evidence_type: reported-retraining-validation
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/bergson-20261004/official/2606.11660v4.pdf"
source_sha256: 564e2047d445b5cf2755e378d48b40171806d8ee6c73024b1e1f6f47c801c50b
source_location: "PDF v4 p. 4, Table 1 and §5.1 (layout extraction attachments/bergson-20261004/official/2606.11660v4.txt lines 261-287 and 316-331)"
quote: "Mean Spearman (LDS) and Pearson correlations over 50 queries. Results for GPT-2 fine-tuned on WikiText data. 95% confidence intervals by bootstrap over the N = 400 re-trained models."
independence_group: EleutherAI-Quirke-2026-Bergson
limitations: [single-small-LM-setting, authors-own-implementation-and-benchmark, LDS-is-not-fixed-budget-selection-gain, repository-leaderboard-uses-a-different-recipe-with-different-values, no-independent-replication-in-vault]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# On GPT-2/WikiText, unrolled differentiation predicts leave-out retraining far better than single-checkpoint influence

## Atomic proposition

In the authors' GPT-2/WikiText fine-tuning setup, MAGIC's attribution scores predict query loss after random leave-out retraining almost perfectly (LDS 0.983). SOURCE (0.387), EK-FAC (0.257) and projected TrackStar (0.184) do far worse, in that order.

## Evidence

The evidence is Table 1 and §5.1 of the v4 PDF. Each value is the mean over 50 attributed test items, with ground truth from 400 retrained models. The authors write: "We achieve comparable MAGIC, SOURCE, and EK-FAC linear datamodeling scores to those reported in Ilyas and Engstrom (2025); Bae et al. (2024)."

The repository leaderboard is a separate cut with a different recipe: 4,608 chunks, batch 256, lr 4e-4, 4 epochs and 100 random subsets (`attachments/bergson-20261004/external/repo-5f0a408/docs_leaderboard.rst`). It gives the same order with different values: MAGIC 0.931, EK-FAC 0.454, TrackStar (projection 64) 0.270. The two cuts are not pooled.

## Comparability judgment

**Mechanistically relevant.** The proposition concerns how well an attribution method predicts the effect of removing random subsets. The 9D gradient-herding work instead measures selection gains at a fixed budget (Qwen 0.5B, LoRA; GSM8K/MBPP) and success-grounded or held-out-loss gradient scores on GR00T N1.7. Neither the endpoint nor the model family matches.

## Eligibility judgment

This claim is not eligible as direct support for any 9D curation proposition. It establishes a ranking of attribution methods under one LM recipe. It does not show that a better-ranked method yields better fixed-budget selection or better closed-loop robot success. The authors ran both the implementation and the benchmark, and the vault holds no independent replication.

## Audit

- [x] ID and filename follow [[Note Creation and ID Rules]]
- [x] Claim is atomic (one table, one setting)
- [x] Paper identity is verified (arXiv API, abs-page history, DataCite, PDF)
- [x] Quote matches the original source (reading-order extraction checked)
- [x] Source-file hash and exact location are recorded
- [x] Metric direction and units checked (higher LDS = better)
- [x] Conditions and comparator checked; the leaderboard cut is kept separate
- [x] Duplicate/lineage and independence group checked (same group as PPR-DOI-039CB18BAFC29D89)
