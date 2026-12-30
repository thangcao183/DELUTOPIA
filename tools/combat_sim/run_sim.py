#!/usr/bin/env python3
"""CLI runner for DELUTOPIA Combat Simulator (Đợt 3d.2b-1)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.combat_sim.builder import validate_and_build_unit, validate_party_builds
from tools.combat_sim.economy import run_economy_stress
from tools.combat_sim.engine import CombatSimulator
from tools.combat_sim.metrics import RunMetrics, aggregate_metrics, extract_run_metrics
from tools.combat_sim.schemas import BattleState, load_arc_encounters, load_encounters, load_json


def format_battle_summary(state: BattleState, verbose: bool = False) -> str:
    m = extract_run_metrics(state)
    lines = [
        f"=== {state.title} [{state.mode}{'' if state.seed is None else f' seed={state.seed}'}] ===",
        f"Outcome: {state.outcome} (Clean={m.clean_victory}) | {state.outcome_reason} | Audit={len(state.audit_issues)}",
        f"Metrics: Rounds={m.rounds}, HPLoss={m.hp_loss_pct}%, PeakHeat={m.peak_heat}%, PeakJS={m.peak_joint_stress}/2, CivLoss={m.civilian_loss}, InfraDmg={m.infrastructure_damage}",
    ]
    if m.unsupported_effects_seen:
        lines.append(f"UnsupportedEffects({len(m.unsupported_effects_seen)}): {', '.join(m.unsupported_effects_seen)}")
    if verbose:
        for entry in state.logs:
            st_str = ",".join(entry.statuses) if entry.statuses else "-"
            lines.append(
                f"  V{entry.round_num} [{entry.phase:8s}] {entry.actor_id:10s}(INIT {entry.actor_init:2d}) "
                f"{entry.action:34s} -> {entry.target:14s} | HP {entry.hp_before}->{entry.hp_after} "
                f"TP {entry.tp_before}->{entry.tp_after} Ch={entry.chain} H={entry.heat}% JS={entry.joint_stress}/2 St=[{st_str}] | {entry.detail}"
            )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run DELUTOPIA Combat Simulator 3d.2b-1.")
    parser.add_argument("--suite", default="all", choices=["all", "regression", "arcs"])
    parser.add_argument("--mode", default="all", choices=["all", "standard", "adverse", "seeded_rng"])
    parser.add_argument("--seed", type=int, default=47)
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--economy", action="store_true")
    args = parser.parse_args()

    modes = ["standard", "adverse", "seeded_rng"] if args.mode == "all" else [args.mode]
    all_metrics: List[RunMetrics] = []
    any_fail = False

    if args.suite in ("all", "regression"):
        print(">>> REGRESSION SUITE (7 Hand-Typed Combat Foundation Fixtures) <<<")
        for enc in load_encounters().values():
            for mode in modes:
                state = CombatSimulator(mode=mode, seed=args.seed if mode == "seeded_rng" else None).run_encounter(enc)
                all_metrics.append(extract_run_metrics(state))
                print(format_battle_summary(state, verbose=args.verbose))
                if state.audit_issues or state.outcome != "VICTORY":
                    any_fail = True

    if args.suite in ("all", "arcs"):
        print("\n>>> ARC I-VII DYNAMIC REAL-BUILD ENCOUNTERS (18 Enemy Templates + State-Based AI) <<<")
        profiles = load_json("builds.json")["profiles"]
        for enc in load_arc_encounters().values():
            for mode in modes:
                reports = [validate_and_build_unit(pid, profiles[pid]) for pid in enc["party_profiles"]]
                validate_party_builds(reports, enc["arc"])
                party_units = [r.unit for r in reports]
                state = CombatSimulator(mode=mode, seed=args.seed if mode == "seeded_rng" else None).run_encounter(enc, party_override=party_units)
                all_metrics.append(extract_run_metrics(state))
                print(format_battle_summary(state, verbose=args.verbose))
                if state.audit_issues or state.outcome != "VICTORY":
                    any_fail = True

    agg = aggregate_metrics(all_metrics)
    print(f"\n>>> AGGREGATE TELEMETRY ({agg.total_runs} runs) <<<")
    print(
        f"WinRate={agg.win_rate}% | CleanWinRate={agg.clean_victory_rate}% | AvgRounds={agg.average_rounds} | "
        f"AvgHPLoss={agg.avg_hp_loss_pct}% | MaxHeat={agg.max_peak_heat}% | MaxJS={agg.max_peak_joint_stress}/2 | "
        f"CivLoss={agg.total_civilian_loss} | InfraDmg={agg.total_infrastructure_damage} | Outcomes={agg.outcome_counts}"
    )

    if args.economy:
        print("\n>>> MAIN-PATH ECONOMY (29,000 CRED EXPERIMENTAL VS 27,000 LEGACY, EXACT INT CEIL) <<<")
        for use29 in (True, False):
            tag = "29,000 CRED (EXPERIMENTAL APPROVED)" if use29 else "27,000 CRED (LEGACY COMPARISON)"
            print(f"--- {tag} ---")
            for pct in (0, 10, 20, 30):
                for cal in (0, 1, 2):
                    r = run_economy_stress(pct, cal, use_experimental_29k=use29)
                    print(f"  +{pct:2d}% Cons, +{cal} CalKit | Exp={r.total_expense}/{r.total_income} | End={r.end_balance:+5d} | Min={r.min_balance:+5d} ({r.min_arc})")

    return 1 if any_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
