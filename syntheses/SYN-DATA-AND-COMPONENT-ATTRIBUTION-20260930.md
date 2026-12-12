---
type: synthesis
synthesis_id: SYN-DATA-AND-COMPONENT-ATTRIBUTION-20260930
status: retrieved-evidence-pattern
provenance: mixed
question: "What do two nominated attribution papers establish about 9D's distinction between useful training data, internal changes, and downstream behavior?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
experiment_sources: ["/Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/pdf_triad/PROTOCOL_BRIEF.md", "/Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/pdf_triad/results_brief/BRIEF_REPORT_RECONCILED.md"]
eligibility_rule: "A direct replication must match learner, data intervention, budget, comparator and endpoint; otherwise classify as partial or mechanistic."
direct_studies: []
indirect_studies: ["PPR-DOI-039CB18BAFC29D89", "PPR-DOI-1861A27CF4007993"]
excluded_studies: []
coverage_receipt: generated/attribution-pair-20260930-coverage.json
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; curation only"
---

# Data attribution and component attribution: two different links in the 9D question

## Decision

[[PPR-DOI-039CB18BAFC29D89|The Unequal Influence of Bad Advice]] is close external evidence for **model-conditioned, outcome-tested data selection**. [[PPR-DOI-1861A27CF4007993|Matryoshka attribution]] is a **mechanistic complement**: it localizes behavior to internal components or checkpoint differences. Neither independently validates our herding implementation, exact per-example value, spectral-memory theory, or robot outcomes.

The useful conceptual map is:

    training-data subset → finite training update → internal changes → evaluated behavior
           first paper                              MAttr
    our herding study: selected subset → trained model → loss / task accuracy

This is an inference about how the studies relate, not a demonstrated end-to-end causal chain linking the same examples, parameter updates and behaviors across all three studies.

## Frozen comparison question

For Qwen2.5-0.5B with rank-16 LoRA and Adam, selecting 3,200 unique examples from a fixed 32,000-row Tulu-3 pool for 200 updates: does two-round target-gradient herding outperform one-shot selection, and does lower response-token NLL imply better task behavior? Comparators include random, composition/token-matched, random-second-block and same-set shuffled arms. Targets are GSM8K, Spider, DS-1000, HumanEvalPack and reused MBPP evidence. No safety or internal-circuit endpoint was part of this contract.[F1]

A separate first-party theory question asks for signed candidate-level effects under a fully specified finite update. It explicitly distinguishes selected-set utility, infinitesimal influence, deletion, addition, internal structure and customer utility. This is a specification, not an established product.[F3]

## Method identity: the shared word “attribution” is not enough

| Dimension | Bad Advice | MAttr | Our herding study |
|---|---|---|---|
| Intervened object | training subsets | model components / checkpoint delta | training subsets and reselection schedule |
| Learner | mainly OLMo3-7B-SFT, rank32 rsLoRA | frozen model plus learned attribution scores; multiple model/task settings | Qwen2.5-0.5B, rank16 LoRA |
| Query/score | behavior-contrast gradients; EK-FAC or cosine | intervention loss over nested masks | response-loss LoRA-B sketches and target-gradient herding |
| Budget | mainly one epoch; constant-step appendix control | circuit/parameter mask budget and score-training budget | fixed 200 learner updates, 3,200 distinct examples |
| Endpoint | judge-scored misalignment | intervention faithfulness/compactness and selected behavior cases | token NLL; GSM8K exact match; MBPP execution |
| What it can support here | partially comparable selection evidence | mechanistic relevance | bounded first-party training outcome |

Matching Qwen2.5-0.5B in MIB does not match the herding intervention or estimand. Bad Advice's final-checkpoint attribution does not test our intermediate-checkpoint refresh rule.

## Relationship 1: data quality is not model-conditioned utility

Bad Advice tests rankings through retraining rather than declaring a score causal by construction. Its model-transfer limits are consistent with our specification that data value is conditional on the learner and evaluator.[P1,F3] However, neither its subset results nor our winning selected sets establish that every selected example is individually beneficial. A harmfulness classifier, gradient proxy and exact finite-update effect remain different objects.

## Relationship 2: an outcome improvement does not identify its mechanism

MAttr asks which internal interventions preserve or alter an output. Its Appendix J is particularly pertinent: recovery of on-target behavior and off-target generalization can separate, but not uniformly across models/tasks.[P2] That makes it relevant to interpreting a training change, not a substitute for running the training comparison.

