# Re-emergence / surrogate-loss sweep (2026-11-10)

13 canonical notes, one per verified arXiv identity. 11 were added at the user's request after a 7-agent literature
sweep on whether interpretability-captured structures (manifolds, circuits, features, decomposition components) that
carry misalignment or reward hacking re-emerge after ablation, and whether the policy-gradient surrogate loss is the cause.
Every note is **metadata-level**: identity verified from arXiv API + DataCite bytes in
`.cache/sweep-reemergence-20261110/` (`SHA256SUMS`); the triage cells are agent summaries, not audited extractions.
Two more (2505.11581 FER, 2611.11862 UFO) were added on 2026-11-11 at the user's request; their triage is
abstract-level, written in that session, not by a sweep agent.

Synthesis and full agent reports live in the first-party repo: [AQ user note](file:///Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/fixlist_20261031/AQ/USER_NOTE_20261111.md)
(§4d synthesis, §5 sources) and its `lit_sweep_20261111/` folder.

## Notes

| Note | arXiv | Stance |
|---|---|---|
| [[PPR-DOI-A0E26BFC6387E263\|Large Language Models Relearn Removed Concepts]] | 2401.01814 | RE (relocation) |
| [[PPR-DOI-888BC1981C311677\|Do Unlearning Methods Remove Information from Language Model Weights?]] | 2410.08827 | RE (hidden, not removed; no RL) |
| [[PPR-DOI-710EA3A6197BF08B\|Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis]] | 2505.11581 | CAUSE IN GRADIENT DESCENT ON ANY LOSS (position paper) |
| [[PPR-DOI-93DE151950C999C0\|Distillation Robustifies Unlearning]] | 2506.06278 | PREVENT INHERITANCE |
| [[PPR-DOI-5E814F8A30CCAA3B\|Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs]] | 2508.06601 | PREVENT FORMATION (counter to post-hoc fixes) |
| [[PPR-DOI-02C85B4F490A6D0C\|Output Supervision Can Obfuscate the Chain of Thought]] | 2511.11584 | NARROW (a'): ESTIMATOR CREDIT ASSIGNMENT |
| [[PPR-DOI-F8A2AB4E0199E9AE\|BLOCK-EM: Preventing Emergent Misalignment via Latent Blocking]] | 2602.00767 | RE (direct capture-block-regrow) |
| [[PPR-DOI-D915004DFB778F98\|The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes]] | 2602.15515 | SENSOR-IN-LOSS (gradient path) |
| [[PPR-DOI-30F2575D03F21444\|Overtrained, Not Misaligned]] | 2605.12199 | FRAGILITY / competing explanation |
| [[PPR-DOI-41276CD24621645C\|Correctness vs Efficiency: Behavior Control with Weight-Space Extrapolation in Code RL]] | 2605.28751 | POINTS TO PROXY (b) / POST-HOC EDIT |
| [[PPR-DOI-5BE0D25E9AC15498\|Emergent Misalignment Recruits a Pre-existing Persona Subspace]] | 2607.21356 | STRUCTURE PRE-EXISTS / METHOD |
| [[PPR-DOI-E8F14982D4499102\|Gradient Routing Localizes and Removes Unintended Behaviors in RL]] | 2610.17062 | OUT-OF-LOSS LOCALISATION |
| [[PPR-DOI-23F7F2BE3BFB3F1F\|Are UFOs Real? Introducing Unified Factored Organizers]] | 2611.11862 | CAUSE IN GRADIENT DESCENT ON ANY LOSS / LEARNED LOSS OVER REPRESENTATIONS |

## Non-paper source (no canonical ID under [[Note Creation and ID Rules]])

The ID rules define paper IDs only for verified DOI or arXiv identities. This source has neither (arXiv title search
on 2026-11-10 returned no record), so it is listed here rather than given a note:

- Azarbal, Gillioz, Turner, "Training a Reward Hacker Despite Perfect Labels", LessWrong, 2025-08-14.
  https://www.lesswrong.com/posts/dbYEoG7jNZbeWX39o/training-a-reward-hacker-despite-perfect-labels
  As quoted by the sweep's blogs agent: "Perfectly labeled outcomes in training can still boost reward hacking
  tendencies in generalization." The setup "simulates RL algorithms like expert-iteration" (SFT on filtered
  self-generated completions). Stance: narrow (a'), credit assignment over reasoning, not reward misspecification.
