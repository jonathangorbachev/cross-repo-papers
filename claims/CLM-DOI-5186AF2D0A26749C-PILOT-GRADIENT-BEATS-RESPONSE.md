---
type: empirical-claim
claim_id: CLM-DOI-5186AF2D0A26749C-PILOT-GRADIENT-BEATS-RESPONSE
provenance: external-literature
paper: PPR-DOI-5186AF2D0A26749C
consensus_eligible: false
stance: descriptive
comparability: mechanistically-relevant
population_or_model: small-scalar-output-tanh-network-RMSProp
intervention: normalized-one-step-response-proxy
comparator: initial-loss-normalized-gradient-norm-baseline
metric: within-seed-pooled-Pearson-correlation-with-20-update-fractional-loss-improvement
effect: gradient-baseline-has-higher-correlation-in-all-five-reported-seeds
uncertainty: descriptive-correlations-no-confidence-intervals-or-significance-claims
sample_size: 'five training-history seeds; 48 dependent conditions per seed'
conditions: [synthetic-regression, retained-versus-reset-RMSProp-state, matched-initial-parameters, exploratory-not-preregistered]
evidence_type: paper-reported-negative-exploratory-pilot
source_path: /Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2602.07950v3.pdf
source_sha256: c851f4610d2fff338e5218a3df551e044b940ab0d0fd5a2abeeed0c28bf82096
source_location: 'PDF p. 12 Appendix C.1-C.2 and Table 2'
independence_group: Okanohara-Preferred-Networks-thermodynamic-learning
limitations: [not-finite-horizon-Gramian, no-enforced-joint-retention-target, dependent-within-seed-conditions, not-robotics]
created_from_corpus: corpus-92b04db81c08890e2d3e26df
---

# Gradient baseline exceeds the tested response proxy in the five-seed pilot

## Atomic proposition

In Appendix C's five reported training-history seeds, the normalized gradient-norm baseline has higher within-seed pooled Pearson correlation with twenty-update fractional improvement than the paper's one-step RMSProp response proxy.[7]

## Evidence

> The gradient baseline exceeds the response proxy at 20 steps in all five seeds.[7]

| Training-history seed | Response proxy vs 20-step improvement | Gradient baseline vs 20-step improvement |
|---|---:|---:|
| 11 | 0.2619 | 0.5650 |
| 29 | 0.5112 | 0.7512 |
| 103 | 0.5723 | 0.7549 |
| 2027 | 0.1965 | 0.5248 |
| 314159 | 0.5224 | 0.7754 |

These are Table 2's reported cells, visually checked on physical PDF page 12. Within each seed the conditions share a history; they pool four checkpoints, six task angles and two optimizer-state conditions. The paper does not treat them as independent sample-level replications and reports no confidence intervals or significance claims.[7]

## Comparability judgment

**Mechanistically relevant**, solely as a warning to validate response-based diagnostics against simpler baselines. This is not a test of 9D, π0.5 or robotic recovery. The predictor is not a finite-horizon controllability Gramian, and the pilot does not enforce the theorem's joint learning–retention target.[7]

## Eligibility judgment

Retain this negative result when using [[PPR-DOI-5186AF2D0A26749C]] in [[SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909]]. It blocks claiming that the article empirically validates a generally superior plasticity predictor. It does not refute the correctly scoped linear-control identity or prove all response estimates useless.

## Audit

- [x] v3 identity and physical PDF page checked.
- [x] All five table rows retained; no seed omitted.
- [x] Direction of each comparison checked programmatically.
- [x] Independent history versus dependent condition distinction retained.
- [x] Negative proxy result separated from the formal Gramian result.
- [x] No population-level or robot-transfer claim.

## Sources

[7] https://arxiv.org/pdf/2602.07950v3
