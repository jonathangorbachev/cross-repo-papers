#!/usr/bin/env python3
"""Render the verified learnability prior-work registry as a concise synthesis."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


def iter_jsonl(path: Path):
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def esc(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("registry", type=Path)
    parser.add_argument("confirmation_result", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    coverage = json.loads((args.registry / "coverage-receipt.json").read_text())
    chronology = json.loads((args.registry / "duplication-chronology.json").read_text())["rows"]
    confirmation = json.loads(args.confirmation_result.read_text())
    proposals = list(iter_jsonl(args.registry / "proposed-active-map.jsonl"))
    proposal_counts = Counter(row["classification"] for row in proposals)
    active = [row for row in proposals if row["classification"] == "active"]
    dispositions = coverage["verification"]["disposition_counts"]
    counts = coverage["counts"]
    scope = coverage["scope"]
    modal = scope["modal"]
    session = scope["session"]
    confirmation_scope = scope["confirmation"]
    runtime = scope["runtime_configuration"]
    active_transition = scope["active_transition"]

    seed_low_high = confirmation["seed_replication"]["paired_seed_contrasts"]["low_minus_high"]["macro"]
    seed_low_random = confirmation["seed_replication"]["paired_seed_contrasts"]["low_minus_random"]["macro"]
    extension = confirmation["seed_9137_episode_extension"]["low_minus_random"]
    lines = [
        "---",
        "type: synthesis",
        "synthesis_id: SYN-LEARNABILITY-PRIOR-WORK-REGISTRY-20260903",
        'title: "Learnability prior-work registry and duplication chronology"',
        f"status: {coverage['gate_status']}",
        "created: 2026-09-03",
        "updated: 2026-09-03",
        "created_from_corpus: corpus-7ca780b83ff718e813410163",
        "corpus_snapshot_id: corpus-7ca780b83ff718e813410163",
        "provenance: mixed-first-party-denominator-bound-audit",
        "question: What prior learnability work exists, what did it establish, and which later runs were duplicative or genuinely incremental?",
        "experiment_sources: [9d-learnability, 9d-learnability-research, 9d-learnability-robotwin, 9d-learnability-integration]",
        "eligibility_rule: Mechanical candidate enumeration with exact-one disposition and primary-byte provenance",
        "direct_studies: []",
        "indirect_studies: []",
        "excluded_studies: []",
        f"recall_gate: {coverage['gate_status']}",
        "tags: [synthesis, learnability, prior-work, duplication-audit]",
        "---",
        "",
        "# Learnability prior-work registry and duplication chronology",
        "",
        "## Decision",
        "",
        f"**{coverage['gate_status']}** at the recorded repository/session/pane/provider cuts.",
        "",
        "This artifact establishes the requested denominator and chronology. It does not prioritize or authorize another experiment. Any candidate outside the declared stores or any history erased before capture remains outside the claim boundary.",
        "",
        "## Measure",
        "",
        "| Store | Mechanical denominator |",
        "|---|---:|",
        f"| Configured repositories plus curated vault | {counts['file_universe']:,} files |",
        f"| Visible untracked files | {counts['file_untracked']:,} |",
        f"| Ignored/outside-Git filesystem files | {counts['file_ignored_or_unlisted']:,} |",
        f"| Hermes messages through ID {session['cutoff_message_id']} | {counts['session_universe']:,} |",
        f"| Authorized retained pane lines (`cl`, `learn`) | {counts['pane_universe']:,} |",
        f"| Modal/provider metadata rows | {counts['modal_and_provider_universe']:,} |",
        f"| Provider volume names considered | {modal['provider_volume_count']:,} |",
        f"| Source-referenced volumes recursively enumerated | {modal['recursively_enumerated_volume_count']:,}/{modal['referenced_volume_count']:,} |",
        f"| Candidate records | {counts['candidate_registry']:,} |",
        f"| Proposed/active mappings | {counts['proposed_active_map']:,} |",
        f"| Duplication chronology rows | {counts['duplication_chronology']:,} |",
        "",
        (
            "Persistent Hermes configuration reads back as context="
            f"{runtime['persistent_effective']['model.context_length']:,}, main turns="
            f"{runtime['persistent_effective']['agent.max_turns']}, delegated iterations="
            f"{runtime['persistent_effective']['delegation.max_iterations']}. Current-parent hot adoption "
            "cannot be independently observed because this session predates the writes."
        ),
        "",
        "### Candidate dispositions",
        "",
        "| Disposition | Count |",
        "|---|---:|",
    ]
    for status in ("included", "excluded", "duplicate", "superseded", "invalid", "blocked", "active"):
        lines.append(f"| {status} | {dispositions.get(status, 0):,} |")
    lines += [
        "",
        "Every candidate has exactly one of these dispositions. Exact-byte aliases remain rows but are not independent evidence.",
        "",
        "### Proposed and task-start active experiment mappings",
        "",
        "| Classification | Count |",
        "|---|---:|",
    ]
    for status in ("already answered", "partially answered", "unanswered", "invalidated", "active"):
        lines.append(f"| {status} | {proposal_counts.get(status, 0):,} |")
    lines += [
        "",
        f"The PCA-20 confirmation was active at task start. The registry binds all {confirmation_scope['job_count']} authorized jobs, all {confirmation_scope['status_retrieved_count']} retrieved status receipts, and terminal result `{confirmation_scope['terminal_result_sha256']}`.",
        (
            f"`ACTIVE_WORK_REGISTERED` means {active_transition['task_start_active_confirmation_job_count']} "
            "task-start-active jobs remain represented through their terminal transition. At the final cut, "
            f"active candidates={active_transition['current_active_candidate_count']} and active proposals="
            f"{active_transition['current_active_proposal_count']}; it does not mean a workload is still running."
        ),
        "",
        "Current provider-active records at the final cut:",
    ]
    if active:
        for row in active:
            lines.append(f"- `{esc(row['primary_locator'])}` — {esc(row['exact_incremental_unknown'])}")
    else:
        lines.append("- none")

    lines += [
        "",
        "## What the completed PCA-20 confirmation means",
        "",
        f"Terminal status: `{confirmation['terminal_status']}`.",
        "",
        f"- Three-seed macro low−high: {seed_low_high['mean_difference']:+.4f}, 95% t interval [{seed_low_high['student_t_95_interval'][0]:+.4f}, {seed_low_high['student_t_95_interval'][1]:+.4f}].",
        f"- Three-seed macro low−random: {seed_low_random['mean_difference']:+.4f}, 95% t interval [{seed_low_random['student_t_95_interval'][0]:+.4f}, {seed_low_random['student_t_95_interval'][1]:+.4f}].",
        f"- Separate seed-9137 60-episode low−random: {extension['task_equal_weighted_difference']:+.4f}, paired bootstrap 95% interval [{extension['paired_task_scenario_bootstrap_95_interval'][0]:+.4f}, {extension['paired_task_scenario_bootstrap_95_interval'][1]:+.4f}], exact McNemar p={extension['discordance']['exact_two_sided_mcnemar_binomial_p']:.6f}.",
        f"- New-work cost from complete receipts: ${confirmation['cost']['total_dollars']:.2f}; failed pre-rollout/provider-interrupted attempts are explicitly excluded because complete billing receipts do not exist.",
        "- All four predeclared decision booleans are false. E10 remains a positive one-seed low-versus-high screen; confirmation does not establish seed-robust low-versus-high, low-versus-random superiority, or a 60-episode low-versus-random effect clearing zero.",
        "",
        "## Duplication chronology",
        "",
        "Every row names the artifact that should have prevented or conditioned the later work, its commit/write availability, the work that proceeded and its date, and the strongest cost statement supported by receipts. Shared spend events are explicitly non-additive.",
        "",
        "| ID | Preventer artifact and availability | Run/work that proceeded and date | Cost attribution | Classification and incremental distinction |",
        "|---|---|---|---|---|",
    ]
    for row in chronology:
        prior = row["prior_available_artifact"]
        available = prior.get("available_at")
        if not available and prior.get("available_interval"):
            available = " to ".join(str(value) for value in prior["available_interval"])
        prior_receipts = prior.get("primary_receipts", [])
        prior_locator = prior.get("identity") or prior.get("locator")
        if not prior_locator and prior_receipts:
            prior_locator = prior_receipts[0].get("locator", "")
            if len(prior_receipts) > 1:
                prior_locator += f" (+{len(prior_receipts) - 1} receipt(s))"
        later_items = row.get("later_work_or_decision")
        if not later_items:
            later_work = row.get("later_work", {})
            later_items = [later_work] if isinstance(later_work, dict) else later_work
        later_items = later_items or []
        later = "; ".join(
            f"{item.get('identity', '')}; proceeded {item.get('proceeded_at', 'MISSING')}; basis: {item.get('date_basis', 'MISSING')}"
            for item in later_items
        )
        costs = "; ".join(
            f"{item.get('cost_attribution', {}).get('status', 'MISSING')}: "
            f"{item.get('cost_attribution', {}).get('statement', 'MISSING')}"
            for item in later_items
        )
        lines.append(
            f"| {esc(row['chronology_id'])} | `{esc(prior_locator or '')}`; available {esc(available or '')}; "
            f"basis: {esc(prior.get('availability_basis', ''))} | {esc(later)} | {esc(costs)} | "
            f"{esc(row['failure_class'])}: {esc(row['assessment'])} Incremental distinction: {esc(row['exact_incremental_unknown'])} |"
        )

    lines += [
        "",
        "## Meaning",
        "",
        "- `pi05_rmbench.md` is a π0.5/RMBench clean last-layer-loss resolution/dead-zone result, not a universal acquisition-value null. It forbids rerunning that assay and makes clean-stack group-value work a last-priority exception requiring an explicit override.",
        "- TOWA `rf_flev_lo` remains a strong bounded RoboMimic P1 discovery, not general P2 and not the same method as raw or PCA-20 RoboTwin leverage.",
        "- The first RoboTwin raw curator technically completed but was non-diagnostic: raw leverage was saturated and the frozen-VLM screen was floored.",
        "- The September raw-rank working-recipe rerun spent $42.41 on training despite the prior saturation diagnosis; changing the learner did not repair the invalid selector ranking.",
        "- The 5,200-subset datamodel result already made 20 model-free data measures a negative relationship class. The later 21-row query-conditioned analysis added a cross-substrate/query-conditioned question but was retrospective, had six independent source groups, failed qualification, and abstained 21/21.",
        "- The September 1 extraction NPZ made a zero-training preflight possible: `place_dual_shoes` anchor action error is 3.87× the next-highest task and 5.41× the mean of the other tasks. That was a missed preflight opportunity, not a contemporaneous prior verdict.",
        "",
        "## Limits",
        "",
        "- Repository, session, pane, provider, and active-status cuts are separate; they are not a simultaneous transaction.",
        "- Pane coverage is all retained scrollback for the two authorized panes, not text already evicted by tmux.",
        "- Session coverage is exact through the frozen message ID, not messages written later during this audit.",
        "- Cloud recursive enumeration is exact for literal volume names referenced by the five learnability repositories. The other provider volume names are scope-decided but not recursively traversed.",
        "- Candidate rows are a deliberately broad recall denominator. They are not study counts, independent replications, or claim votes.",
        "",
        "## Registry files",
        "",
        "Full compressed registries and their raw-byte checksums are under `generated/learnability-prior-work-registry/`:",
        "",
        "- `publication-manifest.json`",
        "- `coverage-receipt.json`",
        "- `scope.json`",
        "- `duplication-chronology.json`",
        "- `proposed-active-map.jsonl`",
        "- `candidate-registry.jsonl.zst`",
        "- `file-universe.jsonl.zst`",
        "- `session-universe.jsonl.zst`",
        "- `pane-universe.jsonl.zst`",
        "- `modal-universe.jsonl.zst`",
        "",
        "No further experimental prioritization or spend is authorized by this synthesis.",
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n")
    print(json.dumps({"output": str(args.output), "lines": len(lines), "gate_status": coverage["gate_status"]}, sort_keys=True))


if __name__ == "__main__":
    main()
