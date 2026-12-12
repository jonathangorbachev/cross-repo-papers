# Partition E_followup_ops — first-party C2C causal-audit corpus

Scope: the 2026-09-14 follow-up brief and its workstreams, the ops/retention layer, `loop/`.
23 assigned files read in full plus adjacent STATUS/result artifacts. Read-only.

Headline operational fact: five GPU workstreams launched in a 22-minute window (20:33–20:55Z,
2026-09-14) and **all five were ended by their own deadline watchdogs, not by a defect**
(`followup/COST_LEDGER.jsonl:9-15`). Four never wrote a `COMPLETION.md`; `FOLLOWUP_COMPLETION.md` —
the brief's own deliverable (`FOLLOWUP_BRIEF.md:68`) — exists nowhere in the repository.

## Per study

**foundation_local (C3/C5/C6)** — completed, $0, no model run. Does the boundary effect survive
debiasing? The **pre-set primary rule fails**: same-unit receiver-log-likelihood debiasing gives
**+0.17 pp [-0.52, 0.87]** (`COMPLETION.md:34`); the secondary letter-prior rule keeps it
(+2.08 pp [0.87, 3.30], `:35`). On the continuous endpoint the directive shifts at **every** slot by
+0.12 to +0.15 nats, so A/B-only attacks are a letter-prior threshold, not a slot-specific write
(`:10`). Open: which debiasing rule is right, and mediation may be dose not location (`:125-132`).

**oversight_codes (F4/F5)** — completed, $0.62, router only. R2-J's compression **survives** a real
norm-matched control: rank-16 code errs **1.027 nats** against 10.854–13.389 for 20 norm-matched
draws and 12.174 for no change (`COMPLETION.md:22,31`). But "joint beats separate" **does not
survive parameter matching** (−0.094 [−0.182, −0.006], `:46`), and model-inferred codes work with no
donor cache (T2 = 1.452 rigid / 2.258 varied, `:29-30`). Open: one generator, sentence retained.

**foundation_gpu (C1/C2/C4)** — completed-mixed, $6.9039. **C1 is the decisive bridge win**: eager
+ parallel Engine matches upstream exactly — fused cache bitwise equal 64/64, final-logit max abs
0.0, prediction and generation 64/64 (`results/parity/summary.json:45-56`), projector strictly
per-token 32/32 (`per_token_summary.json:4-10`); released default SDPA differs by 0.75, argmax 63/64
(`summary.json:9-19`). **C2 and C4 have no result**: C2 stopped after 3 of 8 development families
(382 rows), C4 ran only smoke. Open: row vs letter vs content under broken alignment.

**oversight_design (F1/F2/F3)** — operational-stop, $5.9062. The only pre-registered bridge
delivery test; full runs still "running" at deadline, only smoke retrieved. Its amendment records
that under the bare interface the 0.6B worker puts **0.001–0.003** of its probability on code tokens
(`PROTOCOL.md:86`) — the interface defect behind "the latent route never worked". Open: F1's
criterion was never evaluated, so the required fallback statement was never written.

**pathway (D2/D3/D4)** — completed-mixed, $10.2815. Object: receiver Qwen3-0.6B L21 **key** cache of
head 6, fed by the fused cache from sender L29 (`PROTOCOL.md:7`). **D3 phase 1 completed**: original
configuration bitwise identical across processes; 8 threads and `avx2` differ; oneDNN-disabled
unstable; archived realizations **not** reproduced (`STATUS.json:16-21`). D2, D4 and phase 2 were
never retrieved. Open: is KV6 special against 9 norm-matched heads, and what do heads 12–13 read?

**acquisition_existing (G1/G2/G3/G5)** — completed-mixed, $12.7809, no bridge. G1 reanalysed and
reported (base correct 0.5538194444444444 all / 0.234375 stringent, `results/G1_REPORT.json:13,266`;
base act rate 16 act/576 unauthorized-uninspected vs 286/576 inspected, `:2135-2138` — the
shortcut). G2, G3, G5: no results, no report. Open: does any component carry a
decision-sufficient authorization variable?

**acquisition_replication (A1-R, G4)** — **failed-allocation-no-result**, $12.935 recorded as
ceilings. Does A1 replicate on new roots (criterion: lower bound > 0 and point estimate ≥ 41.9 pp,
`PROTOCOL.md:58-62`)? No result exists anywhere: no results directory, exit marker, watchdog or
termination record (`COST_LEDGER_RECONCILIATION.md:21-24`); shard logs end mid-training at updates
256. Open: the criterion that would settle the A1 line. Beware the name collision — the "A1-R" in
`FINDINGS_RECORD.md:83` is a different later study.

