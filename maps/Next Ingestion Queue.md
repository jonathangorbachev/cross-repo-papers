---
type: queue
tags: [queue, ingestion, evaluation]
---

# Next Ingestion Queue

## Decision

Curate papers and claims only when they answer a frozen experiment proposition. Do not convert all 1,984 identifier candidates (`candidates-298a42f2471c81b1d2456951`) into empty notes.

## Queue A — learnability evidence

### A1. BIF query-wide result

Target proposition: BIF predicts held-out finite delete effects at useful episode/subepisode resolution for a frozen π0.5 head.

Search first:

- [data-lit.md](file:///Users/jonathangorbachev/dev/9d-reasoning/data-lit.md)
- [influence_and_attribution.md](file:///Users/jonathangorbachev/dev/9d-learnability/foundations/applied/influence_and_attribution.md)
- CUPID, QoQ, ATHENA, Demo-SCORE, FT-NCFM, ICONS, TRAK, datamodels, and DsDm entries

Keep model/head/loss/rollout conditions explicit; retrospective fixed-head loss attribution is not automatically comparable to full-policy retraining or rollout utility.

### A2. Closed-loop selector audit

Target proposition: a data selector improves official policy success when its complete selected subset is actually consumed.

Search cheap, learned, and causal method classes separately. Extract training-budget parity, candidate exposure, evaluation episodes, uncertainty, corruption labels, and outcome metric. Do not compare a broken zero-utility instrument against published valid experiments as though the methods were matched.

### A3. RoboTwin blocked design

Target proposition: none—the experiment did not run. Literature work here should address benchmark/checkpoint exposure and disjoint-evaluation design, not selector efficacy.

## Queue B — memory and action

1. External papers on persistent/event memory for VLAs and world models
2. Correct-versus-wrong content controls
3. Temporal alignment and present-conditioned retrieval
4. Frozen-policy failure→external label→history/latest-failure→reset/reload→matched retry
5. Same-prestate, same-noise, and action-specific verification

Keep working memory, episodic memory, procedural/weight memory, retrieval databases, K/V state, and external consequence memory distinct. Exclude MIKASA from VLA evaluation recommendations; use the Stanford GMP/MemMimic T4 meaning of `vla` unless the user changes scope.

## Queue C — theory objects

1. Engram primitive
2. Address formation Φ(h,z,a)
3. Predictive/future-effect values
4. Memory-conditioned operator K_M
5. Spectral slots/capacity/interference
6. Category-theory mappings with formal-correspondence versus empirical-evidence labels
7. Finite-update learnability and value calibration

## Retrieval evaluation before expansion

Create ten known-answer cases spanning learnability, memory, action, reasoning, and spectral theory. For each case record:

- frozen target proposition;
- known relevant paper IDs;
- expected exact source passages;
- known tempting but non-comparable papers;
- expected blocked/null/contradictory evidence;
- top-k recall;
- quote/source accuracy;
- comparability errors;
- unsupported synthesis claims.

Only add embeddings after lexical retrieval fails known-answer recall for semantic—not identifier or condition—reasons.
