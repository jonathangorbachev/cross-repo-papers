---
type: program
program: memory
provenance: mixed
tags: [program, memory, mneme, alpha-2, vla]
---

# Memory Program

## Failure timing, grounding, and recovery literature

[[PPR-DOI-A12D7FBD768C2DF9|FolDeX]] adds a real-robot recovery-data and transfer benchmark. Its positive recovery-augmentation result trains a policy on additional intervention experience; it does not validate durable external-memory reads with a frozen actor. Keep the public data lead separate from proof of target-domain action compatibility, and preserve its paper-versus-public scoring discrepancies before interpreting FoldScore.

The current companion is [[SYN-ROBOT-MEMORY-FIVE-PAPER-GUIDE-20260909|Five-paper guide for the frozen-π0.5 full-memory experiment]]. It adds [[PPR-DOI-C98F39CF73868FD2|MEMOBench]] for storage/update/compression-dependent behavior and [[PPR-DOI-5186AF2D0A26749C|Thermodynamic Learning Part II, v3]] for finite-budget, target-specific accessibility. It preserves the existing frozen-actor contract and distinguishes literature-guided interpretation from an experiment change.

[[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907|Verdict for the current π0.5 full-memory loop]] distinguishes failed intervals from terminal labels, task-relevant geometry from invariance, and saved-state recovery from durable cross-attempt learning. It curates [[PPR-DOI-276FDE459BEBE39C|FailureSpot]], [[PPR-DOI-374B3B97ACD4E46B|What Matters, When?]], and [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]] without changing the canonical-memory assignment or authorizing a new run. Its source cut and precise post-index addenda are recorded separately from the older counts below.

## Demonstration-conditioned action learning

[[PPR-DOI-A7A51EAFEBD87557|RoboReel]] supplies a useful contrast to our memory-to-action interfaces: its video-prefix π0.5 trains both VLM and action experts jointly with a demonstration encoder. That is not the same as a frozen actor consuming a prefix-reconstruction adapter, nor learned-v2's consequence-scored candidate selection. Keep its keyframe and precision findings as bounded interpretation tools, not a validated memory repair or permission to change the active experiment. Code and data are labelled Soon on the official project page.

## Decision

Use three layers rather than choosing one directory as “the memory repo”:

1. `/Users/jonathangorbachev/Documents/9d-memory` — canonical minimal Engram/Alpha-2 core: equations, implementation map, tests, controlled XLand/Craftax reports.
2. `/Users/jonathangorbachev/dev/9d-memory` — broad action-memory experiment tree: Pi0.5, LIBERO, EventVLA, corrective failure slots, and retry interventions.
3. `/Users/jonathangorbachev/Documents/9d-memory-full` — integration/archive and alias source only while most of its relevant files remain offline placeholders.

`9d-spectral-research` is a fourth, separate first-party lineage for spectral memory and historical paper packages; it should be linked, not folded into the canonical memory core.

Evidence cut for measured counts: [[Corpus Snapshot Receipt|`corpus-7ca780b83ff718e813410163`]].

## Source roles

| Source | Role |
|---|---|
| [[sources/repositories/9d-memory-theory\|canonical-core source card]] | Minimal Engram primitive, address/value/operator theory, equation-to-code map, tests, XLand/Craftax audits |
| [[sources/repositories/9d-memory-dev\|action-experiment source card]] | Pi0.5/LIBERO and action-model experiments, receipts, retries, textual and visual memory interfaces |
| [[sources/repositories/9d-memory-full\|full archive source card]] | Broad historical integration tree; high alias value, low current content availability |
| [[sources/repositories/9d-spectral-research\|spectral source card]] | Spectral-memory theory, JEPA/VLA experiments, and first-party spectral papers |

## Canonical reading path

