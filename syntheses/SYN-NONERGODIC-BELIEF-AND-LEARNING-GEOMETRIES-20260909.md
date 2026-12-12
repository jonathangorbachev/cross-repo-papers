---
type: synthesis
status: retrieved-evidence-pattern
question: "Are nonergodic predictive-state geometry, parameter-ensemble transport geometry, and history-dependent learning reachability the same scientific object, and what can each legitimately constrain for 9D memory and action models?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
experiment_sources: []
eligibility_rule: "All three user-nominated sources are included; claims are eligible only within their exact state space, dynamics, comparator, metric and evidence class. Shared geometric vocabulary is not direct comparability."
direct_studies: []
indirect_studies:
  - PPR-DOI-AF47243091F179D8
  - PPR-DOI-5186AF2D0A26749C
  - https://simplex.pub/nonergodic-geometry/
excluded_studies: []
---

# Nonergodic belief geometry, irreversible learning transport, and history-dependent reachability

## Decision

The three sources are complementary but concern **different state spaces and different questions**. They must not be merged into one geometry or counted as three votes for a thermodynamic-memory mechanism:

1. **Simplex article:** what predictive state an ideal observer maintains within a token sequence drawn from a latent, nonergodic mixture, and whether that state is linearly decodable from a trained transformer's residual stream.[1]
2. **Thermodynamic Learning Part I:** the minimum quadratic transport action required to move a distribution over model configurations between fixed endpoints.[4]
3. **Thermodynamic Learning Part II:** whether allowed future inputs can reach a particular joint acquisition-retention target from the learner's current history-dependent extended state.[7]

No nominated source defines or validates a map equating these objects.

## Target proposition

- **Systems/populations:** finite-state nonergodic sequence generators and small transformers; smooth parameter-ensemble distributions under idealized transport dynamics; history-dependent linear or locally linearized learners.
- **Question:** whether their respective geometries can be identified, and what each constrains for memory/action-model interpretation.
- **Comparators:** untrained versus trained transformer decoding for Simplex; realized versus minimum-action transport for Part I; reachable versus unreachable target displacement and inexpensive gradient baselines for Part II.
- **Metrics:** held-out linear-readout `R^2`; integrated quadratic transport action and `W_2`; minimum future-input energy and the paper's exploratory improvement correlations.
- **Conditions:** only the assumptions and evidence class reported by each source.
- **Exclusions:** no claim of VLA performance, Alpha-2 validation, physical thermodynamic identity, causal representation use, external consensus or authorization for a new experiment.

## Retrieval coverage

The denominator is exactly the three user-nominated URLs. Curated-note and source-corpus searches used exact arXiv IDs, exact titles, `nonergodic`, `belief geometry`, `Epistemic Speed Limit`, and `Wasserstein AND entropy production` against corpus snapshot `corpus-92b04db81c08890e2d3e26df`.

The exact nominated sources are:

