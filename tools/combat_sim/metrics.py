"""Structured telemetry & aggregate metrics schema prepared for 3d.2b-2 / 3d.3."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

from .schemas import BattleState


@dataclass
class RunMetrics:
    encounter_id: str
    mode: str
    outcome: str
    clean_victory: bool
    rounds: int
    hp_loss_pct: float
    items_used: int
    peak_heat: int
    peak_joint_stress: int
    civilian_loss: int
    infrastructure_damage: int
    audit_issues: int
    unsupported_effects_seen: List[str] = field(default_factory=list)


@dataclass
class AggregateMetrics:
    total_runs: int
    win_rate: float
    clean_victory_rate: float
    average_rounds: float
    avg_hp_loss_pct: float
    avg_items_used: float
    max_peak_heat: int
    max_peak_joint_stress: int
    total_civilian_loss: int
    total_infrastructure_damage: int
    outcome_counts: Dict[str, int] = field(default_factory=dict)


def extract_run_metrics(state: BattleState) -> RunMetrics:
    players = [u for u in state.units.values() if u.side == "player"]
    tot_max = sum(p.max_hp for p in players) or 1
    tot_lost = sum(max(0, p.max_hp - p.hp) for p in players)
    hp_loss_pct = round((tot_lost / tot_max) * 100.0, 2)
    peak_heat = max((l.heat for l in state.logs if state.units[l.actor_id].side == "player"), default=0)
    peak_js = max((l.joint_stress for l in state.logs if state.units[l.actor_id].side == "player"), default=0)
    unsupported: List[str] = []
    for p in players:
        for ef in p.unsupported_effects:
            if ef not in unsupported:
                unsupported.append(ef)
    clean_vic = (
        state.outcome == "VICTORY"
        and len(state.objective.narrative_consequences) == 0
        and state.objective.civilian_loss == 0
        and state.objective.infrastructure_damage == 0
    )
    return RunMetrics(
        encounter_id=state.encounter_id,
        mode=state.mode,
        outcome=state.outcome,
        clean_victory=clean_vic,
        rounds=state.round_num,
        hp_loss_pct=hp_loss_pct,
        items_used=state.items_used,
        peak_heat=peak_heat,
        peak_joint_stress=peak_js,
        civilian_loss=state.objective.civilian_loss,
        infrastructure_damage=state.objective.infrastructure_damage,
        audit_issues=len(state.audit_issues),
        unsupported_effects_seen=unsupported,
    )


def aggregate_metrics(runs: List[RunMetrics]) -> AggregateMetrics:
    n = len(runs) or 1
    counts: Dict[str, int] = {}
    for r in runs:
        counts[r.outcome] = counts.get(r.outcome, 0) + 1
    wins = sum(1 for r in runs if r.outcome == "VICTORY")
    clean = sum(1 for r in runs if r.clean_victory)
    return AggregateMetrics(
        total_runs=len(runs),
        win_rate=round(wins / n * 100.0, 2),
        clean_victory_rate=round(clean / n * 100.0, 2),
        average_rounds=round(sum(r.rounds for r in runs) / n, 2),
        avg_hp_loss_pct=round(sum(r.hp_loss_pct for r in runs) / n, 2),
        avg_items_used=round(sum(r.items_used for r in runs) / n, 2),
        max_peak_heat=max((r.peak_heat for r in runs), default=0),
        max_peak_joint_stress=max((r.peak_joint_stress for r in runs), default=0),
        total_civilian_loss=sum(r.civilian_loss for r in runs),
        total_infrastructure_damage=sum(r.infrastructure_damage for r in runs),
        outcome_counts=counts,
    )
