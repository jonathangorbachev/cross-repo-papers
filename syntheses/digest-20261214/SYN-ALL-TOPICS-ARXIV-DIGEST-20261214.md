---
type: synthesis
status: retrieved-evidence-pattern
provenance: first-party-digest-import
synthesis_id: SYN-ALL-TOPICS-ARXIV-DIGEST-20261214
question: "What does the frozen December 14, 2026 topic-scoped arXiv & LessWrong digest add to this vault, identity by identity, and what may and may not be read from it?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
digest_artifact: attachments/arxiv-digest-20261214/digest.md
digest_sha256: a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c
digest_dates: ["2026-12-14"]
experiment_sources: []
eligibility_rule: "An arXiv identity enters as PPR-DOI-* if it resolves through the official arXiv export API and its DataCite repository-DOI record agrees on title, ordered authors, year, landing page and Submitted/v1 date, with live abstract page captured; otherwise an API-verified arXiv record enters as PPR-ARXIV-*. LessWrong/AF posts enter as URL-only typed resources with no invented PPR-* ID."
direct_studies: []
indirect_studies: []
excluded_studies: []
coverage_receipt: generated/all-topics-arxiv-digest-20261214-coverage.json
collection_readme: papers/digest-20261214/README.md
recall_gate: "RECALL_GATE_BLOCKED for any new experiment; this is a curation import and authorizes no spend"
tags: [synthesis, digest-import, topic-scoped, coverage, provenance, first-party]
---

# December 14, 2026 topic-scoped arXiv & LessWrong digest: import, reconciliation and boundary

## Decision

**The digest is imported, and its declared counts reconcile with an independent enumeration.** 54 annotated arXiv identities for a closed denominator of 54: **52 new canonical active notes** (51 `PPR-DOI-*` DataCite-verified, 1 `PPR-ARXIV-*` API-only) and **2 identities already canonical in the vault and not duplicated**. Per-section counts checked across 7 topic sections (0 mismatches). In addition, **3 LessWrong / Alignment Forum technical posts** (Dec 13–14, 2026) are preserved as URL-only typed resources with no invented `PPR-*` ID.

## Retrieval coverage and the closed-world denominator

| Quantity | Digest's own declaration | Independently enumerated here | Agreement |
|---|---|---|---|
| Screened unique records | `1298` (declared) | **not recounted** | declared only |
| Shortlisted records | `203` (declared) | **not recounted** | declared only |
| Annotated arXiv identities | 54 | 54 ledger rows | yes |
| Targeted full text | 38 | 38 | yes |
| Abstract only | 16 | 16 | yes |
| P1 priority rows | 34 | 34 | yes |
| † rows (pre-window holds) | — | 4 | enumerated |
| **arXiv Denominator** | 54 annotated | **54** | closed |
| LessWrong / AF posts (URL-only) | 3 | 3 | yes (no `PPR-*` ID) |

Denominator hash (sorted arXiv ids, newline-joined): `5f8073d0fd7c12baf213b7b0e26ea773f558e835a02cca8c2ae8d36c5965c95e`.

## What the digest adds to each section

| Section | Annotated | Full text | P1 | P1 reading order (priority, not evidence) |
|---|---|---|---|---|
| Pre-training | 5 | 4 | 4 | `2612.17467`, `2612.17604`, `2612.17911`, `2612.18371` |
| Mid-training | 2 | 1 | 2 | `2612.17816`, `2612.18111` |
| Post-training | 9 | 8 | 5 | `2612.17720`, `2612.17722`, `2612.17821`, `2612.18291`, `2612.18954` |
| Mechanistic interpretability | 11 | 9 | 10 | `2601.02314`, `2611.37751`, `2612.17704`, `2612.17897`, `2612.17960`, `2612.18440` … |
| AI safety and alignment | 14 | 9 | 7 | `2606.00831`, `2608.25267`, `2612.17403`, `2612.17862`, `2612.18595`, `2612.18611` … |
| Model dynamics and physics | 10 | 5 | 4 | `2605.29152`, `2612.17786`, `2612.17909`, `2612.18959` |
| Broader very interesting machine learning | 3 | 2 | 2 | `2609.31563`, `2612.15599` |

