"""Data schemas and JSON loaders for DELUTOPIA combat simulator."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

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
    applies_status: Optional[str] = None
    clears_status: Optional[str] = None
    deterministic_hit: bool = False


@dataclass
class StatusEffect:
    id: str
    rounds_left: int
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
    overheat_lock_rounds: int = 0
    joint_stress: int = 0
    wear: int = 100
    latch_engaged: bool = False
    built_in_latch: bool = False
    weak_tech: bool = False
    is_part_unit: bool = False
    clears_auth_lock_on_death: bool = False
    parts: Dict[str, PartState] = field(default_factory=dict)
    statuses: Dict[str, StatusEffect] = field(default_factory=dict)
    script: List[Dict[str, Any]] = field(default_factory=list)
    # Per-round transient flags
    main_actions_used: int = 0
    reactions_used: int = 0
    max_reactions: int = 1
    guard_mult_active: float = 1.0
    counter_stance_active: bool = False
    counter_consumed: bool = False
    anchor_split_target: Optional[str] = None
    staggered: bool = False
    stagger_skip_done: bool = False
    discharged_prewar_this_round: bool = False
    sync_active: bool = False
    sync_partner: Optional[str] = None
    sync_cooldown: int = 0

    @property
    def alive(self) -> bool:
        return self.hp > 0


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
    chain: int = 0
    chain_gained_this_round: int = 0
    round_num: int = 0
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
            applies_status=cfg.get("applies_status"),
            clears_status=cfg.get("clears_status"),
            deterministic_hit=cfg.get("deterministic_hit", False),
        )
    return skills


def load_equipment() -> Dict[str, Any]:
    raw = load_json("equipment.json")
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
        )
    return {
        "weapons": weapons,
        "modules_slot3": raw["modules_slot3"],
        "upgrade_ratios": raw["upgrade_ratios"],
        "upgrade_costs_by_line": raw["upgrade_costs_by_line"],
    }


def load_encounters() -> Dict[str, Dict[str, Any]]:
    raw = load_json("encounters.json")
    return {enc["id"]: enc for enc in raw["encounters"]}
