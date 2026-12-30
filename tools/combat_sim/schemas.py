"""Data schemas and JSON loaders for DELUTOPIA combat simulator (3d.2b-1)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

DATA_DIR = Path(__file__).resolve().parent / "data"


class SchemaError(ValueError):
    """Raised when JSON combat data violates expected schema constraints."""


@dataclass
class Stats:
    vit: int
    pwr: int
    agi: int
    tec: int
    res: int
    foc: int

    def total(self) -> int:
        return self.vit + self.pwr + self.agi + self.tec + self.res + self.foc

    def as_dict(self) -> Dict[str, int]:
        return {
            "VIT": self.vit,
            "PWR": self.pwr,
            "AGI": self.agi,
            "TEC": self.tec,
            "RES": self.res,
            "FOC": self.foc,
        }


@dataclass
class Equipment:
    id: str
    owner: str
    name: str
    line: str  # UTOPIA | OFFLINE | PREWAR
    arc: int
    base: int
    max_val: int
    price: int
    built_in_latch: bool = False
    pen: float = 0.0
    heat_gen: int = 0
    unique_relic: bool = False


@dataclass
class Armor:
    id: str
    name: str
    line: str
    arc: int
    price: int
    pdef: int
    tdef: int
    hp_bonus: int
    agi_mod: int = 0
    overheat_recoil_red: float = 0.0


@dataclass
class Skill:
    id: str
    name: str
    domain: str
    tp_cost: int = 0
    tp_gain: int = 0
    weak_tp_bonus: int = 0
    partner_tp_cost: int = 0
    chain_cost: int = 0
    chain_gain: int = 0
    skill_mult: float = 0.0
    guard_mult: float = 1.0
    counter_mult: float = 0.0
    split_mult: float = 1.0
    base_stb: int = 0
    stb_mult: float = 1.0
    pen: float = 0.0
    is_heavy: bool = False
    clean_detach: bool = False
    non_destructive: bool = False
    uses_prewar_slot3: bool = False
    uses_inherited_terminal: bool = False
    uses_foc_combo: bool = False
    is_reaction: bool = False
    resets_js: bool = False
    locks_breakpoint_rounds: int = 0
    grants_defensive_capstone_rounds: int = 0
    applies_status: Optional[str] = None
    status_base_pct: int = 100
    clears_status: Optional[str] = None
    cooldown_rounds: int = 0
    deterministic_hit: bool = False


@dataclass
class StatusEffect:
    id: str
    rounds_left: int
    applied_round: int
    group: str = "window"  # window | overheat | dot | immunity
    source: str = ""


@dataclass
class PartState:
    id: str
    name: str
    max_part_hp: int
    part_hp: int
    max_stb: int
    stb: int
    pdef: int
    tdef: int
    weak_tech: bool = False
    staggers_owner_on_break: bool = False
    exposed_rounds: int = 0
    exposed_applied_round: int = 0
    locked_breakpoint_rounds: int = 0
    locked_applied_round: int = 0
    broken: bool = False
    clean_detached: bool = False


@dataclass
class ObjectiveState:
    """Tracks concrete narrative & tactical objectives with strict validation."""
    obj_type: str
    flags: Dict[str, bool] = field(default_factory=dict)
    counters: Dict[str, int] = field(default_factory=dict)
    perspectives_seen: List[str] = field(default_factory=list)
    tactical_victory: bool = False
    civilian_loss: int = 0
    infrastructure_damage: int = 0
    narrative_consequences: List[str] = field(default_factory=list)
    failed_conditions: List[str] = field(default_factory=list)


@dataclass
class UnitState:
    id: str
    name: str
    side: str  # "player" | "enemy"
    level: int
    max_hp: int
    hp: int
    init: int
    stats: Stats
    pdef: int
    tdef: int
    wpn: int
    line: str = "OFFLINE"
    slot3: Optional[str] = None
    tp: int = 30
    max_stb: int = 0
    stb: int = 0
    heat: int = 0
    heat_cap: int = 100
    heat_reduction_flat: int = 0
    overheat_recoil_red: float = 0.0
    overheat_active_rounds: int = 0
    overheat_applied_round: int = 0
    joint_stress: int = 0
    wear: int = 100
    latch_engaged: bool = False
    built_in_latch: bool = False
    utopia_latch_retention: float = 0.75
    tp_cost_flat_red: int = 0
    rigging_tp_red: int = 0
    status_res_flat_bonus: int = 0
    dream_status_res_bonus: int = 0
    tech_stb_bonus: int = 0
    counter_bonus_tp: int = 0
    counter_next_dmg_bonus: float = 0.0
    guard_pdef_bonus_pct: float = 0.0
    sync1_guard_mult: float = 0.70
    indep1_active: bool = False
    prewar_khe1_pen: float = 0.0
    prewar_khe1_heat: int = 0
    weak_tech: bool = False
    is_part_unit: bool = False
    clears_auth_lock_on_death: bool = False
    clean_disabled: bool = False
    # Enemy template / ontology metadata
    template_id: Optional[str] = None
    ontology: str = "human_non_lethal"
    parts: Dict[str, PartState] = field(default_factory=dict)
    statuses: Dict[str, StatusEffect] = field(default_factory=dict)
    status_immunity: Dict[str, int] = field(default_factory=dict)
    skill_cooldowns: Dict[str, int] = field(default_factory=dict)
    script: List[Dict[str, Any]] = field(default_factory=list)
    # Per-round transient flags
    main_actions_used: int = 0
    reactions_used: int = 0
    defensive_reactions_used: int = 0
    max_reactions: int = 1  # ALWAYS 1 baseline; +1 defensive-only ONLY while defensive_capstone_rounds > 0!
    defensive_capstone_rounds: int = 0
    defensive_capstone_applied_round: int = 0
    guard_mult_active: float = 1.0
    counter_stance_active: bool = False
    counter_consumed: bool = False
    anchor_split_target: Optional[str] = None
    staggered: bool = False
    stagger_skip_done: bool = False
    discharged_prewar_this_round: bool = False
    sync_active: bool = False
    sync_partner: Optional[str] = None
    break_sync_cooldown_rounds: int = 0
    break_sync_applied_round: int = 0
    last_skill_used: Optional[str] = None
    # Build provenance & learned skills
    built_from_profile: bool = False
    unlocked_skills: Set[str] = field(default_factory=set)
    supported_effects: List[str] = field(default_factory=list)
    unsupported_effects: List[str] = field(default_factory=list)

    @property
    def alive(self) -> bool:
        return self.hp > 0 and not self.clean_disabled


@dataclass
class AuditIssue:
    round_num: int
    code: str
    message: str


@dataclass
class ActionLogEntry:
    round_num: int
    phase: str
    actor_id: str
    actor_init: int
    action: str
    target: str
    detail: str
    hp_before: int
    hp_after: int
    tp_before: int
    tp_after: int
    chain: int
    heat: int
    joint_stress: int
    statuses: List[str]


@dataclass
class BattleState:
    encounter_id: str
    title: str
    mode: str  # "standard" | "adverse" | "seeded_rng"
    seed: Optional[int]
    is_dream: bool
    auth_lock_active: bool
    units: Dict[str, UnitState]
    objective: ObjectiveState
    chain: int = 0
    chain_gained_this_round: int = 0
    round_num: int = 0
    items_used: int = 0
    last_player_attacker_id: Optional[str] = None
    last_repeated_actor_id: Optional[str] = None
    inherited_terminal_users: List[str] = field(default_factory=list)
    logs: List[ActionLogEntry] = field(default_factory=list)
    audit_issues: List[AuditIssue] = field(default_factory=list)
    outcome: str = "ONGOING"  # VICTORY | DEFEAT | INCOMPLETE | AUDIT_FAIL
    outcome_reason: str = ""


def load_json(filename: str) -> Dict[str, Any]:
    path = DATA_DIR / filename
    if not path.exists():
        raise SchemaError(f"Missing combat data file: {path}")
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_skills() -> Dict[str, Skill]:
    raw = load_json("skills.json")
    skills: Dict[str, Skill] = {}
    for sid, cfg in raw["skills"].items():
        skills[sid] = Skill(
            id=sid,
            name=cfg["name"],
            domain=cfg["domain"],
            tp_cost=cfg.get("tp_cost", 0),
            tp_gain=cfg.get("tp_gain", 0),
            weak_tp_bonus=cfg.get("weak_tp_bonus", 0),
            partner_tp_cost=cfg.get("partner_tp_cost", 0),
            chain_cost=cfg.get("chain_cost", 0),
            chain_gain=cfg.get("chain_gain", 0),
            skill_mult=cfg.get("skill_mult", 0.0),
            guard_mult=cfg.get("guard_mult", 1.0),
            counter_mult=cfg.get("counter_mult", 0.0),
            split_mult=cfg.get("split_mult", 1.0),
            base_stb=cfg.get("base_stb", 0),
            stb_mult=cfg.get("stb_mult", 1.0),
            pen=cfg.get("pen", 0.0),
            is_heavy=cfg.get("is_heavy", False),
            clean_detach=cfg.get("clean_detach", False),
            non_destructive=cfg.get("non_destructive", False),
            uses_prewar_slot3=cfg.get("uses_prewar_slot3", False),
            uses_inherited_terminal=cfg.get("uses_inherited_terminal", False),
            uses_foc_combo=cfg.get("uses_foc_combo", False),
            is_reaction=cfg.get("is_reaction", False),
            resets_js=cfg.get("resets_js", False),
            locks_breakpoint_rounds=cfg.get("locks_breakpoint_rounds", 0),
            grants_defensive_capstone_rounds=cfg.get("grants_defensive_capstone_rounds", 0),
            applies_status=cfg.get("applies_status"),
            status_base_pct=cfg.get("status_base_pct", 100),
            clears_status=cfg.get("clears_status"),
            cooldown_rounds=cfg.get("cooldown_rounds", 0),
            deterministic_hit=cfg.get("deterministic_hit", False),
        )
    return skills


def load_equipment() -> Dict[str, Any]:
    raw = load_json("equipment.json")
    relic_ids = {"K6", "K7", "L6", "L7", "O3", "O7", "O8", "S4", "S6"}
    weapons: Dict[str, Equipment] = {}
    for w in raw["weapons"]:
        weapons[w["id"]] = Equipment(
            id=w["id"],
            owner=w["owner"],
            name=w["name"],
            line=w["line"],
            arc=w["arc"],
            base=w["base"],
            max_val=w["max"],
            price=w["price"],
            built_in_latch=w.get("built_in_latch", False),
            pen=w.get("pen", 0.0),
            heat_gen=w.get("heat_gen", 0),
            unique_relic=(w["id"] in relic_ids),
        )
    return {
        "weapons": weapons,
        "modules_slot3": raw["modules_slot3"],
        "upgrade_ratios": raw["upgrade_ratios"],
        "upgrade_costs_by_line": raw["upgrade_costs_by_line"],
    }


def load_armors() -> Dict[str, Armor]:
    raw = load_json("armor.json")
    armors: Dict[str, Armor] = {}
    for aid, cfg in raw["armors_slot2"].items():
        armors[aid] = Armor(
            id=aid,
            name=cfg["name"],
            line=cfg["line"],
            arc=cfg["arc"],
            price=cfg["price"],
            pdef=cfg["pdef"],
            tdef=cfg["tdef"],
            hp_bonus=cfg["hp_bonus"],
            agi_mod=cfg.get("agi_mod", 0),
            overheat_recoil_red=cfg.get("overheat_recoil_red", 0.0),
        )
    return armors


def load_encounters() -> Dict[str, Dict[str, Any]]:
    raw = load_json("encounters.json")
    return {enc["id"]: enc for enc in raw["encounters"]}


def load_arc_encounters() -> Dict[str, Dict[str, Any]]:
    raw = load_json("arc_encounters.json")
    return {enc["id"]: enc for enc in raw["encounters"]}
