"""Deterministic combat engine, strict ObjectiveState validator & state-based enemy AI (3d.2b-1)."""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional, Tuple

from .enemy_ai import instantiate_enemy, load_enemy_templates, select_enemy_action
from .schemas import (
    ActionLogEntry,
    AuditIssue,
    BattleState,
    ObjectiveState,
    PartState,
    Skill,
    Stats,
    StatusEffect,
    UnitState,
    load_equipment,
    load_skills,
)

RIGGING_SKILLS = {"brace_hook_kors", "hold_heat_kors", "clamp_lock_clean"}


def calc_eva(agi: int) -> int:
    return min(25, math.floor(agi * 0.35))


def calc_hit_pct(base_acc: int, atk_foc: int, atk_agi: int, def_agi: int, utopia_bonus: bool = False) -> int:
    eva = calc_eva(def_agi)
    raw = base_acc + (5 if utopia_bonus else 0) + math.floor(atk_foc * 0.5 + atk_agi * 0.25) - eva
    return max(75, min(100, raw))


def calc_crit_pct(foc: int) -> float:
    return max(5.0, min(45.0, 5.0 + foc * 0.6))


def calc_status_res(res: int, flat_bonus: int = 0, dream_bonus: int = 0, in_dream: bool = False) -> int:
    """Offline gear is NOT auto-immune to DREAM; RES + passives + Analog Tape apply."""
    bonus = flat_bonus + (dream_bonus if in_dream else 0)
    cap = 85 if (in_dream and dream_bonus > 0) else 75
    return min(cap, math.floor(res * 1.2) + bonus)


def calc_apply_pct(
    base_pct: int,
    atk_tec: int,
    def_res: int,
    guarding: bool = False,
    flat_bonus: int = 0,
    dream_bonus: int = 0,
    in_dream: bool = False,
) -> int:
    sres = calc_status_res(def_res, flat_bonus=flat_bonus, dream_bonus=dream_bonus, in_dream=in_dream)
    raw = base_pct + math.floor(atk_tec * 0.8) - sres
    clamped = max(10, min(95, raw))
    return clamped // 2 if guarding else clamped


def calc_stb_damage(base_stb: int, primary_stat: int, foc: int, stb_mult: float = 1.0, flat_bonus: int = 0) -> int:
    return math.floor((base_stb + primary_stat * 0.5 + foc * 0.25) * stb_mult) + flat_bonus


def calc_damage(
    primary_stat: int,
    wpn_val: int,
    skill_mult: float,
    defense: int,
    pen: float,
    mods: float,
    variance: float,
    floor_min: int = 8,
) -> int:
    eff_def = math.floor(defense * (1.0 - pen))
    raw = ((primary_stat * 2 + wpn_val) * skill_mult - eff_def) * mods * variance
    return max(floor_min, math.floor(raw))


def calc_overdrive_damage(
    stat1: int,
    stat2: int,
    wpn1: int,
    wpn2: int,
    defense: int,
    pen_max: float,
    mods: float,
    variance: float,
) -> int:
    atk_od = (stat1 + stat2) * 1.6 + (wpn1 + wpn2) * 0.8
    eff_def = math.floor(defense * (1.0 - pen_max))
    raw = (atk_od * 1.5 - eff_def) * mods * variance
    return max(20, math.floor(raw))


def calc_effective_tp_cost(base_cost: int, flat_reduction: int, pct_mult: float = 1.0) -> int:
    """Enforce §6.2 Hard Stacking Cap: max -10 flat TP reduction and 10 TP floor for non-zero skills."""
    if base_cost <= 0:
        return 0
    capped_flat = min(10, max(0, flat_reduction))
    reduced = math.floor(max(0, base_cost - capped_flat) * pct_mult)
    return max(10, reduced)


