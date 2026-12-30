#!/usr/bin/env python3
"""CLI runner for DELUTOPIA local deterministic combat simulator (3d.1)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.combat_sim.engine import CombatSimulator
from tools.combat_sim.schemas import BattleState, load_encounters


def compare_with_doc(state: BattleState, encounter: Dict[str, Any]) -> List[str]:
    """Compare simulated output against doc_reference purely for reporting deltas (never alters simulation)."""
    ref = encounter.get("doc_reference", {})
    mode_ref = ref.get(state.mode)
    if not mode_ref:
        return []
    deltas: List[str] = []
    for key, expected in mode_ref.items():
        if key.endswith("_hp") and not key.endswith("_part_hp"):
            uid = key[:-3]
            actual = state.units[uid].hp
            if actual != expected:
                deltas.append(f"{uid}.HP: sim={actual} vs doc={expected} (delta {actual - expected:+d})")
        elif key.endswith("_tp"):
            uid = key[:-3]
            actual = state.units[uid].tp
            if actual != expected:
                deltas.append(f"{uid}.TP: sim={actual} vs doc={expected} (delta {actual - expected:+d})")
        elif key.endswith("_heat"):
            uid = key[:-5]
            actual = state.units[uid].heat
            if actual != expected:
                deltas.append(f"{uid}.Heat: sim={actual}% vs doc={expected}% (delta {actual - expected:+d}%)")
        elif key.endswith("_part_hp"):
            pid = key[:-8]
            for u in state.units.values():
                if pid in u.parts:
                    actual = u.parts[pid].part_hp
                    if actual != expected:
                        deltas.append(f"{pid}.PartHP: sim={actual} vs doc={expected}")
    return deltas


def format_battle_log(state: BattleState, verbose: bool = True) -> str:
    lines = [
        f"=== {state.title} [{state.mode}{'' if state.seed is None else f' seed={state.seed}'}] ===",
        f"Outcome: {state.outcome} | {state.outcome_reason} | Audit issues: {len(state.audit_issues)}",
    ]
    if verbose:
        for entry in state.logs:
            st_str = ",".join(entry.statuses) if entry.statuses else "-"
            lines.append(
                f"  V{entry.round_num} [{entry.phase:8s}] {entry.actor_id:10s}(INIT {entry.actor_init:2d}) "
                f"{entry.action:32s} -> {entry.target:14s} | HP {entry.hp_before}->{entry.hp_after} "
                f"TP {entry.tp_before}->{entry.tp_after} Ch={entry.chain} H={entry.heat}% JS={entry.joint_stress}/2 St=[{st_str}] | {entry.detail}"
            )
    summary_units = []
    for u in state.units.values():
        if u.side == "player":
            summary_units.append(f"{u.id}:HP={u.hp}/{u.max_hp},TP={u.tp},H={u.heat}%,JS={u.joint_stress}/2")
    lines.append("  Final Party: " + " | ".join(summary_units))
    if state.audit_issues:
        for iss in state.audit_issues:
            lines.append(f"  [AUDIT ERROR] V{iss.round_num} {iss.code}: {iss.message}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run DELUTOPIA Combat Foundation 3d.1 test cases.")
    parser.add_argument("--encounter", default="all", help="Encounter ID or 'all'")
    parser.add_argument("--mode", default="all", choices=["all", "standard", "adverse", "seeded_rng"])
    parser.add_argument("--seed", type=int, default=47, help="RNG seed for seeded_rng mode")
    parser.add_argument("--brief", action="store_true", help="Hide per-action log lines")
    parser.add_argument("--json-out", default="", help="Optional path to export structured JSON results")
    args = parser.parse_args()

    encounters = load_encounters()
    selected = list(encounters.values()) if args.encounter == "all" else [encounters[args.encounter]]
    modes = ["standard", "adverse", "seeded_rng"] if args.mode == "all" else [args.mode]

    results: List[Dict[str, Any]] = []
    any_audit_fail = False

    for enc in selected:
        for mode in modes:
            sim = CombatSimulator(mode=mode, seed=args.seed if mode == "seeded_rng" else None)
            state = sim.run_encounter(enc)
            deltas = compare_with_doc(state, enc)
            print(format_battle_log(state, verbose=not args.brief))
            if deltas:
                print("  [DOC DELTA]: " + " ; ".join(deltas))
            elif mode in ("standard", "adverse"):
                print("  [DOC DELTA]: 0 sai lệch so với bảng mẫu.")
            print()
            if state.audit_issues:
                any_audit_fail = True
            results.append(
                {
                    "encounter_id": state.encounter_id,
                    "mode": mode,
                    "seed": state.seed,
                    "outcome": state.outcome,
                    "outcome_reason": state.outcome_reason,
                    "audit_issues": [vars(i) for i in state.audit_issues],
                    "doc_deltas": deltas,
                    "final_party": {
                        u.id: {"hp": u.hp, "max_hp": u.max_hp, "tp": u.tp, "heat": u.heat, "js": u.joint_stress}
                        for u in state.units.values()
                        if u.side == "player"
                    },
                    "final_enemies": {
                        u.id: {
                            "hp": u.hp,
                            "parts": {p.id: {"part_hp": p.part_hp, "stb": p.stb, "clean_detached": p.clean_detached, "broken": p.broken} for p in u.parts.values()},
                        }
                        for u in state.units.values()
                        if u.side == "enemy"
                    },
                }
            )

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    return 1 if any_audit_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