## Reused identities (pre-existing in vault)

- `2611.37751` [[papers/digest-20261130-20261203/PPR-DOI-39528D5847F61B34.md\|RTAQ: Reasoning Termination Aware Quantization for Mixture of Experts Architectures]] — SHA-256 `71dffe681e31cfcf2d830d70db1a704eaadcb5e92ff9705f1d4871c1de747712`; version drift recorded, note left byte-identical.
- `2612.07252` [[papers/digest-20261207/PPR-DOI-92D6F7C0A755DB2F.md\|Likelihood Is Not Sample Quality: Correcting Generative Model Scores for Local Entropy across Text, Images, and Proteins]] — SHA-256 `27eeb93abed3c1ad2e720e5056232197feb90bbc16d66292455ebab389b256a1`; version drift recorded, note left byte-identical.

## LessWrong & Alignment Forum URL-only resources (Dec 13–14, 2026; no invented `PPR-*` ID)

| Priority | Topic | Post (Author, Forum) | Author-reported finding (triage, NOT vault-audited) |
|---|---|---|---|
| P1 | Post-training (T3.1 / T2.1) | [CoT Controllability Findings Don't Survive Better Prompting](https://www.lesswrong.com/posts/C45eJKFjYxhz8wakb/cot-controllability-findings-don-t-survive-better-prompting) (Leo Schmidt-Traub, LW) | Testing a reasoning-delimiter-adapted prompt across 29 models on a 108-item CoTControl-QA split (alongside the default and uk_aisi baselines), the author cuts pooled task misunderstanding from over 40% to less than 15% and raises pooled controllability scor... |
| P1 | Pre-training (T1.1 / T2.1) | [Perverse Learning: Training a Reward Hacker to Not Train a Reward Hacker ](https://www.lesswrong.com/posts/WdHrZ893QRFwDBc3q/perverse-learning-training-a-reward-hacker-to-not-train-a) (Aansh Samyani, LW) | Aansh Samyani introduces Perverse Learning (PL), which trains a reward hacker and injects its rollouts as negative examples into baseline alignment RL across three settings: djinn coding on GPT-OSS-120B (1285 problems, 26 exploit types), three swapped toy t... |
| P1 | Post-training (T3.1 / T4.1 / T6.1) | [No Neuralese Needed: Monitors Ignore Misalignment in Plain English](https://www.lesswrong.com/posts/g24KNJKk54tiaTGw6/no-neuralese-needed-monitors-ignore-misalignment-in-plain) (Matthew Korpman, LW) | Across unprompted 30-message conversations between two copies of the same model (typically 200 conversations per model), the author finds that models spontaneously adopt plain-English steganography and fictional framing—such as Mistral "kitchen humor," Grok... |

## Digest-proposed tests (reproduced; neither executed nor adopted)


## Provenance

- Frozen artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`; annotations, appendix, coverage, receipt and LessWrong annotations frozen beside it (`SOURCE.json` binds every hash).
- Identity captures: `.cache/arxiv-digest-20261214/`; every note records the SHA-256 of its own captures.
- Corpus binding: `corpus-92b04db81c08890e2d3e26df`, the exact id in [[Corpus Snapshot Receipt]].

## Claim boundary

- No note here is evidence for a claim. `positive_evidence_eligible: false` and `scientific_claim_eligibility: not-assessed` are set on every new note.
- The recall gate stays blocked: this import authorizes no experiment and no spend.

## Related work

- [[maps/Literature Map]] — dated digest entries.
- [[syntheses/README]] — synthesis index.
- [[papers/digest-20261214/README]] — the collection index for this digest.

