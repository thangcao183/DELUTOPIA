"""Deterministic combat engine & live invariant auditor for DELUTOPIA (Combat Foundation 0.2.1)."""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional, Tuple

from .schemas import (
    ActionLogEntry,
    AuditIssue,
    BattleState,
    PartState,
    Skill,
    Stats,
    StatusEffect,
    UnitState,
    load_equipment,
    load_skills,
)


def calc_eva(agi: int) -> int:
    return min(25, math.floor(agi * 0.35))


def calc_hit_pct(base_acc: int, atk_foc: int, atk_agi: int, def_agi: int, utopia_bonus: bool = False) -> int:
    eva = calc_eva(def_agi)
    raw = base_acc + (5 if utopia_bonus else 0) + math.floor(atk_foc * 0.5 + atk_agi * 0.25) - eva
    return max(75, min(100, raw))


def calc_crit_pct(foc: int) -> float:
    return max(5.0, min(45.0, 5.0 + foc * 0.6))


def calc_status_res(res: int, dream_bonus: int = 0) -> int:
    return min(85 if dream_bonus > 0 else 75, math.floor(res * 1.2) + dream_bonus)


def calc_apply_pct(base_pct: int, atk_tec: int, def_res: int, guarding: bool = False) -> int:
    sres = calc_status_res(def_res)
    raw = base_pct + math.floor(atk_tec * 0.8) - sres
    clamped = max(10, min(95, raw))
    return clamped // 2 if guarding else clamped


def calc_stb_damage(base_stb: int, primary_stat: int, foc: int, stb_mult: float = 1.0) -> int:
    return math.floor((base_stb + primary_stat * 0.5 + foc * 0.25) * stb_mult)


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


