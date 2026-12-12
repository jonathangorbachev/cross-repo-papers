# Claims

Atomic, source-addressable findings. External-literature and first-party claims use different templates because their provenance and consensus eligibility differ.

## Create a claim

1. Allocate the ID and filename with [[Note Creation and ID Rules]].
2. Use [[External Claim Template]] for a verified external paper finding.
3. Use [[First-Party Claim Template]] for an experiment, blocked preflight, audit, null, or bounded negative.
4. Bind the source-file SHA-256 and exact line range, JSON pointer, table, or figure.
5. Link the claim below and from its paper/experiment and relevant map.

## Seeded first-party claims

- [[CLM-LRN-BIF-SUBEPI-NOT-QUALIFIED]]
- [[CLM-LRN-ROBOTWIN-NONINSTANTIABLE]]
- [[CLM-LRN-CLOSED-LOOP-NOT-INTERPRETABLE]]

All three have `consensus_eligible: false`; they organize internal evidence and must not satisfy external-literature consensus counts.

## External audited claims

- [[CLM-DOI-A12D7FBD768C2DF9-RECOVERY-AUGMENTED-FOLDING|FolDeX recovery-augmented folding]] — reported average π0 RTC success 80.75% → 95.00%, with heterogeneous garment effects; policy training plus additional recovery data, not per-example valuation or frozen-actor memory causality.
- [[CLM-DOI-A7A51EAFEBD87557-ED-KEYFRAME-TABLE-ADVANTAGE|RoboReel ED keyframe versus uniform table comparison]] — eight higher, one equal and one lower reported task means; paper prose says seven of ten. Fine-tuned actor and evaluation-run uncertainty, not frozen-actor memory recovery.
- [[CLM-DOI-AF47243091F179D8-ESL-WASSERSTEIN-BOUND|Epistemic Speed Limit Wasserstein bound]] — exact theorem for finite-horizon ensemble transport under the paper's assumptions; not an empirical learning, memory, or generalization effect.
- [[CLM-DOI-C98F39CF73868FD2-ALIGNMENT-SR-REPLAN5|MEMOBench contrastive alignment at replan 5]] — actor-fine-tuned macro-SR comparison, not frozen-actor cross-attempt recovery.
- [[CLM-DOI-5186AF2D0A26749C-PILOT-GRADIENT-BEATS-RESPONSE|Thermodynamic Learning v3 negative pilot]] — gradient baseline exceeds the tested response proxy's twenty-step correlation in every reported seed; not a test of the full Gramian theorem.

- [[CLM-DOI-276FDE459BEBE39C-PI0-UNSEEN-TIMESTAMP-AUROC|FailureSpot-MLP versus SAFE-MLP unseen-task timestamp AUROC for π0]] — detector result, not recovery.
- [[CLM-DOI-374B3B97ACD4E46B-ACT-T2-MIXED-DISTRACTORS|ACT-Modified versus standard ACT under randomized-receptacle mixed distractors]] — package comparison with additional target information.
- [[CLM-DOI-374B3B97ACD4E46B-PI05-EXPECTED-CUE-RESTORATION|Restoring a prompt-trained π0.5 checkpoint's expected RGB cue]] — small case study, not generic memory transfer.
- [[CLM-DOI-CFEDB286429FF8CF-INITIAL-FRAME-RECOVERY|Initial-frame temporal context and OpenVLA-OFT recovery]] — short-history comparison, not persistent learning.

- [[CLM-ARXIV-2505.21692-task-conditioned-sufficient-span|Task-conditioned span characterizes sufficient decision data in the paper’s linear setting]] — exact theorem under bounded-LP/open-convex-uncertainty assumptions; indirect architectural evidence only for learned curricula.
- [[CLM-ARXIV-2511.21056-dynamic-online-safety-loss|Dynamic online BDS+BMO lowered all four reported safety-task losses relative to offline BDS]] — four-run Llama-3-8B result; indirect controller evidence, not held-partner or matched-compute product validation.
- [[CLM-ARXIV-2605.30651-lark-beats-listed-selectors|LARK exceeded the strongest listed selector in all six student-by-budget settings]] — three-student reasoning-distillation result; one fixed SFT seed with decoding-seed uncertainty only.


## Attribution pair — 2026-09-30

- [[CLM-DOI-039CB18BAFC29D89-CAREER-FILTERING]] — career-advice subset-removal result, not individual finite-update calibration.
- [[CLM-DOI-1861A27CF4007993-MIB-PUBLIC-CPR]] — public MIB CPR, kept separate from the secret leaderboard and from task accuracy.

## Training-data attribution tooling — 2026-10-04

- [[CLM-DOI-456155BAA051BD30-GPT2-WIKITEXT-LDS-ORDER]] — on GPT-2/WikiText, MAGIC predicts leave-out retraining (LDS 0.983) far better than SOURCE, EK-FAC and TrackStar; an attribution-accuracy ranking, not a selection-gain result.