Our completed study already makes the loss/behavior distinction concrete: R2 lowers dev NLL against one-shot on all five paired seeds for each of the four new targets, but behavioral conclusions differ. GSM8K exact match is about 43.4% for R2 versus 39.9% for random; reused MBPP pass@1 is about 27.5% for R2 versus 29.4% for random. The report's paired confidence intervals exclude zero in opposite directions.[F2 §§1,5] These are different tasks and estimators, not a contradiction between papers. They rule out treating lower NLL as automatically better behavior in our own report.

## Relationship 3: useful structure is intervention- and task-relative

MAttr's nested component sets and task-dependent transfer fit a restricted question about which structure matters to a specified readout. They do not demonstrate 9D procedural memory, persistent writes, K_M consequence prediction, or a shared spectral representation. A learned mask is not itself a memory system. This distinction is conceptual, not a new empirical finding about those programs.

The existing [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923|C2C synthesis]] is an adjacent literature entry point, not revalidated live evidence here: its original `c2c_causal_audit` directory was absent at the recorded path during this curation. No numeric C2C finding or current run status is promoted from that note.

## Contradictions, limitations and open boundary

- Neither nominated paper is a matched replication or contradiction of our R2/R4 comparison.
- Bad Advice changes training data; MAttr changes internal components. The two interventions cannot be substituted for one another.
- MAttr's on/off-target separation is not universal. Bad Advice does not explain individual-example interactions.
- Our MBPP R4 has no completed endpoints and target-only has four of five seeds; six infeasibilities remain failures. These papers do not repair that missing evidence.[F2 §§Failures,6]
- No claim here that either new method would outperform the completed 9D baselines.

The unresolved connection is whether the particular examples favored by our selector produce identifiable internal changes that explain its task-level gains and losses. These papers supply relevant methods and boundaries, not an answer. **No experiment is proposed or authorized by this curation.** A new experiment would require the full prior-work/session/live-state recall gate; that gate has not been completed here.

## Retrieval coverage and chronology

External denominator: exactly the two user-supplied IDs; two verified v1 studies, no canonical-note collisions, two new DOI-based notes. arXiv histories and DataCite records agree on titles, author order, year and landing page; repository DOI does not confer peer review. Main methods/results and selected appendix material were read, not every page of both appendices.

The source index is `corpus-92b04db81c08890e2d3e26df` (September 4). The older identifier ledger is `candidates-298a42f2471c81b1d2456951`, tied to `corpus-7ca780b83ff718e813410163`, not the current source cut. Neither index is evidence of absence for September 22–30 artifacts. Current herding originals were reopened directly and captured with hashes. This interpretation was written **after** the September 29 protocol and September 30 outcomes, not preregistered with them.

Curated exact-ID/title searches preceded FTS. Saved queries are `fts-0.json` through `fts-3.json` in the attachment directory: exact IDs; gradient-selection/target-gradient-herding; finite-update AND influence; causal AND attribution. Broad retrieval is bounded and not an exhaustive source denominator. No consensus claim or new-experiment recall clearance follows from it.

## Source audit trail

[P1] [[PPR-DOI-039CB18BAFC29D89]], especially §3, Figures 1/5 and §5; bounded claim [[CLM-DOI-039CB18BAFC29D89-CAREER-FILTERING]].

[P2] [[PPR-DOI-1861A27CF4007993]], Algorithms 1/2, §4, Appendix J pp. 53–54; bounded claim [[CLM-DOI-1861A27CF4007993-MIB-PUBLIC-CPR]].

[F1] Original `/Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/pdf_triad/PROTOCOL_BRIEF.md`; SHA-256 `4a2d70052dd3e08f8e5ad437bbfac6938a6cf418e2f41f51b7e1bf544fbeaea5`; lines 9–17, 38–58. Captured at `attachments/attribution-pair-20260930/first-party/PROTOCOL_BRIEF.md`.

[F2] Original `/Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/pdf_triad/results_brief/BRIEF_REPORT_RECONCILED.md`; SHA-256 `ce20ecdca84fe915c1840689762c42a01b7f898bdf6b1a1ad487dc8e151fefa0`; lines 24–31, 45–58, 164–219. Captured at `attachments/attribution-pair-20260930/first-party/BRIEF_REPORT_RECONCILED.md`. Report readback, not a new raw-artifact audit or training replay.

[F3] Original `/Users/jonathangorbachev/dev/9d-learnability-jonat/research/long_term/policy-embodiment-capability-and-finite-data-value.md`; SHA-256 `20b494e813977c891fcafbd92b2c1a1be129b6d98c81336a9040547fa97f0da5`; lines 5–28, 81–183. Captured under the same `first-party/` directory. Specification/theory only.

Full requested-ID dispositions, source hashes, retrieval bounds and verification outcomes: `generated/attribution-pair-20260930-coverage.json`. First-party and external sources remain separate. No source repository was edited.