def effective_wpn(unit: UnitState, auth_lock_active: bool, using_prewar_slot3: bool, modules_db: Dict[str, Any]) -> Tuple[int, float, int]:
    """Return (effective_wpn, pen_bonus, heat_gain) respecting Auth Lock, Wear, and Slot 3 Pre-War."""
    base = unit.wpn
    if unit.line == "OFFLINE" and unit.wear < 20:
        base = math.floor(base * 0.85)
    elif unit.line == "UTOPIA" and auth_lock_active:
        if unit.built_in_latch:
            base = math.floor(base * 0.85)
        elif unit.latch_engaged:
            base = math.floor(base * 0.75)
        else:
            base = math.floor(base * 0.50)

    pen = 0.0
    heat = 0
    if using_prewar_slot3 and unit.slot3 and unit.slot3 in modules_db:
        mod = modules_db[unit.slot3]
        base += mod.get("bonus_wpn", 0)
        pen = mod.get("pen", 0.0)
        base_heat = mod.get("base_heat", 40)
        tec_red = min(15, (unit.stats.tec // 10) * 3)
        heat = max(10, base_heat - tec_red)
    return base, pen, heat


class CombatSimulator:
    """Runs an encounter from pure JSON definitions with zero hardcoded outputs."""

    def __init__(self, mode: str = "standard", seed: Optional[int] = None) -> None:
        if mode not in ("standard", "adverse", "seeded_rng"):
            raise ValueError(f"Unsupported mode: {mode}")
        self.mode = mode
        self.seed = seed
        self.rng = random.Random(seed) if mode == "seeded_rng" else None
        self.skills_db: Dict[str, Skill] = load_skills()
        self.equip_db: Dict[str, Any] = load_equipment()
        self.modules_db: Dict[str, Any] = self.equip_db["modules_slot3"]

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

    def build_state(self, encounter: Dict[str, Any]) -> BattleState:
        units: Dict[str, UnitState] = {}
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
            )
        for e in encounter["enemies"]:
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
                parts=parts,
                script=e.get("script", []),
            )
        return BattleState(
            encounter_id=encounter["id"],
            title=encounter["title"],
            mode=self.mode,
            seed=self.seed,
            is_dream=encounter.get("is_dream", False),
            auth_lock_active=encounter.get("auth_lock_active", False),
            units=units,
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
        if unit.heat > 100:
            recoil = math.floor(unit.max_hp * 0.12)
            unit.hp = max(0, unit.hp - recoil)
            unit.overheat_lock_rounds = 1
            unit.statuses["overheated"] = StatusEffect("overheated", 1, "heat")
            unit.heat = 50
            return f" [QUÁ NHIỆT! -{recoil} HP, khóa Khe 3]"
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

        # Action budget check
        if actor.main_actions_used >= 1:
            self._audit(state, "ACTION_BUDGET_EXCEEDED", f"{actor.id} used >1 Main Action in V{state.round_num}")
        actor.main_actions_used += 1

        skill = self.skills_db[cmd["skill"]]
        hp_before, tp_before = actor.hp, actor.tp

        # Inherited terminal audit: must be mounted on actor AND max 1 bearer per encounter
        if skill.uses_inherited_terminal:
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

        # Heavy action Joint Stress check
        if skill.is_heavy:
            if actor.joint_stress >= 2:
                self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"{actor.id} used heavy skill {skill.id} while JS=2/2")
            actor.joint_stress += 1
        elif skill.resets_js or cmd.get("resets_js_assist") or (
            actor.id == "orin" and skill.uses_inherited_terminal
        ):
            actor.joint_stress = 0

        # Pre-War Overheat lock check
        if skill.uses_prewar_slot3 and actor.overheat_lock_rounds > 0:
            self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"{actor.id} discharged Pre-War Slot 3 while locked by Overheat")

        # Spend TP
        self._spend_tp(state, actor, skill.tp_cost, skill.id)

        if skill.uses_prewar_slot3:
            actor.discharged_prewar_this_round = True

        target_ref = cmd.get("target", "self")
        note = cmd.get("note", "")
        detail_parts: List[str] = []

        if skill.domain == "defend":
            actor.guard_mult_active = skill.guard_mult
            self._gain_tp(actor, skill.tp_gain)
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
                actor.latch_engaged = True
            detail_parts.append(f"Đổi đầu/chốt (Wpn={actor.wpn})")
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
                    self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"mark_breakpoint on non-exposed {t_part.id}")
            elif skill.uses_inherited_terminal:
                detail_parts.append(f"Kế thừa {skill.name} trên {target_ref}")
        elif skill.domain == "clean_detach":
            t_unit, t_part = self._resolve_target(state, target_ref)
            assert t_part is not None
            before_php = t_part.part_hp
            if t_part.exposed_rounds > 0 or t_part.locked_breakpoint_rounds > 0:
                t_part.clean_detached = True
                self._check_part_integrity(state, t_part, before_php, skill)
                detail_parts.append(f"TÁCH SẠCH {t_part.name} (Part HP={t_part.part_hp}/{t_part.max_part_hp})")
            else:
                self._audit(state, "INVALID_EQUIPMENT_OR_STATE", f"clean_detach on non-exposed/unlocked {t_part.id}")
        elif skill.domain == "stb_only":
            t_unit, t_part = self._resolve_target(state, target_ref)
            assert t_part is not None
            before_php = t_part.part_hp
            stb_dmg = calc_stb_damage(skill.base_stb, actor.stats.pwr, actor.stats.foc, skill.stb_mult)
            t_part.stb = max(0, t_part.stb - stb_dmg)
            if t_part.stb == 0:
                t_part.exposed_rounds = 1
                t_part.exposed_applied_round = state.round_num
                self._add_chain(state, 1)
            self._check_part_integrity(state, t_part, before_php, skill)
            detail_parts.append(
                f"STB -{stb_dmg} -> {t_part.stb}/{t_part.max_stb} (LỘ CHỐT, Part HP={t_part.part_hp}/{t_part.max_part_hp})"
            )
        elif skill.domain in ("phys", "tech"):
            if cmd.get("non_damaging_scene"):
                self._gain_tp(actor, skill.tp_gain)
                detail_parts.append("Hành động đẩy nhịp (+20 TP)")
            else:
                t_unit, t_part = self._resolve_target(state, target_ref)
                self._gain_tp(actor, skill.tp_gain)
                if not self._roll_hit(skill, actor, t_unit):
                    detail_parts.append("MISS")
                else:
                    eff_w, pen_s3, heat_s3 = effective_wpn(actor, state.auth_lock_active, skill.uses_prewar_slot3, self.modules_db)
                    pen = max(skill.pen, pen_s3)
                    is_tech = skill.domain == "tech"
                    primary = actor.stats.tec if is_tech else actor.stats.pwr
                    defense = self._effective_tdef(t_unit, t_part) if is_tech else (t_part.pdef if t_part else t_unit.pdef)
                    stagger_mod = 1.30 if t_unit.staggered else 1.0
                    crit_mod = self._roll_crit(actor)
                    dmg = calc_damage(
                        primary,
                        eff_w,
                        skill.skill_mult,
                        defense,
                        pen,
                        stagger_mod * crit_mod,
                        self._variance("player"),
                    )
                    heat_msg = self._apply_heat(state, actor, heat_s3)
                    if t_part is not None:
                        before_php = t_part.part_hp
                        if not (skill.clean_detach or skill.non_destructive):
                            t_part.part_hp = max(0, t_part.part_hp - dmg)
                        self._check_part_integrity(state, t_part, before_php, skill)
                        stb_dmg = calc_stb_damage(skill.base_stb, primary, actor.stats.foc, skill.stb_mult)
                        t_part.stb = max(0, t_part.stb - stb_dmg)
                        detail_parts.append(f"{dmg} DMG vào {t_part.name} (Part HP {t_part.part_hp}/{t_part.max_part_hp}){heat_msg}")
                        if is_tech and t_part.weak_tech and skill.weak_tp_bonus:
                            self._gain_tp(actor, skill.weak_tp_bonus)
                            self._add_chain(state, 1)
                        if t_part.part_hp == 0 and not t_part.broken:
                            t_part.broken = True
                            if t_part.staggers_owner_on_break:
                                t_unit.staggered = True
                                t_unit.stagger_skip_done = False
                                self._add_chain(state, 2)
                                detail_parts.append("-> PHÁ GIÁP & STAGGER!")
                    else:
                        t_unit.hp = max(0, t_unit.hp - dmg)
                        stb_dmg = calc_stb_damage(skill.base_stb, primary, actor.stats.foc, skill.stb_mult)
                        t_unit.stb = max(0, t_unit.stb - stb_dmg)
                        detail_parts.append(f"{dmg} DMG vào {t_unit.name} (HP {t_unit.hp}/{t_unit.max_hp}){heat_msg}")
                        if is_tech and t_unit.weak_tech and skill.weak_tp_bonus:
                            self._gain_tp(actor, skill.weak_tp_bonus)
                            self._add_chain(state, 1)
                        if skill.applies_status:
                            t_unit.statuses[skill.applies_status] = StatusEffect(skill.applies_status, 2, actor.id)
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
            if partner.reactions_used >= partner.max_reactions:
                self._audit(state, "ACTION_BUDGET_EXCEEDED", f"{partner.id} exceeded Reaction cap during Overdrive")
            partner.reactions_used += 1
            actor.discharged_prewar_this_round = True
            partner.discharged_prewar_this_round = True
            w1, pen1, h1 = effective_wpn(actor, state.auth_lock_active, True, self.modules_db)
            w2, pen2, h2 = effective_wpn(partner, state.auth_lock_active, True, self.modules_db)
            stagger_mod = 1.30 if t_unit.staggered else 1.0
            dmg = calc_overdrive_damage(
                actor.stats.pwr,
                partner.stats.pwr,
                w1,
                w2,
                t_unit.pdef,
                max(pen1, pen2),
                stagger_mod * self._roll_crit(actor),
                self._variance("player"),
            )
            t_unit.hp = max(0, t_unit.hp - dmg)
            h_msg1 = self._apply_heat(state, actor, h1)
            h_msg2 = self._apply_heat(state, partner, h2)
            detail_parts.append(f"OVERDRIVE ({actor.name}+{partner.name}): {dmg} DMG -> {t_unit.name} HP {t_unit.hp}/{t_unit.max_hp}{h_msg1}{h_msg2}")

        if note:
            detail_parts.append(f"[{note}]")
        self._log(state, "PLAYER", actor, skill.name, target_ref, " | ".join(detail_parts), hp_before, tp_before)

        # Optional Chain follow-up reaction
        if "followup" in cmd:
            fu = cmd["followup"]
            f_actor = state.units[fu["actor"]]
            f_skill = self.skills_db[fu["skill"]]
            t_unit, _ = self._resolve_target(state, target_ref)
            if t_unit.alive:
                if state.chain < f_skill.chain_cost:
                    self._audit(state, "CHAIN_CAP_VIOLATION", f"Follow-up needs {f_skill.chain_cost} Chain, have {state.chain}")
                state.chain = max(0, state.chain - f_skill.chain_cost)
                if f_actor.reactions_used >= f_actor.max_reactions:
                    self._audit(state, "ACTION_BUDGET_EXCEEDED", f"{f_actor.id} exceeded Reaction cap on follow-up")
                f_actor.reactions_used += 1
                f_hp_b, f_tp_b = f_actor.hp, f_actor.tp
                eff_w, _, _ = effective_wpn(f_actor, state.auth_lock_active, False, self.modules_db)
                stagger_mod = 1.30 if t_unit.staggered else 1.0
                foc_mod = 1.0 + f_actor.stats.foc * 0.01
                dmg = calc_damage(
                    f_actor.stats.tec,
                    eff_w,
                    f_skill.skill_mult,
                    self._effective_tdef(t_unit),
                    0.0,
                    stagger_mod * foc_mod * self._roll_crit(f_actor),
                    self._variance("player"),
                )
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
    ) -> str:
        if not target.alive:
            return f"{target.name} đã gục"

        # Check Anchor Brace split reaction from any ally protecting this target
        splitter: Optional[UnitState] = None
        for ally in state.units.values():
            if ally.side == "player" and ally.alive and ally.anchor_split_target == target.id and ally.reactions_used < ally.max_reactions:
                splitter = ally
                break

        if splitter is not None:
            splitter.reactions_used += 1
            primary = enemy.stats.tec if domain == "tech" else enemy.stats.pwr
            dmg_t = calc_damage(primary, enemy.wpn, mult, target.tdef if domain == "tech" else target.pdef, pen, 0.50, self._variance("enemy"))
            dmg_s = calc_damage(primary, enemy.wpn, mult, splitter.tdef if domain == "tech" else splitter.pdef, pen, 0.50, self._variance("enemy"))
            target.hp = max(0, target.hp - dmg_t)
            splitter.hp = max(0, splitter.hp - dmg_s)
            self._gain_tp(target, 10)
            self._gain_tp(splitter, 10)
            return f"San tải 0.50x: {target.name} -{dmg_t} HP, {splitter.name} -{dmg_s} HP"

        # Determine guard / sync modifier
        guard_mod = target.guard_mult_active
        sync_triggered = False
        if is_dual_sync_hit and target.sync_active and target.reactions_used < target.max_reactions:
            guard_mod = 0.70
            target.reactions_used += 1
            sync_triggered = True

        primary = enemy.stats.tec if domain == "tech" else enemy.stats.pwr
        defense = target.tdef if domain == "tech" else target.pdef
        dmg = calc_damage(primary, enemy.wpn, mult, defense, pen, guard_mod, self._variance("enemy"))
        target.hp = max(0, target.hp - dmg)
        if dmg > 0:
            self._gain_tp(target, 10)
        if sync_triggered:
            self._gain_tp(target, 15)

        msg = f"{target.name} -{dmg} HP (còn {target.hp}/{target.max_hp})"
        if sync_triggered:
            msg += " [Đồng nhịp Nấc 1: 0.70x, +15 TP]"

        # Counter-Break reaction check (first hit only)
        if target.counter_stance_active and not target.counter_consumed and target.alive:
            target.counter_consumed = True
            target.guard_mult_active = 1.0  # Subsequent hits revert to 1.00x
            if target.reactions_used >= target.max_reactions:
                self._audit(state, "ACTION_BUDGET_EXCEEDED", f"{target.id} exceeded Reaction cap on Counter")
            target.reactions_used += 1
            c_skill = self.skills_db["counter_stance"]
            eff_w, _, _ = effective_wpn(target, state.auth_lock_active, False, self.modules_db)
            foc_mod = 1.0 + target.stats.foc * 0.01
            c_dmg = calc_damage(
                target.stats.pwr,
                eff_w,
                c_skill.counter_mult,
                enemy.pdef,
                0.0,
                foc_mod * self._roll_crit(target),
                self._variance("player"),
            )
            c_stb = calc_stb_damage(c_skill.base_stb, target.stats.pwr, target.stats.foc, c_skill.stb_mult)
            enemy.hp = max(0, enemy.hp - c_dmg)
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
            # Recover from Stagger at the start of its next turn and act normally
            enemy.staggered = False
            enemy.stagger_skip_done = False
            enemy.stb = enemy.max_stb

        # Find script step for current round (or fallback to 0th repeating entry)
        step = None
        for entry in enemy.script:
            if entry.get("round") == state.round_num:
                step = entry
                break
        if step is None and enemy.script and "round" not in enemy.script[0]:
            step = enemy.script[0]
        if step is None or step.get("action") == "none":
            return

        hp_b, tp_b = enemy.hp, enemy.tp
        act = step["action"]
        details: List[str] = []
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

    def _check_victory(self, state: BattleState, encounter: Dict[str, Any]) -> bool:
        vc = encounter["victory_condition"]
        if vc == "all_enemies_down":
            return all(not u.alive for u in state.units.values() if u.side == "enemy")
        if vc.startswith("subsystems_down:"):
            ids = vc.split(":", 1)[1].split(",")
            return all(not state.units[uid].alive for uid in ids)
        if vc.startswith("complete_rounds_and_subsystems:"):
            ids = vc.split(":", 1)[1].split(",")
            return state.round_num >= len(encounter["rounds"]) and all(not state.units[uid].alive for uid in ids)
        if vc.startswith("complete_rounds_with_clean_detach:"):
            _, uid, pid = vc.split(":")
            pt = state.units[uid].parts[pid]
            return state.round_num >= len(encounter["rounds"]) and pt.clean_detached and pt.part_hp == pt.max_part_hp
        if vc == "complete_rounds":
            return state.round_num >= len(encounter["rounds"])
        return False

    def run_encounter(self, encounter: Dict[str, Any]) -> BattleState:
        state = self.build_state(encounter)
        for r_idx, round_cmds in enumerate(encounter["rounds"], start=1):
            state.round_num = r_idx
            state.chain_gained_this_round = 0

            # Reset per-round flags & process start-of-round setups
            for u in state.units.values():
                u.main_actions_used = 0
                u.reactions_used = 0
                u.guard_mult_active = 1.0
                u.counter_stance_active = False
                u.counter_consumed = False
                u.anchor_split_target = None
                u.discharged_prewar_this_round = False
                if u.sync_cooldown > 0:
                    u.sync_cooldown -= 1

            player_cmds_by_actor: Dict[str, List[Dict[str, Any]]] = {}
            for cmd in round_cmds:
                if "round_setup" in cmd:
                    rs = cmd["round_setup"]
                    p1, p2 = state.units[cmd["pair"][0]], state.units[cmd["pair"][1]]
                    if rs == "enable_sync_1":
                        if p1.sync_cooldown > 0 or p2.sync_cooldown > 0:
                            self._audit(state, "INVALID_EQUIPMENT_OR_STATE", "Tried enabling Sync during Break Sync cooldown")
                        p1.sync_active = p2.sync_active = True
                        p1.sync_partner, p2.sync_partner = p2.id, p1.id
                    elif rs == "break_sync":
                        p1.sync_active = p2.sync_active = False
                        p1.sync_partner = p2.sync_partner = None
                        p1.sync_cooldown = p2.sync_cooldown = 1
                    continue
                actor_id = cmd["actor"]
                player_cmds_by_actor.setdefault(actor_id, []).append(cmd)
                # Priority Guard / Priority Defend declares at start of round BEFORE higher-INIT enemies
                sk = self.skills_db[cmd["skill"]]
                if sk.id == "priority_guard" or cmd.get("priority_defend"):
                    state.units[actor_id].guard_mult_active = sk.guard_mult

            # Sort active units deterministically by INIT desc -> player before enemy -> FOC desc -> ID
            turn_order = sorted(
                [u for u in state.units.values() if u.alive],
                key=lambda u: (-u.init, 0 if u.side == "player" else 1, -u.stats.foc, u.id),
            )

            # Audit INIT monotonicity during execution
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

                # Check mid-round victory (except round-completion encounters)
                if encounter["victory_condition"] in ("all_enemies_down",) and self._check_victory(state, encounter):
                    break

            # End-of-round Heat cooling, status & part timers
            for u in state.units.values():
                if u.side == "player" and not u.discharged_prewar_this_round:
                    self._cool_heat(u)
                if u.overheat_lock_rounds > 0:
                    u.overheat_lock_rounds -= 1
                if "overheated" in u.statuses and u.alive:
                    dot = math.floor(u.max_hp * 0.08)
                    u.hp = max(0, u.hp - dot)
                expired = []
                for sid, st in u.statuses.items():
                    st.rounds_left -= 1
                    if st.rounds_left <= 0:
                        expired.append(sid)
                for sid in expired:
                    del u.statuses[sid]
                for pt in u.parts.values():
                    if pt.exposed_rounds > 0 and pt.exposed_applied_round < state.round_num:
                        pt.exposed_rounds -= 1
                    if pt.locked_breakpoint_rounds > 0 and pt.locked_applied_round < state.round_num:
                        pt.locked_breakpoint_rounds -= 1

            # Check defeat / victory
            if all(not u.alive for u in state.units.values() if u.side == "player"):
                state.outcome = "DEFEAT"
                state.outcome_reason = f"Toàn bộ đội gục tại V{state.round_num}"
                break
            if self._check_victory(state, encounter):
                state.outcome = "VICTORY"
                state.outcome_reason = f"Đạt điều kiện thắng ({encounter['victory_condition']}) tại V{state.round_num}"
                break

        if state.outcome == "ONGOING":
            state.outcome = "INCOMPLETE"
            state.outcome_reason = f"Hết {len(encounter['rounds'])} vòng chưa đạt điều kiện thắng"
        if state.audit_issues:
            state.outcome = "AUDIT_FAIL"
            state.outcome_reason = f"Phát hiện {len(state.audit_issues)} lỗi kiểm thử tự động"
        return state