def calc_prewar_heat_and_pen(
    unit: UnitState,
    using_prewar_slot3: bool,
    skill_pen: float,
    modules_db: Dict[str, Any],
    is_skill_attack: bool = True,
) -> Tuple[int, float, int]:
    """Unified Khe 1 Pre-War + Khe 3 Pre-War interaction & §6.2 Heat reduction cap."""
    bonus_wpn = 0
    pen_k1 = unit.prewar_khe1_pen if is_skill_attack else 0.0
    heat_k1 = unit.prewar_khe1_heat if is_skill_attack else 0
    pen_k3 = 0.0
    heat_k3 = 0

    if using_prewar_slot3 and unit.slot3 and unit.slot3 in modules_db:
        mod = modules_db[unit.slot3]
        bonus_wpn = mod.get("bonus_wpn", 0)
        pen_k3 = mod.get("pen", 0.0)
        heat_k3 = mod.get("base_heat", 40)

    if pen_k1 > 0.0 and pen_k3 > 0.0:
        eff_pen = min(0.45, max(pen_k1, pen_k3) + 0.05)
        raw_heat = heat_k1 + 10
    else:
        eff_pen = min(0.45, max(skill_pen, pen_k1, pen_k3))
        raw_heat = heat_k1 if heat_k1 > 0 else heat_k3

    if raw_heat <= 0:
        return bonus_wpn, eff_pen, 0

    flat_red = min(20, max(0, unit.heat_reduction_flat))
    tec_red = min(15, (unit.stats.tec // 10) * 3)
    total_red = min(35, flat_red + tec_red)
    eff_heat = max(10, raw_heat - total_red)
    return bonus_wpn, eff_pen, eff_heat


def effective_wpn(
    unit: UnitState,
    auth_lock_active: bool,
    using_prewar_slot3: bool,
    modules_db: Dict[str, Any],
    skill_pen: float = 0.0,
    is_skill_attack: bool = True,
) -> Tuple[int, float, int]:
    """Return (effective_wpn, effective_pen, heat_gain) respecting Auth Lock, Wear, Latch, and Pre-War."""
    base = unit.wpn
    if unit.line == "OFFLINE" and unit.wear < 20:
        base = math.floor(base * 0.85)
    elif unit.line == "UTOPIA" and auth_lock_active:
        if unit.built_in_latch:
            base = math.floor(base * 0.85)
        elif unit.latch_engaged:
            base = math.floor(base * unit.utopia_latch_retention)
        else:
            base = math.floor(base * 0.50)

    bonus_w, pen, heat = calc_prewar_heat_and_pen(unit, using_prewar_slot3, skill_pen, modules_db, is_skill_attack)
    return base + bonus_w, pen, heat


class CombatSimulator:
    """Runs DELUTOPIA encounters (hand-typed regression fixtures OR real-build dynamic encounters)."""

    def __init__(self, mode: str = "standard", seed: Optional[int] = None) -> None:
        if mode not in ("standard", "adverse", "seeded_rng"):
            raise ValueError(f"Unsupported mode: {mode}")
        self.mode = mode
        self.seed = seed
        self.rng = random.Random(seed) if mode == "seeded_rng" else None
        self.skills_db: Dict[str, Skill] = load_skills()
        self.equip_db: Dict[str, Any] = load_equipment()
        self.modules_db: Dict[str, Any] = self.equip_db["modules_slot3"]
        self.enemy_templates: Dict[str, Dict[str, Any]] = load_enemy_templates()

    def _variance(self, attacker_side: str) -> float:
        if self.mode == "standard":
            return 1.00
        if self.mode == "adverse":
            return 0.95 if attacker_side == "player" else 1.05
        assert self.rng is not None
        return round(self.rng.uniform(0.95, 1.05), 4)

    def _roll_crit(self, unit: UnitState) -> float:
        if self.mode != "seeded_rng":
            return 1.0
        assert self.rng is not None
        return 1.40 if (self.rng.random() * 100.0) < calc_crit_pct(unit.stats.foc) else 1.0

    def _roll_hit(self, skill: Skill, attacker: UnitState, defender: UnitState) -> bool:
        if skill.deterministic_hit or self.mode != "seeded_rng":
            return True
        assert self.rng is not None
        hit = calc_hit_pct(95, attacker.stats.foc, attacker.stats.agi, defender.stats.agi, attacker.line == "UTOPIA")
        return (self.rng.random() * 100.0) < hit

    def _roll_status_apply(self, state: BattleState, status_id: str, base_pct: int, attacker: UnitState, defender: UnitState) -> bool:
        if status_id in defender.status_immunity and state.round_num <= defender.status_immunity[status_id]:
            return False
        if base_pct >= 100 and self.mode != "seeded_rng":
            return True
        guarding = defender.guard_mult_active < 1.0
        flat_b = defender.status_res_flat_bonus + (10 if (defender.indep1_active and not defender.sync_active) else 0)
        pct = calc_apply_pct(
            base_pct,
            attacker.stats.tec,
            defender.stats.res,
            guarding=guarding,
            flat_bonus=flat_b,
            dream_bonus=defender.dream_status_res_bonus,
            in_dream=state.is_dream,
        )
        if self.mode == "seeded_rng":
            assert self.rng is not None
            return (self.rng.random() * 100.0) < pct
        return pct >= 50

    def _effective_primary_stat(self, unit: UnitState, is_tech: bool) -> int:
        val = unit.stats.tec if is_tech else unit.stats.pwr
        if unit.overheat_active_rounds > 0:
            val = math.floor(val * 0.85)
        return val

    def _effective_pdef_for_hit(self, unit: UnitState) -> int:
        pdef = unit.pdef
        if unit.guard_pdef_bonus_pct > 0.0 and (unit.guard_mult_active < 1.0 or unit.anchor_split_target is not None):
            pdef = math.floor(pdef * (1.0 + unit.guard_pdef_bonus_pct))
        return pdef

    def _can_use_reaction(self, unit: UnitState, is_defensive: bool) -> bool:
        if is_defensive and unit.defensive_capstone_rounds > 0:
            return (unit.reactions_used + unit.defensive_reactions_used) < 2 and unit.defensive_reactions_used < 2
        return unit.reactions_used < 1

    def _consume_reaction(self, state: BattleState, unit: UnitState, is_defensive: bool, label: str) -> None:
        if not self._can_use_reaction(unit, is_defensive):
            self._audit(
                state,
                "ACTION_BUDGET_EXCEEDED",
                f"{unit.id} exceeded Reaction cap on {label} (defensive={is_defensive}, capstone_r={unit.defensive_capstone_rounds})",
            )
        if is_defensive and unit.reactions_used >= 1 and unit.defensive_capstone_rounds > 0:
            unit.defensive_reactions_used += 1
        else:
            unit.reactions_used += 1

    def build_state(self, encounter: Dict[str, Any], party_override: Optional[List[UnitState]] = None) -> BattleState:
        units: Dict[str, UnitState] = {}
        if party_override is not None:
            for u in party_override:
                units[u.id] = u
        else:
            for p in encounter["party"]:
                st = Stats(p["vit"], p["pwr"], p["agi"], p["tec"], p["res"], p["foc"])
                units[p["id"]] = UnitState(
                    id=p["id"],
                    name=p["name"],
                    side="player",
                    level=p["level"],
                    max_hp=p["hp"],
                    hp=p["hp"],
                    init=p["init"],
                    stats=st,
                    pdef=p["pdef"],
                    tdef=p["tdef"],
                    wpn=p["wpn"],
                    line=p.get("line", "OFFLINE"),
                    slot3=p.get("slot3"),
                    tp=p.get("tp", 30),
                    wear=p.get("wear", 100),
                    latch_engaged=p.get("latch_engaged", False),
                    built_in_latch=p.get("built_in_latch", False),
                    prewar_khe1_pen=p.get("prewar_khe1_pen", 0.0),
                    prewar_khe1_heat=p.get("prewar_khe1_heat", 0),
                    dream_status_res_bonus=p.get("dream_status_res_bonus", 0),
                )

        for e in encounter.get("enemies", []):
            if "template_id" in e:
                eu = instantiate_enemy(e["template_id"], level=e.get("level"), instance_id=e.get("id"))
                units[eu.id] = eu
                continue
            st = Stats(
                e.get("vit", 10),
                e.get("pwr", 10),
                e.get("init", 10),
                e.get("tec", 10),
                e.get("res", 10),
                e.get("foc", 10),
            )
            parts: Dict[str, PartState] = {}
            for pt in e.get("parts", []):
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
            units[e["id"]] = UnitState(
                id=e["id"],
                name=e["name"],
                side="enemy",
                level=e.get("level", 1),
                max_hp=e["hp"],
                hp=e["hp"],
                init=e["init"],
                stats=st,
                pdef=e["pdef"],
                tdef=e["tdef"],
                wpn=e["wpn"],
                max_stb=e.get("stb", 50),
                stb=e.get("stb", 50),
                weak_tech=e.get("weak_tech", False),
                is_part_unit=e.get("is_part_unit", False),
                clears_auth_lock_on_death=e.get("clears_auth_lock_on_death", False),
                ontology=e.get("ontology", "human_non_lethal"),
                parts=parts,
                script=e.get("script", []),
            )

        obj_cfg = encounter.get("objective_config", {"type": "all_enemies_down"})
        obj = ObjectiveState(obj_type=obj_cfg["type"])
        return BattleState(
            encounter_id=encounter["id"],
            title=encounter["title"],
            mode=self.mode,
            seed=self.seed,
            is_dream=encounter.get("is_dream", False),
            auth_lock_active=encounter.get("auth_lock_active", False),
            units=units,
            objective=obj,
        )

    def _audit(self, state: BattleState, code: str, message: str) -> None:
        state.audit_issues.append(AuditIssue(state.round_num, code, message))

    def _add_chain(self, state: BattleState, delta: int) -> None:
        if delta <= 0:
            return
        allowed = min(delta, 2 - state.chain_gained_this_round)
        if allowed > 0:
            state.chain = min(3, state.chain + allowed)
            state.chain_gained_this_round += allowed
        if state.chain > 3 or state.chain_gained_this_round > 2:
            self._audit(state, "CHAIN_CAP_VIOLATION", f"Chain={state.chain}, gained={state.chain_gained_this_round}")

    def _spend_tp(self, state: BattleState, unit: UnitState, cost: int, action_label: str) -> bool:
        if cost <= 0:
            return True
        if unit.tp < cost:
            self._audit(state, "NEGATIVE_TP", f"{unit.id} tried {action_label} costing {cost} TP with only {unit.tp} TP")
            unit.tp -= cost
            return False
        unit.tp -= cost
        return True

    def _gain_tp(self, unit: UnitState, amount: int) -> None:
        if amount > 0:
            unit.tp = min(100, unit.tp + amount)

    def _validate_and_record_objective(
        self,
        state: BattleState,
        event: str,
        actor: UnitState,
        skill: Skill,
        target_ref: str,
        action_succeeded: bool,
    ) -> None:
        """Strictly validate actor, skill, target, timing & order BEFORE recording any objective progress."""
        if not action_succeeded:
            return
        obj = state.objective
        otype = obj.obj_type

        if otype == "dream_solen_debate":
            if event == "anchor_cleared":
                if actor.id != "lyra" or skill.id != "magnetic_anchor":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", f"{actor.id}/{skill.id} cannot trigger anchor_cleared")
                    return
                obj.flags["anchor_cleared"] = True
            elif event == "debate_step":
                if actor.id != "lyra" or skill.id != "objective_action" or target_ref != "solen":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", f"Only Lyra objective_action on solen advances debate")
                    return
                if not obj.flags.get("anchor_cleared", False):
                    self._audit(state, "INVALID_OBJECTIVE_ORDER", "Cannot advance DREAM debate before clearing Mỏ Neo")
                    return
                obj.counters["debate_step"] = obj.counters.get("debate_step", 0) + 1
            elif event == "page4_presented":
                if actor.id != "lyra" or skill.id != "objective_action" or target_ref != "solen":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", "Only Lyra can present Page 4 to Solen")
                    return
                if obj.counters.get("debate_step", 0) < 3:
                    self._audit(state, "INVALID_OBJECTIVE_ORDER", f"Cannot present Page 4 before 3/3 debate (at {obj.counters.get('debate_step', 0)}/3)")
                    return
                obj.flags["page4_presented"] = True
            elif event == "emergency_exit_triggered":
                if not obj.flags.get("page4_presented", False):
                    self._audit(state, "INVALID_OBJECTIVE_ORDER", "Cannot trigger Emergency Exit victory before Page 4")
                    return
                obj.flags["emergency_exit_triggered"] = True
            return

        if otype == "kors_foundry":
            if event == "furnace_heat_held":
                if actor.id != "orin" or skill.id not in ("hold_heat_kors", "clamp_lock_clean"):
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", f"{actor.id}/{skill.id} cannot hold furnace heat")
                    return
                obj.counters["furnace_heat_held"] = obj.counters.get("furnace_heat_held", 0) + 1
            elif event == "edda_cabinet_step":
                if actor.id != "lyra" or skill.id != "objective_action":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", f"Only Lyra objective_action isolates Edda cabinet")
                    return
                obj.counters["edda_cabinet_step"] = obj.counters.get("edda_cabinet_step", 0) + 1
            elif event == "quota_voucher_shown":
                if skill.id != "objective_action":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", "Quota voucher requires objective_action")
                    return
                obj.flags["quota_voucher_shown"] = True
            elif event == "crane_hook_braced":
                if actor.id != "orin" or skill.id != "brace_hook_kors":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", "Only Orin brace_hook_kors can brace crane hook")
                    return
                obj.flags["crane_hook_braced"] = True
            elif event == "safety_draft_placed":
                if actor.id != "lyra" or skill.id not in ("objective_action", "clean_detach_action"):
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", "Only Lyra places safety draft")
                    return
                obj.flags["safety_draft_placed"] = True
            elif event == "kors_frame_cut":
                if actor.id != "kael" or skill.id not in ("cover_guard", "objective_action") or state.round_num < 5:
                    self._audit(state, "INVALID_OBJECTIVE_ORDER", "Only Kael in C04 (V5+) cuts Kors frame circuit")
                    return
                obj.flags["kors_frame_cut"] = True
            elif event == "kors_pin_pulled":
                if actor.id != "orin" or skill.id != "objective_action" or not obj.flags.get("kors_frame_cut", False):
                    self._audit(state, "INVALID_OBJECTIVE_ORDER", "Cannot pull Kors shoulder pin before Kael cuts frame circuit")
                    return
                obj.flags["kors_pin_pulled"] = True
            return

        if otype == "argus_extraction":
            if event == "rin_escort_step":
                if skill.id not in ("objective_action", "cover_guard"):
                    self._audit(
                        state,
                        "INVALID_OBJECTIVE_EVENT",
                        f"{actor.id} cannot advance Rin escort with offensive skill {skill.id}",
                    )
                    return
                obj.counters["rin_escort_step"] = obj.counters.get("rin_escort_step", 0) + 1
            elif event == "steel_door_unlocked":
                supp = state.units.get("suppressor")
                if actor.id != "lyra" or skill.id != "objective_action":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", "Only Lyra objective_action unlocks steel door")
                    return
                if supp is not None and supp.alive:
                    self._audit(state, "INVALID_OBJECTIVE_ORDER", "Cannot unlock steel door while Seed Suppressor is active")
                    return
                obj.flags["steel_door_unlocked"] = True
            elif event == "witness_extracted":
                if not obj.flags.get("steel_door_unlocked", False) or obj.counters.get("rin_escort_step", 0) < 3:
                    self._audit(state, "INVALID_OBJECTIVE_ORDER", "Cannot extract witness before steel door unlocked & Rin 3/3")
                    return
                obj.flags["witness_extracted"] = True
            return

        if otype == "dream_rescue_choir":
            if event == "harmonic_split_step":
                if actor.id != "lyra" or skill.id != "harmonic_split":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", "Only Lyra harmonic_split rescues The Choir")
                    return
                obj.counters["harmonic_split_step"] = obj.counters.get("harmonic_split_step", 0) + 1
            return

        if otype == "dream_witness":
            if event == "perspective_observed":
                if skill.id != "perspective_shift":
                    self._audit(state, "INVALID_OBJECTIVE_EVENT", "Perspective shift requires perspective_shift skill")
                    return
                if actor.id not in obj.perspectives_seen:
                    obj.perspectives_seen.append(actor.id)
            return

    def _check_part_integrity(self, state: BattleState, part: PartState, before_hp: int, skill: Skill) -> None:
        if (skill.clean_detach or skill.non_destructive) and part.part_hp < before_hp:
            self._audit(
                state,
                "CLEAN_DETACH_PART_DAMAGE",
                f"Skill {skill.id} ([TÁCH SẠCH/PHI PHÁ HỦY]) damaged {part.id} Part HP {before_hp}->{part.part_hp}",
            )

    def _log(
        self,
        state: BattleState,
        phase: str,
        actor: UnitState,
        action: str,
        target: str,
        detail: str,
        hp_before: int,
        tp_before: int,
    ) -> None:
        state.logs.append(
            ActionLogEntry(
                round_num=state.round_num,
                phase=phase,
                actor_id=actor.id,
                actor_init=actor.init,
                action=action,
                target=target,
                detail=detail,
                hp_before=hp_before,
                hp_after=actor.hp,
                tp_before=tp_before,
                tp_after=actor.tp,
                chain=state.chain,
                heat=actor.heat,
                joint_stress=actor.joint_stress,
                statuses=sorted(actor.statuses.keys()),
            )
        )

    def _effective_tdef(self, unit: UnitState, part: Optional[PartState] = None) -> int:
        base = part.tdef if part is not None else unit.tdef
        if "exposed_circuit" in unit.statuses:
            return math.floor(base * 0.75)
        return base

    def _apply_heat(self, state: BattleState, unit: UnitState, heat_gain: int) -> str:
        if heat_gain <= 0:
            return ""
        unit.heat += heat_gain
        if unit.heat > unit.heat_cap:
            recoil_pct = max(0.04, 0.12 - unit.overheat_recoil_red)
            recoil = math.floor(unit.max_hp * recoil_pct)
            unit.hp = max(0, unit.hp - recoil)
            unit.overheat_active_rounds = 1
            unit.overheat_applied_round = state.round_num
            unit.statuses["overheated"] = StatusEffect("overheated", 1, state.round_num, group="overheat", source="heat")
            unit.heat = 50
            return f" [QUÁ NHIỆT! -{recoil} HP, khóa Khe 3 & -15% PWR/TEC suốt vòng kế]"
        return f" (Heat {unit.heat}%)"

    def _cool_heat(self, unit: UnitState) -> None:
        if unit.heat > 0:
            unit.heat = max(0, unit.heat - 25)

    def _resolve_target(self, state: BattleState, target_ref: str) -> Tuple[UnitState, Optional[PartState]]:
        if ":" in target_ref:
            uid, pid = target_ref.split(":", 1)
            unit = state.units[uid]
            return unit, unit.parts[pid]
        return state.units[target_ref], None

    def _execute_player_command(self, state: BattleState, cmd: Dict[str, Any]) -> None:
        actor = state.units[cmd["actor"]]
        if not actor.alive:
            return

        if actor.main_actions_used >= 1:
            self._audit(state, "ACTION_BUDGET_EXCEEDED", f"{actor.id} used >1 Main Action in V{state.round_num}")
        actor.main_actions_used += 1

        skill = self.skills_db[cmd["skill"]]
        hp_before, tp_before = actor.hp, actor.tp

        # Enforce learned-skill validation on built_from_profile units!
        if actor.built_from_profile and skill.id not in actor.unlocked_skills:
            self._audit(state, "UNLEARNED_SKILL_USED", f"{actor.id} used unlearned skill {skill.id}")

        # Track repeated skill usage for The Echo AI
        if actor.last_skill_used == skill.id:
            state.last_repeated_actor_id = actor.id
        actor.last_skill_used = skill.id

        # Skill cooldown check
        if actor.skill_cooldowns.get(skill.id, 0) > 0:
            self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"{actor.id} used {skill.id} while on cooldown ({actor.skill_cooldowns[skill.id]}r)")

        # Inherited terminal audit
        if skill.uses_inherited_terminal:
            if actor.id != "seraphine":
                if actor.slot3 != "inherited_terminal":
                    self._audit(
                        state,
                        "INVALID_EQUIPMENT_OR_STATE",
                        f"{actor.id} used {skill.id} without inherited_terminal mounted in Slot 3",
                    )
                if actor.id not in state.inherited_terminal_users:
                    state.inherited_terminal_users.append(actor.id)
                if len(state.inherited_terminal_users) > 1:
                    self._audit(
                        state,
                        "INVALID_EQUIPMENT_OR_STATE",
                        f"Multiple units used single Inherited Terminal in one encounter: {state.inherited_terminal_users}",
                    )

        # Heavy action Joint Stress check (Orin T4 active makes defensive rigging cost 0 JS!)
        is_heavy_eff = skill.is_heavy and not (actor.defensive_capstone_rounds > 0 and skill.domain in ("defend", "objective"))
        if is_heavy_eff:
            if actor.joint_stress >= 2:
                self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"{actor.id} used heavy skill {skill.id} while JS=2/2")
            actor.joint_stress += 1
        elif skill.resets_js or cmd.get("resets_js_assist") or (
            actor.id == "orin" and skill.uses_inherited_terminal
        ):
            actor.joint_stress = 0

        if skill.uses_prewar_slot3 and actor.overheat_active_rounds > 0:
            self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"{actor.id} discharged Pre-War Slot 3 while locked by Overheat")

        # Automatic TP reduction for built_from_profile units (NO command flag required!)
        if actor.built_from_profile or cmd.get("apply_tp_reduction"):
            flat_tp_red = actor.tp_cost_flat_red + (actor.rigging_tp_red if skill.id in RIGGING_SKILLS else 0)
            eff_tp_cost = calc_effective_tp_cost(skill.tp_cost, flat_tp_red)
        else:
            eff_tp_cost = skill.tp_cost
        self._spend_tp(state, actor, eff_tp_cost, skill.id)

        if skill.cooldown_rounds > 0:
            actor.skill_cooldowns[skill.id] = skill.cooldown_rounds

        if skill.uses_prewar_slot3 or (actor.prewar_khe1_heat > 0 and skill.domain in ("phys", "tech") and skill.tp_cost > 0):
            actor.discharged_prewar_this_round = True

        target_ref = cmd.get("target", "self")
        note = cmd.get("note", "")
        detail_parts: List[str] = []
        action_succeeded = True

        if skill.domain == "defend":
            actor.guard_mult_active = skill.guard_mult
            self._gain_tp(actor, skill.tp_gain)
            if skill.grants_defensive_capstone_rounds > 0:
                actor.defensive_capstone_rounds = skill.grants_defensive_capstone_rounds
                actor.defensive_capstone_applied_round = state.round_num
                detail_parts.append(f"Capstone Phòng thủ ({skill.grants_defensive_capstone_rounds} vòng, max 2 Reaction phòng thủ)")
            else:
                detail_parts.append(f"Guard {skill.guard_mult:.2f}x")
        elif skill.domain == "stance":
            if skill.id == "counter_stance":
                actor.guard_mult_active = skill.guard_mult
                actor.counter_stance_active = True
                actor.counter_consumed = False
                detail_parts.append("Counter Stance (0.65x first hit)")
            elif skill.id == "anchor_split":
                actor.anchor_split_target = target_ref
                detail_parts.append(f"Anchor Brace Split protecting {target_ref}")
        elif skill.domain == "vent":
            self._gain_tp(actor, skill.tp_gain)
            detail_parts.append("Xả Áp Khớp JS->0/2")
        elif skill.domain == "swap":
            self._gain_tp(actor, skill.tp_gain)
            if "new_wpn" in cmd:
                actor.wpn = cmd["new_wpn"]
            if cmd.get("engage_latch"):
                if actor.slot3 != "mech_latch":
                    self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"{actor.id} tried engaging mech_latch without mounting it")
                actor.latch_engaged = True
                detail_parts.append("Bật Chốt Cách Ly Cơ Học (1 Hành động Chính)")
            else:
                detail_parts.append(f"Đổi đầu công tác (Wpn={actor.wpn})")
        elif skill.domain == "objective":
            self._gain_tp(actor, skill.tp_gain)
            if ":" in target_ref:
                t_unit, t_part = self._resolve_target(state, target_ref)
                assert t_part is not None
                if "stb_bonus" in cmd:
                    t_part.stb = max(0, t_part.stb - cmd["stb_bonus"])
                    detail_parts.append(f"{t_part.name} STB={t_part.stb}/{t_part.max_stb}")
                elif skill.clean_detach and (t_part.exposed_rounds > 0 or t_part.locked_breakpoint_rounds > 0):
                    before_php = t_part.part_hp
                    t_part.clean_detached = True
                    self._check_part_integrity(state, t_part, before_php, skill)
                    detail_parts.append(f"TÁCH SẠCH {t_part.name} (Part HP={t_part.part_hp}/{t_part.max_part_hp})")
            detail_parts.append("Objective 100% Hit")
        elif skill.domain == "support":
            if skill.clears_status:
                for u in state.units.values():
                    if u.side == "player":
                        u.statuses.pop(skill.clears_status, None)
                detail_parts.append(f"Giải {skill.clears_status}")
            elif skill.locks_breakpoint_rounds > 0:
                t_unit, t_part = self._resolve_target(state, target_ref)
                assert t_part is not None
                if t_part.exposed_rounds > 0 or t_part.stb == 0:
                    before_php = t_part.part_hp
                    t_part.locked_breakpoint_rounds = skill.locks_breakpoint_rounds
                    t_part.locked_applied_round = state.round_num
                    self._check_part_integrity(state, t_part, before_php, skill)
                    self._add_chain(state, skill.chain_gain)
                    detail_parts.append(
                        f"Khóa Điểm Ngắt {t_part.name} ({skill.locks_breakpoint_rounds} vòng, Part HP={t_part.part_hp})"
                    )
                else:
                    action_succeeded = False
                    self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"mark_breakpoint on non-exposed {t_part.id}")
            elif skill.id == "harmonic_split":
                detail_parts.append(f"Tách Âm Vực trên {target_ref} (giải cứu ý thức)")
            elif skill.id == "perspective_shift":
                detail_parts.append(f"Hoán đổi góc nhìn ({actor.name}) trên {target_ref}")
            elif skill.uses_inherited_terminal:
                detail_parts.append(f"Kế thừa {skill.name} trên {target_ref}")
        elif skill.domain == "clean_detach":
            t_unit, t_part = self._resolve_target(state, target_ref)
            if t_part is not None:
                before_php = t_part.part_hp
                if t_part.exposed_rounds > 0 or t_part.locked_breakpoint_rounds > 0:
                    t_part.clean_detached = True
                    self._check_part_integrity(state, t_part, before_php, skill)
                    detail_parts.append(f"TÁCH SẠCH {t_part.name} (Part HP={t_part.part_hp}/{t_part.max_part_hp})")
                else:
                    action_succeeded = False
                    self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"clean_detach on non-exposed/unlocked {t_part.id}")
            else:
                if t_unit.stb == 0 or t_unit.staggered:
                    t_unit.clean_disabled = True
                    if t_unit.clears_auth_lock_on_death:
                        state.auth_lock_active = False
                    detail_parts.append(f"VÔ HIỆU HÓA PHI PHÁ HỦY {t_unit.name} (HP giữ nguyên {t_unit.hp}/{t_unit.max_hp})")
                else:
                    action_succeeded = False
                    self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"clean_detach on unit {t_unit.id} with STB {t_unit.stb} > 0")
        elif skill.domain == "stb_only":
            t_unit, t_part = self._resolve_target(state, target_ref)
            stb_dmg = calc_stb_damage(skill.base_stb, self._effective_primary_stat(actor, False), actor.stats.foc, skill.stb_mult)
            if t_part is not None:
                before_php = t_part.part_hp
                t_part.stb = max(0, t_part.stb - stb_dmg)
                if t_part.stb == 0:
                    t_part.exposed_rounds = 1
                    t_part.exposed_applied_round = state.round_num
                    self._add_chain(state, 1)
                self._check_part_integrity(state, t_part, before_php, skill)
                detail_parts.append(
                    f"STB -{stb_dmg} -> {t_part.stb}/{t_part.max_stb} (LỘ CHỐT, Part HP={t_part.part_hp}/{t_part.max_part_hp})"
                )
            else:
                t_unit.stb = max(0, t_unit.stb - stb_dmg)
                if t_unit.stb == 0:
                    t_unit.staggered = True
                    t_unit.stagger_skip_done = False
                    self._add_chain(state, 1)
                detail_parts.append(f"STB -{stb_dmg} -> {t_unit.stb}/{t_unit.max_stb} (HP giữ nguyên {t_unit.hp}/{t_unit.max_hp})")
        elif skill.domain in ("phys", "tech"):
            if cmd.get("non_damaging_scene"):
                self._gain_tp(actor, skill.tp_gain)
                detail_parts.append("Hành động đẩy nhịp (+20 TP)")
            else:
                t_unit, t_part = self._resolve_target(state, target_ref)
                state.last_player_attacker_id = actor.id
                self._gain_tp(actor, skill.tp_gain)
                if not self._roll_hit(skill, actor, t_unit):
                    action_succeeded = False
                    detail_parts.append("MISS")
                else:
                    is_skill_atk = skill.tp_cost > 0
                    eff_w, pen, heat_gen = effective_wpn(
                        actor,
                        state.auth_lock_active,
                        skill.uses_prewar_slot3,
                        self.modules_db,
                        skill_pen=skill.pen,
                        is_skill_attack=is_skill_atk,
                    )
                    is_tech = skill.domain == "tech"
                    primary = self._effective_primary_stat(actor, is_tech)
                    defense = self._effective_tdef(t_unit, t_part) if is_tech else (t_part.pdef if t_part else t_unit.pdef)
                    stagger_mod = 1.30 if t_unit.staggered else 1.0
                    counter_next_mod = 1.0 + actor.counter_next_dmg_bonus
                    if actor.counter_next_dmg_bonus > 0.0:
                        actor.counter_next_dmg_bonus = 0.0
                    crit_mod = self._roll_crit(actor)
                    dmg = calc_damage(
                        primary,
                        eff_w,
                        skill.skill_mult,
                        defense,
                        pen,
                        stagger_mod * crit_mod * counter_next_mod,
                        self._variance("player"),
                    )
                    heat_msg = self._apply_heat(state, actor, heat_gen)
                    stb_flat = actor.tech_stb_bonus if is_tech else 0
                    stb_dmg = calc_stb_damage(skill.base_stb, primary, actor.stats.foc, skill.stb_mult, flat_bonus=stb_flat)
                    if t_part is not None:
                        before_php = t_part.part_hp
                        if not (skill.clean_detach or skill.non_destructive):
                            t_part.part_hp = max(0, t_part.part_hp - dmg)
                        self._check_part_integrity(state, t_part, before_php, skill)
                        t_part.stb = max(0, t_part.stb - stb_dmg)
                        if t_part.stb == 0 and t_part.exposed_rounds == 0:
                            t_part.exposed_rounds = 1
                            t_part.exposed_applied_round = state.round_num
                        detail_parts.append(f"{dmg} DMG vào {t_part.name} (Part HP {t_part.part_hp}/{t_part.max_part_hp}, STB {t_part.stb}){heat_msg}")
                        if is_tech and t_part.weak_tech and skill.weak_tp_bonus:
                            self._gain_tp(actor, skill.weak_tp_bonus)
                            self._add_chain(state, 1)
                        if t_part.part_hp == 0 and not t_part.broken:
                            t_part.broken = True
                            if t_unit.ontology == "living_architecture" or t_unit.ontology == "biomech_machine":
                                state.objective.infrastructure_damage += 1
                            if t_part.staggers_owner_on_break:
                                t_unit.staggered = True
                                t_unit.stagger_skip_done = False
                                self._add_chain(state, 2)
                                detail_parts.append("-> PHÁ GIÁP & STAGGER!")
                    else:
                        # Living consciousness 1 HP safety floor against accidental lethal damage!
                        if t_unit.ontology == "living_consciousness":
                            t_unit.hp = max(1, t_unit.hp - dmg)
                            detail_parts.append(f"{dmg} DMG (khóa an toàn 1 HP ý thức sống -> {t_unit.hp}/{t_unit.max_hp}){heat_msg}")
                        else:
                            t_unit.hp = max(0, t_unit.hp - dmg)
                            if t_unit.hp == 0 and t_unit.ontology == "occupied_machine":
                                state.objective.civilian_loss += 1
                                state.objective.narrative_consequences.append("occupied_machine_worker_killed")
                            detail_parts.append(f"{dmg} DMG vào {t_unit.name} (HP {t_unit.hp}/{t_unit.max_hp}){heat_msg}")
                        t_unit.stb = max(0, t_unit.stb - stb_dmg)
                        if is_tech and t_unit.weak_tech and skill.weak_tp_bonus:
                            self._gain_tp(actor, skill.weak_tp_bonus)
                            self._add_chain(state, 1)
                        if skill.applies_status and self._roll_status_apply(state, skill.applies_status, skill.status_base_pct, actor, t_unit):
                            t_unit.statuses[skill.applies_status] = StatusEffect(
                                skill.applies_status, 2, state.round_num, group="window", source=actor.id
                            )
                        if t_unit.hp == 0 and t_unit.clears_auth_lock_on_death:
                            state.auth_lock_active = False
                            detail_parts.append("-> MỞ KHÓA 100% UTOPIA!")
                        if t_unit.stb == 0 and not t_unit.staggered and t_unit.alive:
                            t_unit.staggered = True
                            t_unit.stagger_skip_done = False
                            self._add_chain(state, 1)
        elif skill.domain == "overdrive_phys":
            partner = state.units[cmd["partner"]]
            t_unit, _ = self._resolve_target(state, target_ref)
            if state.chain < skill.chain_cost:
                self._audit(state, "CHAIN_CAP_VIOLATION", f"Overdrive requires {skill.chain_cost} Chain, have {state.chain}")
            state.chain = max(0, state.chain - skill.chain_cost)
            self._spend_tp(state, partner, skill.partner_tp_cost, f"{skill.id}(partner)")
            # Overdrive is OFFENSIVE reaction -> NEVER allowed to use defensive Capstone's 2nd reaction!
            self._consume_reaction(state, partner, is_defensive=False, label="Overdrive")
            actor.discharged_prewar_this_round = True
            partner.discharged_prewar_this_round = True
            w1, pen1, h1 = effective_wpn(actor, state.auth_lock_active, True, self.modules_db)
            w2, pen2, h2 = effective_wpn(partner, state.auth_lock_active, True, self.modules_db)
            stagger_mod = 1.30 if t_unit.staggered else 1.0
            dmg = calc_overdrive_damage(
                self._effective_primary_stat(actor, False),
                self._effective_primary_stat(partner, False),
                w1,
                w2,
                t_unit.pdef,
                max(pen1, pen2),
                stagger_mod * self._roll_crit(actor),
                self._variance("player"),
            )
            if t_unit.ontology == "living_consciousness":
                t_unit.hp = max(1, t_unit.hp - dmg)
            else:
                t_unit.hp = max(0, t_unit.hp - dmg)
                if t_unit.hp == 0 and t_unit.ontology == "occupied_machine":
                    state.objective.civilian_loss += 1
            h_msg1 = self._apply_heat(state, actor, h1)
            h_msg2 = self._apply_heat(state, partner, h2)
            detail_parts.append(f"OVERDRIVE ({actor.name}+{partner.name}): {dmg} DMG -> {t_unit.name} HP {t_unit.hp}/{t_unit.max_hp}{h_msg1}{h_msg2}")

        # Validate & record objective events ONLY AFTER action succeeds!
        if "obj_event" in cmd:
            self._validate_and_record_objective(state, cmd["obj_event"], actor, skill, target_ref, action_succeeded)
        for ev in cmd.get("obj_events", []):
            self._validate_and_record_objective(state, ev, actor, skill, target_ref, action_succeeded)

        if note:
            detail_parts.append(f"[{note}]")
        self._log(state, "PLAYER", actor, skill.name, target_ref, " | ".join(detail_parts), hp_before, tp_before)

        if "followup" in cmd:
            fu = cmd["followup"]
            f_actor = state.units[fu["actor"]]
            f_skill = self.skills_db[fu["skill"]]
            t_unit, _ = self._resolve_target(state, target_ref)
            if t_unit.alive:
                if state.chain < f_skill.chain_cost:
                    self._audit(state, "CHAIN_CAP_VIOLATION", f"Follow-up needs {f_skill.chain_cost} Chain, have {state.chain}")
                state.chain = max(0, state.chain - f_skill.chain_cost)
                # Combo Follow-up is OFFENSIVE reaction -> NEVER allowed to use defensive Capstone's 2nd reaction!
                self._consume_reaction(state, f_actor, is_defensive=False, label="ComboFollowup")
                f_hp_b, f_tp_b = f_actor.hp, f_actor.tp
                eff_w, _, _ = effective_wpn(f_actor, state.auth_lock_active, False, self.modules_db, is_skill_attack=False)
                stagger_mod = 1.30 if t_unit.staggered else 1.0
                foc_mod = 1.0 + f_actor.stats.foc * 0.01
                dmg = calc_damage(
                    self._effective_primary_stat(f_actor, True),
                    eff_w,
                    f_skill.skill_mult,
                    self._effective_tdef(t_unit),
                    0.0,
                    stagger_mod * foc_mod * self._roll_crit(f_actor),
                    self._variance("player"),
                )
                if t_unit.ontology == "living_consciousness":
                    t_unit.hp = max(1, t_unit.hp - dmg)
                else:
                    t_unit.hp = max(0, t_unit.hp - dmg)
                self._log(
                    state,
                    "REACTION",
                    f_actor,
                    f_skill.name,
                    target_ref,
                    f"Phối hợp {dmg} DMG -> {t_unit.name} HP {t_unit.hp}/{t_unit.max_hp}",
                    f_hp_b,
                    f_tp_b,
                )

    def _apply_enemy_hit(
        self,
        state: BattleState,
        enemy: UnitState,
        target: UnitState,
        mult: float,
        domain: str = "phys",
        pen: float = 0.0,
        counter_part_id: Optional[str] = None,
        is_dual_sync_hit: bool = False,
        applies_status: Optional[str] = None,
    ) -> str:
        if not target.alive:
            return f"{target.name} đã gục"

        splitter: Optional[UnitState] = None
        for ally in state.units.values():
            if ally.side == "player" and ally.alive and ally.anchor_split_target == target.id and self._can_use_reaction(ally, is_defensive=True):
                splitter = ally
                break

        if splitter is not None:
            self._consume_reaction(state, splitter, is_defensive=True, label="AnchorBraceSplit")
            primary = enemy.stats.tec if domain == "tech" else enemy.stats.pwr
            t_def = target.tdef if domain == "tech" else self._effective_pdef_for_hit(target)
            s_def = splitter.tdef if domain == "tech" else self._effective_pdef_for_hit(splitter)
            dmg_t = calc_damage(primary, enemy.wpn, mult, t_def, pen, 0.50, self._variance("enemy"))
            dmg_s = calc_damage(primary, enemy.wpn, mult, s_def, pen, 0.50, self._variance("enemy"))
            target.hp = max(0, target.hp - dmg_t)
            splitter.hp = max(0, splitter.hp - dmg_s)
            self._gain_tp(target, 10)
            self._gain_tp(splitter, 10)
            return f"San tải 0.50x: {target.name} -{dmg_t} HP, {splitter.name} -{dmg_s} HP"

        guard_mod = target.guard_mult_active
        sync_triggered = False
        if is_dual_sync_hit and target.sync_active and self._can_use_reaction(target, is_defensive=True):
            partner = state.units.get(target.sync_partner or "")
            # Take best (lowest) sync1 guard mult between the pair (no double stacking!)
            guard_mod = min(target.sync1_guard_mult, partner.sync1_guard_mult if partner else 0.70)
            self._consume_reaction(state, target, is_defensive=True, label="DreamSync1")
            sync_triggered = True

        primary = enemy.stats.tec if domain == "tech" else enemy.stats.pwr
        defense = target.tdef if domain == "tech" else self._effective_pdef_for_hit(target)
        dmg = calc_damage(primary, enemy.wpn, mult, defense, pen, guard_mod, self._variance("enemy"))
        target.hp = max(0, target.hp - dmg)
        if dmg > 0:
            self._gain_tp(target, 10)
        if sync_triggered:
            self._gain_tp(target, 15)

        if applies_status and self._roll_status_apply(state, applies_status, 75, enemy, target):
            target.statuses[applies_status] = StatusEffect(applies_status, 1, state.round_num, group="window", source=enemy.id)

        msg = f"{target.name} -{dmg} HP (còn {target.hp}/{target.max_hp})"
        if sync_triggered:
            msg += f" [Đồng nhịp Nấc 1: {guard_mod:.2f}x, +15 TP]"

        if target.counter_stance_active and not target.counter_consumed and target.alive:
            target.counter_consumed = True
            target.guard_mult_active = 1.0
            # Counter-Break deals damage -> OFFENSIVE reaction!
            self._consume_reaction(state, target, is_defensive=False, label="CounterBreak")
            c_skill = self.skills_db["counter_stance"]
            eff_w, _, _ = effective_wpn(target, state.auth_lock_active, False, self.modules_db, is_skill_attack=False)
            foc_mod = 1.0 + target.stats.foc * 0.01
            c_dmg = calc_damage(
                self._effective_primary_stat(target, False),
                eff_w,
                c_skill.counter_mult,
                enemy.pdef,
                0.0,
                foc_mod * self._roll_crit(target),
                self._variance("player"),
            )
            c_stb = calc_stb_damage(c_skill.base_stb, self._effective_primary_stat(target, False), target.stats.foc, c_skill.stb_mult)
            if enemy.ontology == "living_consciousness":
                enemy.hp = max(1, enemy.hp - c_dmg)
            else:
                enemy.hp = max(0, enemy.hp - c_dmg)
            # Kael A-T1 passive (Đọc Nhịp Trễ): +10 TP & +15% next skill damage on successful counter!
            if target.counter_bonus_tp > 0:
                self._gain_tp(target, target.counter_bonus_tp)
                target.counter_next_dmg_bonus = 0.15
            if counter_part_id and counter_part_id in enemy.parts:
                pt = enemy.parts[counter_part_id]
                before_php = pt.part_hp
                pt.stb = max(0, pt.stb - c_stb)
                if pt.stb == 0:
                    pt.exposed_rounds = 1
                    pt.exposed_applied_round = state.round_num
                self._check_part_integrity(state, pt, before_php, c_skill)
                self._add_chain(state, 1)
                c_detail = f"Phản công [PHI PHÁ HỦY] {c_dmg} Body DMG, {pt.name} STB -{c_stb}->{pt.stb} (Part HP={pt.part_hp})"
            else:
                enemy.stb = max(0, enemy.stb - c_stb)
                if enemy.stb == 0 and not enemy.staggered:
                    enemy.staggered = True
                    enemy.stagger_skip_done = False
                self._add_chain(state, 1)
                c_detail = f"Phản công {c_dmg} DMG, STB -{c_stb}->{enemy.stb}" + (" (STAGGER!)" if enemy.staggered else "")
            self._log(state, "REACTION", target, "Phản Công (Counter-Break)", enemy.id, c_detail, target.hp, target.tp)
            msg += f" -> {c_detail}"
        return msg

    def _execute_enemy_turn(self, state: BattleState, enemy: UnitState) -> None:
        if not enemy.alive:
            return
        if enemy.staggered:
            if not enemy.stagger_skip_done:
                enemy.stagger_skip_done = True
                self._log(state, "ENEMY", enemy, "Bị hủy lượt (Stagger)", "-", "Hủy đòn vòng này (vẫn dễ tổn thương tới lượt kế)", enemy.hp, enemy.tp)
                return
            enemy.staggered = False
            enemy.stagger_skip_done = False
            enemy.stb = enemy.max_stb

        hp_b, tp_b = enemy.hp, enemy.tp
        # 1. Dynamic State-Based AI if enemy came from enemies.json template!
        if enemy.template_id:
            dec = select_enemy_action(enemy, state, self.enemy_templates)
            if dec is None or dec.domain == "none":
                self._log(state, "ENEMY", enemy, dec.skill_name if dec else "Idle", "self", dec.telegraph if dec else "-", hp_b, tp_b)
                return
            tpl = self.enemy_templates[enemy.template_id]
            for sk in tpl.get("skills", []):
                if sk["id"] == dec.skill_id and sk.get("cooldown", 0) > 0:
                    enemy.skill_cooldowns[dec.skill_id] = sk["cooldown"]
            details: List[str] = []
            if dec.domain == "self_heal":
                enemy.hp = min(enemy.max_hp, enemy.hp + dec.heal_amount)
                details.append(f"Hồi +{dec.heal_amount} HP -> {enemy.hp}/{enemy.max_hp}")
            else:
                dom = "tech" if dec.domain == "tech" else "phys"
                for tid in dec.target_ids:
                    t = state.units[tid]
                    details.append(self._apply_enemy_hit(state, enemy, t, dec.mult, dom, dec.pen, applies_status=dec.applies_status))
                if dec.self_heat > 0:
                    h_msg = self._apply_heat(state, enemy, dec.self_heat)
                    if h_msg:
                        details.append(h_msg.strip())
            self._log(state, "ENEMY", enemy, dec.skill_name, ",".join(dec.target_ids), " ; ".join(details), hp_b, tp_b)
            return

        # 2. Legacy fixture script execution (for Combat Foundation regression tests)
        step = None
        for entry in enemy.script:
            if entry.get("round") == state.round_num:
                step = entry
                break
        if step is None and enemy.script and "round" not in enemy.script[0]:
            step = enemy.script[0]
        if step is None or step.get("action") == "none":
            return

        act = step["action"]
        details = []
        if act == "phys_attack":
            t = state.units[step["target"]]
            details.append(self._apply_enemy_hit(state, enemy, t, step["mult"], "phys", step.get("pen", 0.0), step.get("counter_part")))
        elif act == "tech_attack":
            t = state.units[step["target"]]
            details.append(self._apply_enemy_hit(state, enemy, t, step["mult"], "tech", step.get("pen", 0.0)))
        elif act == "aoe_phys":
            for u in state.units.values():
                if u.side == "player" and u.alive:
                    details.append(self._apply_enemy_hit(state, enemy, u, step["mult"], "phys", step.get("pen", 0.0)))
        elif act == "multi_attack":
            for sub in step["attacks"]:
                t = state.units[sub["target"]]
                details.append(self._apply_enemy_hit(state, enemy, t, sub["mult"], sub.get("domain", "phys"), sub.get("pen", 0.0)))
        elif act == "dual_tech_attack":
            for tid in step["targets"]:
                t = state.units[tid]
                details.append(self._apply_enemy_hit(state, enemy, t, step["mult"], "tech", 0.0, is_dual_sync_hit=True))

        self._log(state, "ENEMY", enemy, step.get("label", act), str(step.get("target", "party")), " ; ".join(details), hp_b, tp_b)

    def _evaluate_objectives(self, state: BattleState, encounter: Dict[str, Any], is_end_of_script: bool = False) -> Tuple[bool, bool]:
        cfg = encounter.get("objective_config", {"type": "all_enemies_down"})
        obj = state.objective
        otype = cfg["type"]

        if all(not u.alive for u in state.units.values() if u.side == "player"):
            obj.failed_conditions.append("party_wiped")
            return False, True

        if otype == "all_enemies_down":
            won = all(not u.alive for u in state.units.values() if u.side == "enemy")
            obj.tactical_victory = won
            return won, False

        if otype == "protect_target":
            won = all(not u.alive for u in state.units.values() if u.side == "enemy")
            if obj.civilian_loss > 0:
                obj.failed_conditions.append("protected_target_lost")
                return False, True
            obj.tactical_victory = won
            return won, False

        if otype == "time_pressure":
            max_r = cfg.get("max_rounds", 4)
            won = all(not u.alive for u in state.units.values() if u.side == "enemy")
            if won and state.round_num <= max_r:
                obj.tactical_victory = True
                return True, False
            if state.round_num >= max_r and is_end_of_script and not won:
                obj.failed_conditions.append(f"time_limit_exceeded_{max_r}r")
                return False, True
            return False, False

        if otype == "clean_detach_target":
            uid, pid = cfg["clean_part"].split(":")
            u = state.units[uid]
            pt = u.parts[pid]
            if obj.civilian_loss > 0 or (u.ontology == "occupied_machine" and u.hp == 0):
                obj.failed_conditions.append("occupied_worker_killed")
                return False, True
            if pt.broken:
                obj.failed_conditions.append("part_destroyed_instead_of_clean_detach")
                return False, True
            if pt.clean_detached and pt.part_hp == pt.max_part_hp:
                obj.tactical_victory = True
                return True, False
            return False, False

        if otype == "dream_rescue_choir":
            splits = obj.counters.get("harmonic_split_step", 0)
            req = cfg.get("required_splits", 3)
            non_sentient_down = all(
                not u.alive for u in state.units.values() if u.side == "enemy" and u.ontology != "living_consciousness"
            )
            if splits >= req and non_sentient_down:
                obj.tactical_victory = True
                return True, False
            if is_end_of_script and splits < req:
                obj.failed_conditions.append(f"harmonic_splits_incomplete_{splits}/{req}")
            return False, False

        if otype == "dream_witness":
            party_count = sum(1 for u in state.units.values() if u.side == "player")
            if len(obj.perspectives_seen) >= party_count:
                obj.tactical_victory = True
                return True, False
            if is_end_of_script:
                obj.failed_conditions.append(f"perspectives_incomplete_{len(obj.perspectives_seen)}/{party_count}")
            return False, False

        if otype == "kors_foundry":
            if not is_end_of_script:
                return False, False
            uid, pid = cfg["clean_part"].split(":")
            pt = state.units[uid].parts[pid]
            heat_ok = obj.counters.get("furnace_heat_held", 0) >= cfg.get("required_heat_holds", 2)
            hook_ok = obj.flags.get("crane_hook_braced", False)
            pin_ok = obj.flags.get("kors_pin_pulled", False)
            frame_ok = obj.flags.get("kors_frame_cut", False)
            edda_ok = obj.counters.get("edda_cabinet_step", 0) >= 2
            voucher_ok = obj.flags.get("quota_voucher_shown", False)
            clean_ok = pt.clean_detached and pt.part_hp == pt.max_part_hp

            obj.narrative_consequences.clear()
            obj.failed_conditions.clear()
            if not heat_ok:
                obj.failed_conditions.append("furnace_collapsed")
            if not hook_ok:
                obj.failed_conditions.append("crane_hook_dropped")
            if not pin_ok or not frame_ok:
                obj.failed_conditions.append("kors_not_rescued")
            if not clean_ok:
                obj.narrative_consequences.append("kors_spine_damaged_no_clean_detach")
            if not edda_ok:
                obj.narrative_consequences.append("edda_copied_contracts_to_arc_iv")
            if not voucher_ok:
                obj.narrative_consequences.append("quota_voucher_not_presented")

            obj.tactical_victory = heat_ok and hook_ok and pin_ok and frame_ok
            full_clean = obj.tactical_victory and clean_ok and edda_ok and voucher_ok
            if not obj.tactical_victory:
                return False, True
            return full_clean, False

        if otype == "argus_extraction":
            if not is_end_of_script:
                return False, False
            subs_ok = all(not state.units[sid].alive for sid in cfg["required_subsystems"])
            rin_ok = obj.counters.get("rin_escort_step", 0) >= cfg.get("required_rin_steps", 3)
            door_ok = obj.flags.get("steel_door_unlocked", False)
            extracted_ok = obj.flags.get("witness_extracted", False)
            obj.failed_conditions.clear()
            if not subs_ok:
                obj.failed_conditions.append("argus_subsystems_still_active")
            if not rin_ok:
                obj.failed_conditions.append("rin_escort_incomplete")
            if not door_ok:
                obj.failed_conditions.append("steel_door_locked")
            if not extracted_ok:
                obj.failed_conditions.append("witness_not_extracted")
            obj.tactical_victory = subs_ok and rin_ok and door_ok and extracted_ok
            return obj.tactical_victory, False

        if otype == "dream_solen_debate":
            anchor_ok = obj.flags.get("anchor_cleared", False)
            debates_ok = obj.counters.get("debate_step", 0) >= cfg.get("required_debates", 3)
            page4_ok = obj.flags.get("page4_presented", False)
            exit_ok = obj.flags.get("emergency_exit_triggered", False)
            if anchor_ok and debates_ok and page4_ok and exit_ok:
                obj.tactical_victory = True
                return True, False
            if is_end_of_script:
                obj.failed_conditions.clear()
                if not anchor_ok:
                    obj.failed_conditions.append("missing_magnetic_anchor")
                if not debates_ok:
                    obj.failed_conditions.append(f"debate_incomplete_{obj.counters.get('debate_step', 0)}/3")
                if not page4_ok:
                    obj.failed_conditions.append("missing_page4_evidence")
                if not exit_ok:
                    obj.failed_conditions.append("missing_emergency_exit")
            return False, False

        return False, False

    def run_encounter(self, encounter: Dict[str, Any], party_override: Optional[List[UnitState]] = None) -> BattleState:
        state = self.build_state(encounter, party_override=party_override)
        total_rounds = len(encounter["rounds"])

        for r_idx, round_cmds in enumerate(encounter["rounds"], start=1):
            state.round_num = r_idx
            state.chain_gained_this_round = 0
            state.last_repeated_actor_id = None

            for u in state.units.values():
                u.main_actions_used = 0
                u.reactions_used = 0
                u.defensive_reactions_used = 0
                u.guard_mult_active = 1.0
                u.counter_stance_active = False
                u.counter_consumed = False
                u.anchor_split_target = None
                u.discharged_prewar_this_round = False

            player_cmds_by_actor: Dict[str, List[Dict[str, Any]]] = {}
            for cmd in round_cmds:
                if "round_setup" in cmd:
                    rs = cmd["round_setup"]
                    p1, p2 = state.units[cmd["pair"][0]], state.units[cmd["pair"][1]]
                    if rs == "enable_sync_1":
                        if p1.break_sync_cooldown_rounds > 0 or p2.break_sync_cooldown_rounds > 0:
                            self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"Tried enabling Sync in V{r_idx} during Break Sync cooldown")
                        p1.sync_active = p2.sync_active = True
                        p1.sync_partner, p2.sync_partner = p2.id, p1.id
                    elif rs == "break_sync":
                        p1.sync_active = p2.sync_active = False
                        p1.sync_partner = p2.sync_partner = None
                        p1.break_sync_cooldown_rounds = p2.break_sync_cooldown_rounds = 1
                        p1.break_sync_applied_round = p2.break_sync_applied_round = r_idx
                    continue
                actor_id = cmd["actor"]
                player_cmds_by_actor.setdefault(actor_id, []).append(cmd)
                sk = self.skills_db[cmd["skill"]]
                if sk.id == "priority_guard" or cmd.get("priority_defend"):
                    state.units[actor_id].guard_mult_active = sk.guard_mult

            # indep_1 passive fires at start of V2 ONLY if NOT in Sync (checked AFTER round_setup!)
            if r_idx == 2:
                for u in state.units.values():
                    if u.side == "player" and u.alive and u.indep1_active and not u.sync_active:
                        self._gain_tp(u, 10)

            turn_order = sorted(
                [u for u in state.units.values() if u.alive],
                key=lambda u: (-u.init, 0 if u.side == "player" else 1, -u.stats.foc, u.id),
            )

            prev_init = 10**9
            for unit in turn_order:
                if not unit.alive:
                    continue
                if unit.init > prev_init:
                    self._audit(state, "INIT_ORDER_VIOLATION", f"{unit.id} (INIT {unit.init}) acted after INIT {prev_init}")
                prev_init = unit.init

                if unit.side == "player":
                    for cmd in player_cmds_by_actor.get(unit.id, []):
                        self._execute_player_command(state, cmd)
                else:
                    self._execute_enemy_turn(state, unit)

                won, lost = self._evaluate_objectives(state, encounter, is_end_of_script=False)
                if won or lost:
                    break

            # End-of-round unified timer & DoT processing by status group
            for u in state.units.values():
                if not u.discharged_prewar_this_round:
                    self._cool_heat(u)

                if u.overheat_active_rounds > 0 and u.overheat_applied_round < r_idx:
                    if u.alive:
                        dot = math.floor(u.max_hp * 0.08)
                        u.hp = max(0, u.hp - dot)
                    u.overheat_active_rounds -= 1
                    if u.overheat_active_rounds <= 0:
                        u.statuses.pop("overheated", None)

                if u.defensive_capstone_rounds > 0 and u.defensive_capstone_applied_round < r_idx:
                    u.defensive_capstone_rounds -= 1

                if u.break_sync_cooldown_rounds > 0 and u.break_sync_applied_round < r_idx:
                    u.break_sync_cooldown_rounds -= 1

                for sid in list(u.skill_cooldowns.keys()):
                    u.skill_cooldowns[sid] -= 1
                    if u.skill_cooldowns[sid] <= 0:
                        del u.skill_cooldowns[sid]

                expired = []
                for sid, st in u.statuses.items():
                    if st.group == "overheat":
                        continue
                    if st.applied_round < r_idx:
                        st.rounds_left -= 1
                        if st.rounds_left <= 0:
                            expired.append(sid)
                for sid in expired:
                    del u.statuses[sid]
                    u.status_immunity[sid] = r_idx + 1

                for pt in u.parts.values():
                    if pt.exposed_rounds > 0 and pt.exposed_applied_round < r_idx:
                        pt.exposed_rounds -= 1
                    if pt.locked_breakpoint_rounds > 0 and pt.locked_applied_round < r_idx:
                        pt.locked_breakpoint_rounds -= 1

            is_last = r_idx == total_rounds
            won, lost = self._evaluate_objectives(state, encounter, is_end_of_script=is_last)
            if lost:
                state.outcome = "DEFEAT"
                state.outcome_reason = f"Thất bại tại V{r_idx}: {', '.join(state.objective.failed_conditions)}"
                break
            if won:
                state.outcome = "VICTORY"
                state.outcome_reason = f"Đạt đầy đủ mục tiêu ({state.objective.obj_type}) tại V{r_idx}"
                break

        if state.outcome == "ONGOING":
            state.outcome = "INCOMPLETE"
            reasons = state.objective.failed_conditions + state.objective.narrative_consequences
            state.outcome_reason = f"Chưa hoàn tất mục tiêu sau {total_rounds} vòng: {', '.join(reasons) if reasons else 'incomplete'}"
        if state.audit_issues:
            state.outcome = "AUDIT_FAIL"
            state.outcome_reason = f"Phát hiện {len(state.audit_issues)} lỗi kiểm thử tự động"
        return state