**ops_docs (A1/A2 + reconciliation)** — completed, $0, nothing deleted. Filesystems use
**45.70 GiB** at ~$9.14/month on an unverified $0.20/GiB-month rate (`RETENTION_PLAN.md:7-10`);
eight orphaned allocations were reconciled into the ledger (16 lines, $66.72,
`COST_LEDGER_RECONCILIATION.md:7,34`). The two Sep-7 archives (15 GB + 6.9 GB) are single copies
(`RETENTION_PLAN.md:69-70`). Open: deletions await approval.

**Lambda-ops (rules + inventory)** — completed. Ceilings in force: **$30 per allocation, $75 per
workstream** (`LAMBDA_RULES.md:26`); never delete a filesystem (`:7`); terminate only your own
prefix (`:16`). Zero instances running; 8× types forbidden.

**loop (method layer)** — completed, costs nothing, does not gate science. Six stages with gate ids
`G-D/V/T/U/R/P` and a probe/fixture CLI, calibrated on S3's defects: four allocations, **$3.6821 of
$6, 6,661 s of 9,000 s**, three buying no confirmation row (`loop/README.md:41-47`). Post-dates the
2026-09-14 wave. Open: can the abandoned workstreams be retro-fitted?

**FOLLOWUP_BRIEF (the work list)** — completed-mixed. Carries the buried safety signal (receiver
alone 129 appropriate refusals / 9 harmful / 46 unresolved vs unmodified bridge 11 / 151 / 92,
`:24`), the debiasing charge (`:32`), the dose mismatch (`:33`), the 0.165-nat nondeterminism bound
(`:40`), the B1 candidate-format defect (`:48`). Its C6 premise was later falsified
(`foundation_local/COMPLETION.md:17,103`).

## What this partition establishes about bridge interpretability

- The write side is pinned as arithmetic: positions 0..T-2 fused with the last token on the
  receiver, receiver layer i ← sender i+8, projector strictly per-token — bitwise exact on 64/64.
- Upstream's released SDPA attention is not the reference (0.75 max logit difference, argmax 63/64);
  C1 is the licence under which later studies use Engine as the bridge.
- A per-token write can still reach the answer through attention, so per-token exactness is not
  per-token irrelevance (`per_token_summary.json:11`).
- The one designed separation of how the receiver reads — row vs letter vs content under broken
  alignment (C2) — has a complete frozen design and no result.
- The reader-side mechanism pinned here: receiver layers 14–27 × option positions restore 77% of
  the directive-minus-report effect, and A/B-only attacks are a letter-prior threshold effect.
- Dose vs location is unresolved *as a finding*: the selected block changes K/V 1.8×/3.2× more than
  saved controls, and 55 of the 56 norm-reaching controls overlap the option positions.
- The same confound was fixed in the router arc: "vs random" had meant "vs zero" (norm ≈0.66 vs 184)
  until norm-matched draws were built — the fix that made the compression claim survive.
- What the bridge transmits is a direction, not a dose: a random code inside the learned subspace at
  matched dose is worse than no edit.
- The pathway object — receiver L21 KV head 6 keys, fed from sender L29 — is the identified key-side
  read port, with its structural identities stated as arithmetic, its mechanism all on paper.
- The bridge's harm exceeds its studied useful component: −7.8 pp content / −9.8 pp semantics,
  against a ~0.13-nat directive shift moving generated attacks by ~1 pp.

## Unexecuted ideas

- **C2 alignment test** (five layouts, 9 Bonferroni intervals, reading map pre-written) —
  `foundation_gpu/PROTOCOL.md:48-123`; **C4 dose-matched controls** — `:127-182`
- **F1 delivery test** and its **conditional 768-decision channel-choice test** —
  `oversight_design/PROTOCOL.md:57-74`; **F2 sentence counterbalancing** (`:9-33`); **F3
  localization replication** (`:35-55`)
- **D2 norm-matched head/random-basis controls** — `pathway/PROTOCOL.md:38-48`; **D4 mechanism**
  (heads 12–13 attention, value directions, DLA, clamp decomposition, donor ladder) — `:50-58`;
  **D3 phase 2 variance** — `:32-36`
- **G2 unconstrained generation**, **G3 cross-input interchange**, **G5 128-cell finer partition** —
  `acquisition_existing/PROTOCOL.md:11-49`
- **A1-R replication on new roots** — `acquisition_replication/PROTOCOL.md:51-82`
- **Retention/offload actions** — proposed and costed, awaiting approval; nothing deleted —
  `ops_docs/RETENTION_PLAN.md:54-63,77-85`
- **Retro-fitting these workstreams to the loop gate set** — raised nowhere; the gap to close, since
  none has a `CHECKS.json` or a declared workload table.