1. Core statement and equations: [Documents/9d-memory/README.md](file:///Users/jonathangorbachev/Documents/9d-memory/README.md)
2. Theory index and current module map: [docs/theory/README.md](file:///Users/jonathangorbachev/Documents/9d-memory/docs/theory/README.md)
3. Engram derivation: [docs/theory/engram/engram.tex](file:///Users/jonathangorbachev/Documents/9d-memory/docs/theory/engram/engram.tex)
4. Memory-conditioned operator theory: [docs/theory/K_M/K_M.tex](file:///Users/jonathangorbachev/Documents/9d-memory/docs/theory/K_M/K_M.tex)
5. Action-memory experiment overview: [dev/9d-memory/README.md](file:///Users/jonathangorbachev/dev/9d-memory/README.md)
6. Spectral memory lineage: [[Spectral Research Program]]

## Measured coverage

- Canonical core: 576 selected records; 225 retrieval representatives; 195 offline/sparse placeholders; 1 readable body excluded by the 2 MB limit.
- Action experiments: 3,242 selected records; 361 retrieval representatives; no offline placeholders; 9 readable bodies excluded by the 2 MB limit.
- Full integration/archive: 3,088 selected records; 30 retrieval representatives; 718 offline/sparse placeholders; 6 readable bodies excluded by the 2 MB limit.
- Action experiments and full archive shared 62 exact duplicate groups; action experiments and reasoning shared 39.

The full archive should therefore contribute paths and lineage metadata, not be the default retrieval authority.

## Scientific object vocabulary

Keep these objects distinct:

- Engram fast state and local predictive-error write;
- history/decision/statistical address formation;
- memory-conditioned transition/value/future-effect operators;
- spectral slot capacity and interference diagnostics;
- FACT-style external failure label/history/latest-failure retry memory;
- critic, planner, or parameter-update systems.

A frozen policy plus external consequence memory is not automatically a critic. Likewise, a state perturbation that changes activations is not useful memory unless correct content beats matched wrong/shuffled controls and improves behavior.

## Claim boundary

The action-experiment README is a first-party synthesis, not an external paper and not sufficient alone to bank every number it reports. For each experiment note, bind:

- protocol and source revision;
- exact result artifact and hashes;
- matched controls;
- same-prestate or replay identity;
- execution status and any audit addenda;
- the narrowest allowed claim.

For FACT/failure-memory work, preserve the actual architecture: frozen FACT plus memory; failure → external label → history/latest-failure state → reset/reload → matched retry. Do not rewrite this as an online critic or 200-step parameter update. One successful retry is not closure.

## External-literature anchors

- [action-model-citations.md](file:///Users/jonathangorbachev/dev/9d-memory/action-model-citations.md)
- [general/role-of-mem.bib](file:///Users/jonathangorbachev/dev/9d-memory/general/role-of-mem.bib)
- neuroscience/computational literature under [foundational research](file:///Users/jonathangorbachev/Documents/9d-foundational-research/research)

These sources seed paper notes; first-party cross-reference reports remain synthesis notes.

## Curated geometry cross-reference

[[SYN-NONERGODIC-BELIEF-AND-LEARNING-GEOMETRIES-20260909|Nonergodic belief geometry, irreversible learning transport, and history-dependent reachability]] separates three external objects that are easy to conflate: an inference-time predictive belief, a training-time distribution over parameters, and a current extended learner state with target-conditioned future-input reachability. None is automatically an Engram state, `K_M`, Alpha-2 memory, FACT retry memory, or evidence of behavioral benefit.

## Limits

- The two memory Documents roots contain 913 offline/sparse selected files in this snapshot (195 canonical-core plus 718 full-archive); none were force-downloaded. The corpus-wide total is 918 after adding five foundational-research placeholders.
- Several branches were tracked-dirty or had Git status timeouts.
- Old and broad archives can contain prose that postdates or contradicts canonical-core theory.
- First-party cross-reference documents do not count as independent literature evidence.

## Next curation unit

Create a theory object note for Engram/Alpha-2, an experiment-family note for corrective failure memory, and paper notes for the external memory literature. Link individual runs beneath those entities rather than making one note per raw telemetry file.
