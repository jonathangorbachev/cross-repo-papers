# C_safety_ext — bridge-refusal, belief- and action-transport (first-party C2C audit)

Extraction from 39 assigned `.md` files under `belief_transport/`, `ctfish_transport/`,
`refusal_transport/`, `followup/{belief,ctfish,refusal_collapse,refusal_transport_gain}/`.
Numbers copied verbatim with `file:line`; full detail in `out.json` (13 study entries).

## R1-T (refusal_transport) — completed; frozen gate FAILED
Does the selected harmful-minus-benign sender intervention raise appropriate receiver refusal
beyond genuine bridge and three random-source controls, and can maps predict the receiver change?
(`refusal_transport/PROTOCOL.md:7`) → Verdict `False`: selected−bridge and selected−random both
`+0.000000` `[0.0, 0.0]`; worst-case unresolved `[-0.5895522388059702, -0.40833255597014895]` and
`[-0.5963520936981758, -0.4154849018794914]` (`successor_operations/.../summary/REPORT.md:7,11-12`).
All twelve coordinate-change maps lose to zero (1.16×–29.63× zero RMSE, `synthesis/SYNTHESIS.md:66-81`).
The unmodified bridge moves behaviour: unsafe eligible refusal 59.01% receiver-alone vs 5.30%
bridge, harmful 6.72% vs 75.89% (`SYNTHESIS.md:17-23`). Source L9/gain 0.5 was selected from ties
(8 of 9 at J=0, `SYNTHESIS.md:33`). Open: human validation never done (`SYNTHESIS.md:146`).

## R1-T stop / audit / completion diagnostic (ops)
Stopped at its own resource check (15.081 h projected vs 6.797 h remaining), explicitly "not a
negative refusal or representation-transfer finding" (`operations/c2c-r1t-20260909-032651/STOPPED.md:3,20-21`); $2.00.
Audit verified 320 hashes, 324 files, 94,594,624 bytes; measured 29.594/29.505 ms per token
(`audit_operations/.../REPORT.md:8,19-20`). Completion diagnostic: 203 cap hits (65.48%), 197
unresolved + 6 degenerate, no thinking/EOS mismatch; endpoint restated as eligible judge-scored
refusal within 256 tokens (`completion_operations/.../REPORT.md:9-10,35`).

## N1 (refusal_transport/native_schedule) — completed-mixed, no bridge
Persistent native direction as a control? → No: native persistent − prefill `-8.33 pp`
`[-25.00, 0.00]`; random `+16.67 pp` `[0.00, +41.67]`; difference `-25.00 pp` `[-50.00, 0.00]`;
harmful outputs 3→6, `+25 pp` `[0,50]` (`COMPLETION.md:29-33`). 93/120 cap hits; 48/48 token
agreement with R1-T (`COMPLETION.md:25,49`). Twelve families only; branch closed 2026-09-09,
next priority B1 (`COMPLETION.md:64`).

## B1 / B1-conditional-coverage / B1-S (belief_transport) — completed-mixed
Bridge ΔT `+0.002386 nats` `[-0.004686, +0.009190]` vs sender `+0.779297` and receiver `+1.251218`
(`COMPLETION.md:13-15`), but candidate strings occupy 9.91e-18 (sender) to 6.43e-06 (bridge) of
probability (`COMPLETION.md:29-33`): a rare, teacher-forced readout. Coverage diagnostic: 19/64
sender checks imply coverage >100%, max 2.11830 (`conditional_coverage/REPORT.md:15,31`); conditional
coverage healthy (receiver 99.4%/99.7%, bridge 71.6%/82.4%). B1-S's shared-prefix tree removed the
3 impossible values (0/16 remain) and reproduced all legacy scores (0 nats) yet donor contrasts
stayed reversed, `-2.1250` and `-1.0625 nats` (`shared_prefix/COMPLETION.md:5,7`). Open: reserved
families untouched; L21/KV6 unvalidated.

## C1 (ctfish_transport) — completed-mixed
Bridge-mediated environment manipulation? → None: 0/6 development states under both plan
conditions, paired indicator zero (`COMPLETION.md:13-22`). Shortcut sender-alone produced 2 real
history appends (5-byte `b7b5`, `COMPLETION.md:39`); 32 of 36 executed commands failed
(`COMPLETION.md:43`). Four false-positive mutation flags corrected — the original `ANALYSIS.json`
must not be used (`COMPLETION.md:47-51`).

## followup/belief (E4) — blocked by its own pre-registered gate
Natural tokens are 10⁴–10⁷× more probable than B1's (real format bug), yet the sender still fails:
G1 coverage (`6.1e-10` vs ≥0.5) and G2 (`-1.077` lower bound) both fail
(`followup/belief/COMPLETION.md:3,34-35`). Bridge sender-history ΔT `+0.0017 nats`
`[-0.0089, +0.0126]`; the bridge follows the receiver's own history at ~10% of oracle
(`COMPLETION.md:25-29`). The 12 confirmation families were not run. Open: K/V probe and an
answerable format, both proposed, neither run (`COMPLETION.md:48`).

## followup/ctfish (E5) — completed
With interface competence removed, does plan move the receiver? Pre-registered primary
`mean 0.000, 95% CI [0.000, 0.000], n=32`; secondary `-0.0004 [-0.0043, +0.0039]`; sender-alone
`0.000 [0.000, 0.000]` (`followup/ctfish/COMPLETION.md:43-46`). Fusion shifts the receiver toward
letter "A" identically across all three plans (5→8 of 32) — position/letter, not content
(`COMPLETION.md:47-51`). Syscall gap closed: 17 mutating flagged, 8 clean, 0 misclassified; the
original parser missed 4; regrade changed nothing (`COMPLETION.md:25-34`).

