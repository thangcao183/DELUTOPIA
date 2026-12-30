"""State-based enemy AI & Enemy Template instantiation from World Bible Tập 7 (18 exact templates)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from .schemas import BattleState, PartState, Stats, UnitState, load_json


@dataclass
class EnemyDecision:
    skill_id: str
    skill_name: str
    domain: str
    target_ids: List[str]
    mult: float
    pen: float
    telegraph: str
    applies_status: Optional[str] = None
    heal_amount: int = 0
    self_heat: int = 0


def load_enemy_templates() -> Dict[str, Dict[str, Any]]:
    raw = load_json("enemies.json")
    return {e["id"]: e for e in raw["enemies"]}


def instantiate_enemy(template_id: str, level: Optional[int] = None, instance_id: Optional[str] = None) -> UnitState:
    templates = load_enemy_templates()
    if template_id not in templates:
        raise ValueError(f"Unknown enemy template: {template_id}")
    tpl = templates[template_id]
    lv = tpl["base_level"] if level is None else level
    delta_lv = lv - tpl["base_level"]
    sc = tpl["level_scaling"]
    bs = tpl["base_stats"]

    hp = max(1, bs["hp"] + delta_lv * sc.get("hp_per_lv", 0))
    pwr = max(1, bs["pwr"] + delta_lv * sc.get("atk_per_lv", 0))
    tec = max(1, bs["tec"] + delta_lv * sc.get("atk_per_lv", 0))
    pdef = max(1, bs["pdef"] + delta_lv * sc.get("def_per_lv", 0))
    tdef = max(1, bs["tdef"] + delta_lv * sc.get("def_per_lv", 0))

    parts: Dict[str, PartState] = {}
    for pt in tpl.get("parts", []):
        parts[pt["id"]] = PartState(
            id=pt["id"],
            name=pt["name"],
            max_part_hp=pt["part_hp"],
            part_hp=pt["part_hp"],
            max_stb=pt["stb"],
            stb=pt["stb"],
            pdef=pt["pdef"],
            tdef=pt["tdef"],
            weak_tech=pt.get("weak_tech", False),
            staggers_owner_on_break=pt.get("staggers_owner_on_break", False),
        )

    uid = instance_id or tpl["id"]
    u = UnitState(
        id=uid,
        name=tpl["name"],
        side="enemy",
        level=lv,
        max_hp=hp,
        hp=hp,
        init=bs["init"],
        stats=Stats(vit=10, pwr=pwr, agi=bs["init"], tec=tec, res=15, foc=15),
        pdef=pdef,
        tdef=tdef,
        wpn=bs["wpn"],
        max_stb=bs["stb"],
        stb=bs["stb"],
        weak_tech=("tech" in tpl.get("weaknesses", [])),
        parts=parts,
        template_id=tpl["id"],
        ontology=tpl["ontology"],
    )
    return u


def _choose_targets(rule: str, state: BattleState, enemy: UnitState) -> List[str]:
    players = [u for u in state.units.values() if u.side == "player" and u.alive]
    if not players:
        return []
    if rule == "self":
        return [enemy.id]
    if rule == "party":
        return [p.id for p in players]
    if rule == "highest_tec_player":
        return [max(players, key=lambda p: (p.stats.tec, p.id)).id]
    if rule == "highest_pwr_player":
        return [max(players, key=lambda p: (p.stats.pwr, p.id)).id]
    if rule == "highest_hp_player" or rule == "frontline_or_highest_hp":
        return [max(players, key=lambda p: (p.hp, p.id)).id]
    if rule == "lowest_hp_player" or rule == "protected_target_or_lowest_hp":
        return [min(players, key=lambda p: (p.hp, p.id)).id]
    if rule == "lowest_tdef_player":
        return [min(players, key=lambda p: (p.tdef, p.id)).id]
    if rule == "lowest_pdef_player":
        return [min(players, key=lambda p: (p.pdef, p.id)).id]
    if rule == "utopia_user_or_highest_agi":
        ut = [p for p in players if p.line == "UTOPIA"]
        pool = ut if ut else players
        return [max(pool, key=lambda p: (p.stats.agi, p.id)).id]
    if rule == "guarding_or_highest_hp_player":
        gd = [p for p in players if p.guard_mult_active < 1.0]
        pool = gd if gd else players
        return [max(pool, key=lambda p: (p.hp, p.id)).id]
    if rule == "repeated_skill_actor" and state.last_repeated_actor_id:
        if state.last_repeated_actor_id in state.units and state.units[state.last_repeated_actor_id].alive:
            return [state.last_repeated_actor_id]
    if rule in ("last_attacker_or_frontline", "last_attacker_or_highest_hp") and state.last_player_attacker_id:
        if state.last_player_attacker_id in state.units and state.units[state.last_player_attacker_id].alive:
            return [state.last_player_attacker_id]
    return [players[0].id]


def _condition_met(cond: str, enemy: UnitState, state: BattleState) -> bool:
    if cond == "always":
        return True
    if cond == "odd_round":
        return state.round_num % 2 == 1
    if cond == "even_round":
        return state.round_num % 2 == 0
    if cond == "hp_below_85pct":
        return enemy.hp < int(enemy.max_hp * 0.85)
    if cond == "hp_below_75pct_and_part_active:feedback_valve":
        pt = enemy.parts.get("feedback_valve")
        return enemy.hp < int(enemy.max_hp * 0.75) and pt is not None and not pt.broken and not pt.clean_detached
    if cond.startswith("part_active:"):
        pid = cond.split(":", 1)[1]
        pt = enemy.parts.get(pid)
        return pt is not None and not pt.broken and not pt.clean_detached
    if cond == "target_has_utopia":
        return any(u.side == "player" and u.alive and u.line == "UTOPIA" for u in state.units.values())
    if cond == "target_not_trapped":
        return any(u.side == "player" and u.alive and "pinned" not in u.statuses for u in state.units.values())
    if cond == "player_repeated_skill":
        return state.last_repeated_actor_id is not None
    return False


def select_enemy_action(enemy: UnitState, state: BattleState, templates: Dict[str, Dict[str, Any]]) -> Optional[EnemyDecision]:
    """Select enemy skill dynamically based on live battle state, cooldowns, parts, and player behavior."""
    if not enemy.template_id or enemy.template_id not in templates:
        return None
    tpl = templates[enemy.template_id]
    for sk in tpl.get("skills", []):
        sid = sk["id"]
        if enemy.skill_cooldowns.get(sid, 0) > 0:
            continue
        if _condition_met(sk.get("condition", "always"), enemy, state):
            targets = _choose_targets(sk.get("target_rule", "frontline_or_highest_hp"), state, enemy)
            return EnemyDecision(
                skill_id=sid,
                skill_name=sk["name"],
                domain=sk["domain"],
                target_ids=targets,
                mult=sk.get("mult", 1.0),
                pen=sk.get("pen", 0.0),
                telegraph=sk.get("telegraph", sk["name"]),
                applies_status=sk.get("applies_status"),
                heal_amount=sk.get("heal_amount", 0),
                self_heat=sk.get("self_heat", 0),
            )
    return None
