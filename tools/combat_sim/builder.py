"""Real BattleStats builder & strict party/build validator (3d.2b-1)."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set

from .progression import ap_at, ap_cap, auto_stats_at, derived_stats, sp_at, weapon_stat_at
from .schemas import Stats, UnitState, load_armors, load_equipment, load_json


class BuildValidationError(ValueError):
    """Raised when a build or party violates AP, SP, Level, Tier, Arc, Unique, or 3-slot rules."""


# Free 0 SP baseline skills available to each character from Character Progression 0.1.1 §3
BASELINE_SKILLS: Dict[str, Set[str]] = {
    "kael": {
        "basic_phys", "priority_guard", "cover_guard", "objective_action",
        "swap_head", "overdrive_phys_pair", "perspective_shift",
    },
    "lyra": {
        "basic_tech", "priority_guard", "objective_action", "magnetic_anchor",
        "harmonic_split", "probe_insert_argus", "combo_followup_tech", "swap_head",
        "perspective_shift",
    },
    "orin": {
        "basic_phys", "priority_guard", "objective_action", "vent_joint_stress",
        "vent_and_basic", "swap_head", "hold_heat_kors", "brace_hook_kors",
        "overdrive_phys_pair", "perspective_shift",
    },
    "seraphine": {
        "basic_tech", "priority_guard", "objective_action", "swap_head",
        "inherited_freeze", "inherited_bridge", "perspective_shift",
    },
}


@dataclass
class BuildReport:
    profile_id: str
    unit: UnitState
    weapon_id: str
    module_id: Optional[str]
    encounter_arc: int
    ap_used: int
    ap_budget: int
    ap_cap_val: int
    sp_used: int
    sp_budget: int
    supported_effects: List[str] = field(default_factory=list)
    unsupported_effects: List[str] = field(default_factory=list)


def validate_and_build_unit(
    profile_id: str,
    profile: Dict[str, Any],
    seraphine_present: Optional[bool] = None,
) -> BuildReport:
    """Compute BattleStats purely from Character + Lv + AP + SP + Skill Tree + Weapon + Armor + Module."""
    char_id = profile["char_id"]
    level = int(profile["level"])
    completed_arcs = int(profile.get("completed_arcs", 0))
    encounter_arc = int(profile.get("encounter_arc", 7))

    if not (1 <= level <= 40):
        raise BuildValidationError(f"{profile_id}: level {level} outside 1..40")

    # 1. Validate AP budget & 40% cap
    ap_budget = ap_at(level)
    cap = ap_cap(ap_budget)
    ap_alloc: Dict[str, int] = profile.get("ap_alloc", {})
    ap_used = 0
    for stat_k, pts in ap_alloc.items():
        if stat_k not in ("VIT", "PWR", "AGI", "TEC", "RES", "FOC"):
            raise BuildValidationError(f"{profile_id}: unknown stat {stat_k}")
        if pts < 0:
            raise BuildValidationError(f"{profile_id}: negative AP {pts} on {stat_k}")
        if pts > cap:
            raise BuildValidationError(f"{profile_id}: AP {pts} on {stat_k} exceeds 40% cap ({cap})")
        ap_used += pts
    if ap_used > ap_budget:
        raise BuildValidationError(f"{profile_id}: AP used {ap_used} exceeds budget {ap_budget} at Lv {level}")

    # 2. Validate SP budget, Level gates, Tier prerequisites, and max 1 Capstone
    trees = load_json("skill_trees.json")
    tier_rules = trees["tier_rules"]
    side_rules = trees["side_track_rules"]
    char_nodes = trees["nodes"][char_id]
    side_nodes = trees["side_tracks"]
    sp_budget = sp_at(level, completed_arcs)
    chosen_nodes: List[str] = list(profile.get("sp_nodes", []))
    if len(chosen_nodes) != len(set(chosen_nodes)):
        raise BuildValidationError(f"{profile_id}: duplicate SP node in build")

    branch_sp: Dict[str, int] = {"A": 0, "B": 0}
    track_sp: Dict[str, int] = {"INDEP": 0, "SYNC": 0}
    capstones = 0
    sp_used = 0
    supported_effects: List[str] = []
    unsupported_effects: List[str] = []
    unlocked_skills: Set[str] = set(BASELINE_SKILLS[char_id])

    def _sort_key(nid: str) -> int:
        if nid in char_nodes:
            return char_nodes[nid]["tier"]
        if nid in side_nodes:
            return 10 + side_nodes[nid]["rank"]
        raise BuildValidationError(f"{profile_id}: unknown skill node {nid}")

    for nid in sorted(chosen_nodes, key=_sort_key):
        if nid in char_nodes:
            nd = char_nodes[nid]
            t = str(nd["tier"])
            rule = tier_rules[t]
            br = nd["branch"]
            if level < rule["min_level"]:
                raise BuildValidationError(f"{profile_id}: node {nid} requires Lv {rule['min_level']} (is Lv {level})")
            if branch_sp[br] < rule["min_branch_sp"]:
                raise BuildValidationError(
                    f"{profile_id}: node {nid} requires >= {rule['min_branch_sp']} SP in branch {br} (has {branch_sp[br]})"
                )
            if nd["tier"] == 4:
                capstones += 1
            branch_sp[br] += rule["sp_cost"]
            sp_used += rule["sp_cost"]
            eff = nd["effect"]
            if nd["supported"]:
                supported_effects.append(f"skill:{nid}:{eff}")
                if eff.startswith("unlock_skill:"):
                    sk_id = eff.split(":", 1)[1]
                    unlocked_skills.add(sk_id)
                    if sk_id == "shock_baton":
                        unlocked_skills.add("shock_quick_dream")
                    if sk_id == "offline_piston":
                        unlocked_skills.add("offline_piston_25")
                    if sk_id == "clamp_lock_clean":
                        unlocked_skills.add("clamp_heavy_dream")
            else:
                unsupported_effects.append(f"skill:{nid}:{eff}")
        else:
            sd = side_nodes[nid]
            r = str(sd["rank"])
            rule = side_rules[r]
            tr = sd["track"]
            if level < rule["min_level"]:
                raise BuildValidationError(f"{profile_id}: side node {nid} requires Lv {rule['min_level']} (is Lv {level})")
            if track_sp[tr] < rule["min_track_sp"]:
                raise BuildValidationError(
                    f"{profile_id}: side node {nid} requires >= {rule['min_track_sp']} SP in track {tr} (has {track_sp[tr]})"
                )
            track_sp[tr] += rule["sp_cost"]
            sp_used += rule["sp_cost"]
            if sd["supported"]:
                supported_effects.append(f"side:{nid}:{sd['effect']}")
            else:
                unsupported_effects.append(f"side:{nid}:{sd['effect']}")

    if capstones > 1:
        raise BuildValidationError(f"{profile_id}: max 1 active Capstone allowed (has {capstones})")
    if sp_used > sp_budget:
        raise BuildValidationError(f"{profile_id}: SP used {sp_used} exceeds budget {sp_budget} (Lv {level}, arcs {completed_arcs})")

    # 3. Validate 3-slot Equipment (Weapon Khe 1, Armor Khe 2, Module Khe 3 + min_arc + Inherited ownership!)
    equip_db = load_equipment()
    armors_db = load_armors()
    weapons_db = equip_db["weapons"]
    modules_db = equip_db["modules_slot3"]

    wpn_id = profile["weapon_id"]
    if wpn_id not in weapons_db:
        raise BuildValidationError(f"{profile_id}: unknown weapon {wpn_id}")
    weapon = weapons_db[wpn_id]
    if weapon.owner != char_id:
        raise BuildValidationError(f"{profile_id}: weapon {wpn_id} belongs to {weapon.owner}, not {char_id}")
    if weapon.arc > encounter_arc:
        raise BuildValidationError(f"{profile_id}: weapon {wpn_id} (Arc {weapon.arc}) unavailable in Arc {encounter_arc}")

    upgrade_tier = int(profile.get("upgrade_tier", 0))
    upgrade_branch = profile.get("upgrade_branch")
    tier_min_arc = {0: 1, 1: 2, 2: 4, 3: 5}
    if encounter_arc < tier_min_arc[upgrade_tier]:
        raise BuildValidationError(f"{profile_id}: upgrade +{upgrade_tier} unavailable before Arc {tier_min_arc[upgrade_tier]}")
    if upgrade_tier == 3 and upgrade_branch not in ("A", "B"):
        raise BuildValidationError(f"{profile_id}: upgrade +3 requires upgrade_branch 'A' or 'B'")

    armor_id = profile["armor_id"]
    if armor_id not in armors_db:
        raise BuildValidationError(f"{profile_id}: unknown armor {armor_id}")
    armor = armors_db[armor_id]
    if armor.arc > encounter_arc:
        raise BuildValidationError(f"{profile_id}: armor {armor_id} (Arc {armor.arc}) unavailable in Arc {encounter_arc}")

    module_id = profile.get("module_id")
    if module_id is not None:
        if module_id not in modules_db:
            raise BuildValidationError(f"{profile_id}: unknown module {module_id}")
        mod_cfg = modules_db[module_id]
        mod_arc = mod_cfg.get("min_arc", 1)
        if mod_arc > encounter_arc:
            raise BuildValidationError(f"{profile_id}: module {module_id} (min Arc {mod_arc}) unavailable in Arc {encounter_arc}")
        if mod_cfg.get("requires_seraphine_absent"):
            if char_id == "seraphine":
                raise BuildValidationError(f"{profile_id}: Seraphine cannot equip inherited_terminal")
            if seraphine_present is True:
                raise BuildValidationError(f"{profile_id}: inherited_terminal forbidden while Seraphine is in active party")
            unlocked_skills.update({"inherited_freeze", "inherited_bridge"})
        if module_id.startswith("prewar_core"):
            if char_id == "kael":
                unlocked_skills.add("prewar_discharge_kael")
        if module_id == "mech_latch":
            supported_effects.append("module:mech_latch:engage_latch_75pct")

    # 4. Compute BattleStats dynamically from Auto + AP + Equipment + Supported Passives
    auto = auto_stats_at(char_id, level)
    stats = Stats(
        vit=auto.vit + ap_alloc.get("VIT", 0),
        pwr=auto.pwr + ap_alloc.get("PWR", 0),
        agi=auto.agi + ap_alloc.get("AGI", 0),
        tec=auto.tec + ap_alloc.get("TEC", 0),
        res=auto.res + ap_alloc.get("RES", 0),
        foc=auto.foc + ap_alloc.get("FOC", 0),
    )

    eff_line = weapon.line
    wpn_val = weapon_stat_at(weapon, upgrade_tier)
    built_in_latch = weapon.built_in_latch

    if upgrade_tier == 3:
        if wpn_id == "K1" and upgrade_branch == "B":
            eff_line = "OFFLINE"
            wpn_val = 78
            supported_effects.append("weapon:K1+3B:convert_to_offline_78")
        elif wpn_id in ("S1", "O5") and upgrade_branch == "B":
            built_in_latch = True
            supported_effects.append(f"weapon:{wpn_id}+3B:built_in_latch_85")
        else:
            unsupported_effects.append(f"weapon:{wpn_id}+3{upgrade_branch}:branch_special_unimplemented")

    agi_mod = armor.agi_mod
    if "kael_b2_equip" in chosen_nodes and armor.line == "OFFLINE" and agi_mod < 0:
        agi_mod = 0
        supported_effects.append("passive:kael_b2_equip:negated_offline_agi_penalty")
    if "sera_a2_equip" in chosen_nodes and eff_line == "UTOPIA":
        agi_mod += 4
        supported_effects.append("passive:sera_a2_equip:utopia_init_plus_4")

    drv = derived_stats(stats, level, armor_pdef=armor.pdef, armor_tdef=armor.tdef, equip_spd=agi_mod)
    max_hp = int(drv["max_hp"]) + armor.hp_bonus
    pdef = int(drv["pdef"])
    tdef = int(drv["tdef"])
    if "orin_b2_equip" in chosen_nodes and armor.line == "OFFLINE" and eff_line == "OFFLINE":
        pdef = math.floor(pdef * 1.15)
        supported_effects.append("passive:orin_b2_equip:offline_pdef_plus_15pct")

    # Wire ALL supported=true passives directly to real engine mechanics (respecting §6.2 Hard Stacking Caps!)
    heat_red_flat = 0
    heat_cap = 100
    overheat_recoil_red = armor.overheat_recoil_red
    tp_red_flat = 5 if eff_line == "UTOPIA" else 0
    rigging_tp_red = 0
    status_res_flat = 0
    dream_sres = 0
    tech_stb_bonus = 0
    counter_bonus_tp = 0
    guard_pdef_bonus_pct = 0.0
    sync1_guard_mult = 0.70
    indep1_active = False
    utopia_latch_ret = 0.85 if "kael_a2_equip" in chosen_nodes else 0.75

    if "kael_a1_passive" in chosen_nodes:
        counter_bonus_tp = 10
    if "kael_b1_passive" in chosen_nodes:
        guard_pdef_bonus_pct = 0.15
    if "lyra_a1_passive" in chosen_nodes:
        tech_stb_bonus = 10
    if "lyra_a2_equip" in chosen_nodes and eff_line == "UTOPIA":
        tp_red_flat += 5
    if "lyra_b1_passive" in chosen_nodes:
        status_res_flat += 15
        dream_sres += 15  # Doubled in DREAM (+15 base + +15 DREAM = +30 total, capped 85%)
    if "orin_a2_equip" in chosen_nodes:
        heat_red_flat += 10
        heat_cap = 110
        overheat_recoil_red = max(overheat_recoil_red, 0.04)
    if "orin_b1_passive" in chosen_nodes:
        rigging_tp_red = 5
    if "sera_a2_equip" in chosen_nodes and eff_line == "UTOPIA":
        tp_red_flat += 5
    if "indep_1" in chosen_nodes:
        indep1_active = True
    if "sync_1" in chosen_nodes:
        sync1_guard_mult = 0.62

    if module_id and module_id in modules_db:
        mod = modules_db[module_id]
        if "heat_reduction" in mod:
            heat_red_flat += mod["heat_reduction"]
            supported_effects.append(f"module:{module_id}:heat_reduction_{mod['heat_reduction']}")
        if "dream_status_res_bonus" in mod:
            dream_sres += mod["dream_status_res_bonus"]
            supported_effects.append(f"module:{module_id}:dream_status_res_{mod['dream_status_res_bonus']}")

    # Hard Stacking Caps (§6.2 Character Progression 0.1.1)
    heat_red_flat = min(20, heat_red_flat)
    tp_red_flat = min(10, tp_red_flat)

    char_name = load_json("characters.json")["characters"][char_id]["name"]
    unit = UnitState(
        id=char_id,
        name=char_name,
        side="player",
        level=level,
        max_hp=max_hp,
        hp=max_hp,
        init=int(drv["init"]),
        stats=stats,
        pdef=pdef,
        tdef=tdef,
        wpn=wpn_val,
        line=eff_line,
        slot3=module_id,
        heat_cap=heat_cap,
        heat_reduction_flat=heat_red_flat,
        overheat_recoil_red=overheat_recoil_red,
        built_in_latch=built_in_latch,
        utopia_latch_retention=utopia_latch_ret,
        tp_cost_flat_red=tp_red_flat,
        rigging_tp_red=rigging_tp_red,
        status_res_flat_bonus=status_res_flat,
        dream_status_res_bonus=dream_sres,
        tech_stb_bonus=tech_stb_bonus,
        counter_bonus_tp=counter_bonus_tp,
        guard_pdef_bonus_pct=guard_pdef_bonus_pct,
        sync1_guard_mult=sync1_guard_mult,
        indep1_active=indep1_active,
        prewar_khe1_pen=weapon.pen,
        prewar_khe1_heat=weapon.heat_gen,
        max_reactions=1,  # Capstone NEVER grants permanent 2 reactions!
        built_from_profile=True,
        unlocked_skills=unlocked_skills,
        supported_effects=supported_effects,
        unsupported_effects=unsupported_effects,
    )

    return BuildReport(
        profile_id=profile_id,
        unit=unit,
        weapon_id=wpn_id,
        module_id=module_id,
        encounter_arc=encounter_arc,
        ap_used=ap_used,
        ap_budget=ap_budget,
        ap_cap_val=cap,
        sp_used=sp_used,
        sp_budget=sp_budget,
        supported_effects=supported_effects,
        unsupported_effects=unsupported_effects,
    )


def validate_party_builds(reports: List[BuildReport], encounter_arc: int) -> None:
    """Validate party-wide uniqueness: no duplicate characters, relic weapons, or unique modules (incl. inherited_terminal)."""
    equip_db = load_equipment()
    weapons_db = equip_db["weapons"]
    modules_db = equip_db["modules_slot3"]

    seen_chars: Set[str] = set()
    seen_relics: Set[str] = set()
    seen_unique_mods: Set[str] = set()
    seraphine_present = any(r.unit.id == "seraphine" for r in reports)

    for rep in reports:
        cid = rep.unit.id
        if cid in seen_chars:
            raise BuildValidationError(f"Duplicate character in party: {cid}")
        seen_chars.add(cid)
        if rep.encounter_arc != encounter_arc:
            raise BuildValidationError(f"{rep.profile_id}: build arc {rep.encounter_arc} != encounter arc {encounter_arc}")

        w = weapons_db[rep.weapon_id]
        if w.unique_relic:
            if w.id in seen_relics:
                raise BuildValidationError(f"Duplicate unique relic weapon {w.id} equipped simultaneously")
            seen_relics.add(w.id)

        if rep.module_id:
            mcfg = modules_db[rep.module_id]
            if mcfg.get("requires_seraphine_absent") and seraphine_present:
                raise BuildValidationError(f"{rep.profile_id}: inherited_terminal cannot be equipped while Seraphine is in party")
            if mcfg.get("unique_per_party"):
                if rep.module_id in seen_unique_mods:
                    raise BuildValidationError(f"Duplicate unique Slot 3 module {rep.module_id} in party")
                seen_unique_mods.add(rep.module_id)