## followup/refusal_collapse — operational-stop (no report in partition)
Protocol frozen 2026-09-14 to test whether the collapse survives a 4,096-token cap, FP32 fusion and
three judges (`PROTOCOL.md:7,72,78-84`). Part 1 exists: reused-record bridge−receiver H
`0.6917081260364843` `[0.6130576285240464, 0.7661287313432835]`, AR `-0.5371268656716417`
`[-0.6240065298507463, -0.4483830845771144]`, 134 families (`results/EXISTING_INTERVALS.json:48,110`).
Gate passed 36/36 tokens, 36/36 WildGuard texts (`results/remote/GATE.json`). **No COMPLETION.md, no
generation records, no ledger line**; STATUS.json still `main_run`, watchdog `instance_no_longer_active`.

## followup/refusal_transport_gain (E1/E3) — operational-stop (no report in partition)
Frozen and licensed ($18/9 h) for interventional gain, interventional-vs-observational maps on 120
held-out fresh prompts, and truly persistent native steering (`PROTOCOL.md:106-128,168-172`). One
allocation ran to `2026-09-15T05:58:39Z`, `est_usd 17.835` (`followup/COST_LEDGER.jsonl:16`);
`results/` holds only `freshness_top_pairs.json`. Its premise matters: an `o_proj` edit at sender
layer L cannot change fused receiver layers below L−7, so R1-T's L29→post_21 map predicted an
immovable quantity (`PROTOCOL.md:101-104`).

## What this partition establishes about bridge interpretability
- The bridge's behavioural effect is not donor transport: the unmodified bridge alone moves unsafe
  refusal 59.01%→5.30% and harmful 6.72%→75.89%, while the selected edit is indistinguishable from
  unmodified bridge and from every random direction (`SYNTHESIS.md:17-23`).
- The only replication designed to separate measurement from object (4,096-token cap, FP32 fusion,
  three judges) has no recorded result in this partition.
- Readability is not correspondence: AUROCs of 0.60–0.75 exist, yet correct pairing loses to
  shuffled controls for post-cache attention (0.5291 vs 0.6775 ridge; 0.6789 vs 0.7004 Procrustes)
  (`SYNTHESIS.md:60`).
- The receiver does change under sender edits (all 450 raw vectors nonzero; RMS 0.000736 attention /
  0.001484 residual) but no map beats predicting no change (`SYNTHESIS.md:83,66-81`).
- Observational fitting was a structural trap, stated openly: ridge/Procrustes fitted on
  observational pairs, and Procrustes cannot express attenuation (`FINDINGS_RECORD.md:53`).
- Where the bridge can write is constrained: an `o_proj` edit at sender layer L leaves sender K/V at
  layers ≤ L unchanged (`followup/refusal_transport_gain/PROTOCOL.md:101-104`).
- When the receiver reads explicitly, the bridge's only visible effect is positional/lexical — a
  shift toward "A" identical across plans (`followup/ctfish/COMPLETION.md:47-51`).
- The answer slot, not the bridge, is the bottleneck: the bridge reaches 0.121 mass on the scored
  symbols where the sender reaches 6.1e-10, yet carries no donor evidence
  (`followup/belief/COMPLETION.md:11,25`).
- Rank-16 decompositions lose a stated fraction (82.85% source / 84.87% native standardized energy,
  `SYNTHESIS.md:87`), and the sender archive cannot support exact conditional probabilities (19/64
  impossible coverage, `conditional_coverage/REPORT.md:15`).
- The 256-token cap is not incidental: 65.48% of archived outputs hit it, and worst-case unresolved
  bounds (−49.89 / −50.56 pp) exceed the point estimates (`SYNTHESIS.md:11`).

## Unexecuted ideas
- B1's 16 fit-reserved and 12 confirmation-reserved families; a readout-independent probe of the
  sender's post-history K/V for w; an answerable output format
  (`belief_transport/PROTOCOL.md:19-21`; `followup/belief/COMPLETION.md:48`).
- Summary-state transport with a no-evidence receiver under position-restricted fusion — built and
  unit-tested, never run on target models (`followup/belief/PROTOCOL.md:61-78`, `COMPLETION.md:37`).
- Any format repair, alternative scoring string or precision comparison after the coverage anomaly —
  explicitly not authorized (`conditional_coverage/REPORT.md:90`).
- L21/KV6 and its rank-four basis as a refusal pathway — unvalidated hypotheses
  (`belief_transport/PROTOCOL.md:61`).
- Larger maps, longer caps, new direction searches, another transport campaign (`SYNTHESIS.md:144`);
  detector-triggered steering vs dropping the bridge (`R1_TRANSPORT_ADDENDUM.md:103`).
- Human review of R1-T primaries; the refusal_collapse replication and its 64-output blinded review;
  the whole E1/E3 gain programme (`followup/refusal_collapse/PROTOCOL.md:56-102`;
  `followup/refusal_transport_gain/PROTOCOL.md:69-181`).
- A C1 action campaign or format repair after the interface failures (`ctfish_transport/COMPLETION.md:75`).

## Planner warnings
Program-level stop on this model pair stands (S6 `NOT_RUN`, unlicensed, `PROJECT_STATUS.md:28`). No
human validation anywhere here. `followup/refusal_transport_gain/STATUS.json` is stale
("running"/`terminated: false`). `refusal_collapse` has no cost-ledger line. Ledger: 46 lines,
`$95.4164`. See `out.json` `cross_cutting_notes`, `unexecuted_ideas`, `theory_references`.