- [The Geometry of Nonergodic Composition](https://simplex.pub/nonergodic-geometry/).[1]
- [A Thermodynamic Theory of Learning I](https://arxiv.org/pdf/2601.17607); the versionless PDF is byte-identical to current v2, whose metadata and arXiv DOI were independently checked.[2][5][6]
- [A Thermodynamic Theory of Learning Part II](https://arxiv.org/abs/2602.07950); the current record resolves to v3, which is the version retained and audited in the existing canonical note.[3][7]

| Candidate | Identity decision | Disposition |
|---|---|---|
| [The Geometry of Nonergodic Composition](https://simplex.pub/nonergodic-geometry/) | URL-only Simplex/Belief Updates research article; exact-title arXiv and Crossref searches found no canonical paper identity | directly relevant; retained in this synthesis without inventing a `PPR-*` ID |
| [[PPR-DOI-AF47243091F179D8|Thermodynamic Learning Part I]] | DOI `10.48550/arxiv.2601.17607`; arXiv v2; new canonical paper note | directly relevant to parameter-ensemble transport; indirect to 9D mechanisms |
| [[PPR-DOI-5186AF2D0A26749C|Thermodynamic Learning Part II]] | DOI `10.48550/arxiv.2602.07950`; current arXiv v3; existing canonical paper note reused | changed estimand: target-specific history-dependent reachability; not a duplicate of Part I |

The exact-ID source FTS queries returned no indexed-body hits. The broader Wasserstein/entropy query returned one first-party receipt candidate, excluded as external evidence. The current curated layer already contained Part II; curated notes are not indexed in source FTS. The older generated paper-candidate summary was used only for collision discovery because its recorded corpus cut predates the current snapshot.

## Three geometries

```text
latent generator + observed context
              |
              v
predictive belief eta_t = (w_1 eta_1, ..., w_N eta_N)
              |
              | linear decoding only
              v
transformer residual activations

training procedure: q_0 -- path q_s(theta) --> q_1
                         |
                         v
              action Sigma >= W_2(q_0,q_1)^2

current learner state s_A=(theta_A,h_A) + allowed future inputs
                         |
                         v
          reachable displacement / target-conditioned cost

No identity map among eta_t, q_s(theta), and s_A is supplied.
```

### 1. Nonergodic predictive-state geometry

For a block-diagonal mixture of latent generators, the Simplex article decomposes the predictive belief as

\[
\eta=(w_1\eta_1,\ldots,w_N\eta_N),\qquad \sum_n w_n=1,
\]

where `w_n` is posterior weight on component `n` and `eta_n` is the within-component belief state.[1] Projecting onto one component gives `w_n eta_n`, so evidence for one source expands its component geometry while shrinking alternatives toward the origin.[1]

The article trains a four-layer, width-128 decoder-only transformer on length-128 sequences from an equal mixture of two three-state Mess3 generators. A held-out linear map from block-3 residual activations to the exact weighted belief vectors reaches about `R^2=0.985`, versus about `0.45` in an untrained network; the final block reaches about `0.99`.[1]

This is an initial positive decodability result, not a causal intervention. The page reports one synthetic generator family and architecture, but no seed count, held-out sample count, confidence interval or code repository. Small initialization is reported as important for the clean geometry.[1]

The key conceptual point for Markovity is bounded: the predictive vector is a sufficient state for the future distribution of the specified HMM process, while nonergodic composition requires uncertainty over both active component and within-component state.[1] This does not show that an arbitrary VLA representation is Markov-sufficient or that a linearly decodable belief is behaviorally used.

### 2. Parameter-ensemble transport geometry

Part I defines a path `q_s(theta)` over model-configuration distributions and the action

\[
\Sigma_{0:1}=\int_0^1\!\int q_s(\theta)\lVert v_s(\theta)\rVert^2\,d\theta\,ds.
\]

Its Epistemic Speed Limit is the endpoint lower bound

\[
\Sigma_{0:1}\ge W_2(q_0,q_1)^2,
\]

with `1/T` scaling for physical duration `T` under the stated reparameterization.[4] This is a geometric cost bound. It does not identify a useful target, show that a given optimizer can realize a Wasserstein geodesic, or demonstrate improved generalization or memory.[4]

### 3. History-dependent reachability

Part II v3 instead places parameters and update-relevant internal variables in an extended state `s_A=(theta_A,h_A)`. Around a reference trajectory, a future-input response operator and controllability Gramian determine which displacements are reachable and their minimum input energy; the task-conditioned cost minimizes over reachable endpoints satisfying a joint acquisition-retention target.[7]

This object answers a question Part I's endpoint distance does not: whether the **allowed future updates** can reach the desired endpoint from the current history within a specified horizon and metric. Its exploratory small-network pilot is negative for the tested one-step response proxy: a gradient-norm baseline correlates better with twenty-step improvement in all five reported seeds.[7]

## Comparability judgment

| Pair | Classification | Reason |
|---|---|---|
| Simplex ↔ Part I | mechanistically relevant | Both use distributions and geometry, but one is an inference-time belief over latent generators/states and the other is a training-time ensemble over parameters. |
| Simplex ↔ Part II | mechanistically relevant | Predictive sufficiency can motivate state construction, but Part II analyzes future update reachability, not hidden-source inference or representation decoding. |
| Part I ↔ Part II | partial/changed estimand | Same author/series and learning-history theme, but global endpoint transport action is not target-conditioned controllability from an extended state. They are not independent votes. |

## Tensions, corrections and nulls

Part I's sections on continual learning and irreversible commitment are conceptual. Part II v3 explicitly withdraws the earlier universal dissipation-to-forgetting inference and replaces it with target-, state-, horizon- and update-dependent reachability.[7] The safe joint reading is therefore not “entropy production causes forgetting,” but “define the state, target, allowed dynamics and cost before interpreting geometric distance.”

The Simplex result demonstrates held-out linear decodability and a predicted visual geometry, but no causal-use intervention. Its richer-than-next-token representation is compatible with full-future predictive state, yet does not prove that the same representation controls actions or persists across episodes.[1]

## Shared bounded proposition

Across these sources, geometry becomes scientifically meaningful only after its object and dynamics are fixed:

- predictive geometry describes distinctions among futures conditioned on context;
- transport geometry lower-bounds action between chosen ensemble endpoints;
- reachability geometry asks whether allowed updates can hit a chosen target from the present history.

The retrieved evidence pattern supports keeping these levels separate. It does not establish a common thermodynamic substrate or a consensus mechanism.

## Implications for 9D memory and action models

1. **State before spectrum.** A compact state should preserve future-relevant distinctions for the actual verifier. Global activation variance or a visually clean manifold is not enough.
2. **Predictive sufficiency is not adaptation.** A state sufficient for forecasting a fixed generator can still be useless for choosing a corrective action or changing a learner after failure.
3. **Endpoint distance is not realizability.** A finite or small distance does not prove the available update interface reaches the target; action- or update-conditioned reachability is the required bridge.
4. **Decodability is not causality.** Correct content must beat matched wrong, shuffled or off-task controls and improve the external endpoint before it counts as useful memory.
5. **No silent object identification.** Simplex `eta`, Part I `q(theta)`, Part II `s=(theta,h)`, Alpha-2 memory state and any VLA observation/history state remain different objects unless an explicit map and invariance test are supplied.

These are interpretation constraints only. No new experiment, architecture change, cloud spend or claim-bearing run is proposed or authorized here; the mandatory pre-experiment recall gate is therefore not invoked as an execution clearance.

## Boundary conditions

- The Simplex source is a research blog article, not a canonical paper record; no exact arXiv/DOI identity was found.
- Its transformer evidence is synthetic, single-family and incompletely uncertainty-reported.[1]
- Part I is theorem-level under idealized continuous transport assumptions and has no empirical validation.[4]
- Part II's exact result is linear/arbitrary-input control theory; nonlinear and constrained updates need additional validation, and its only reported pilot is exploratory.[7]
- Part I and Part II share an author and series lineage and are not independent evidence.
- No source tests a VLA, robot retry, Alpha-2/Mneme memory, `F_alpha`, or finite add/delete data value.

## Verdict

`retrieved-evidence-pattern`: preserve all three sources, but organize them as **predictive state**, **training transport**, and **adaptation reachability**. Their strongest joint contribution is a guardrail against conflating representational geometry with update geometry or behavioral control.

## Audit trail

- Corpus snapshot: [[Corpus Snapshot Receipt|`corpus-92b04db81c08890e2d3e26df`]].
- Curated exact-ID/title/URL collision search: Part II reused; Part I and Simplex absent.
- Source FTS: exact IDs `2601.17607` and `2602.07950`; exact title `nonergodic geometry`; broader `Epistemic Speed Limit`, `Wasserstein AND entropy production`, `belief geometry`, and `nonergodic`.
- Simplex original retrieved 2026-09-09 from the user-provided URL; HTML SHA-256 `0536dd592a1b9847cf18ab898a1542f8da5d6c07cc056acdc970e963105ab4fd`; byline, date, derivation, experiment and training-details sections reopened.
- Simplex identity audit: exact-title arXiv search returned zero entries; the top ten Crossref title results contained no exact normalized-title match.
- Part I original: [[attachments/papers/2601.17607v2.pdf]], SHA-256 `fbbd2107a6a3acb58748e57b932731e004e98afe415e7b265db1f074db17c00c`; official arXiv v2 and DataCite DOI checked.
- Part II original: [[attachments/papers/2602.07950v3.pdf]], SHA-256 `c851f4610d2fff338e5218a3df551e044b940ab0d0fd5a2abeeed0c28bf82096`; existing full-text note reused, including v3 withdrawals and negative pilot.
- Duplicate/independence decision: Part I and Part II are distinct series entries in one author/group lineage; the Simplex article is a separate group and changed estimand; none directly tests the target equivalence proposition.

## Sources

[1] https://simplex.pub/nonergodic-geometry — Nonergodic Geometry
[2] https://arxiv.org/pdf/2601.17607 — arXiv:2601.17607
[3] https://arxiv.org/abs/2602.07950 — arXiv:2602.07950
[4] https://arxiv.org/pdf/2601.17607v2 — A Thermodynamic Theory of Learning I v2 PDF
[5] https://arxiv.org/abs/2601.17607v2 — A Thermodynamic Theory of Learning I v2 metadata
[6] https://api.datacite.org/dois/10.48550/arxiv.2601.17607 — DataCite record for arXiv:2601.17607
[7] https://arxiv.org/pdf/2602.07950v3 — A Thermodynamic Theory of Learning Part II v3 PDF
