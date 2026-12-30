"""Deterministic progression & derived stat formulas (Character Progression 0.1.1 & Equipment 0.1.1)."""

from __future__ import annotations

import math
from typing import Dict

from .schemas import Equipment, Stats, load_json


def exp_to_next(level: int) -> int:
    if level < 1 or level >= 40:
        return 0
    return 100 + 25 * level + 5 * level * level


def cumulative_exp(level: int) -> int:
    return sum(exp_to_next(lv) for lv in range(1, level))


def ap_at(level: int) -> int:
    return sum(2 if lv % 2 == 0 else 1 for lv in range(2, level + 1))


def ap_cap(total_ap: int) -> int:
    if total_ap <= 0:
        return 0
    return max(1, math.floor(total_ap * 0.40))


def sp_at(level: int, completed_arcs: int = 0) -> int:
    return 1 + max(0, level - 1) + min(6, max(0, completed_arcs))


def auto_stats_at(char_id: str, level: int) -> Stats:
    data = load_json("characters.json")
    char = data["characters"][char_id]
    vals = dict(char["lv1"])
    cycle = char["auto_cycle_4"]
    for lv in range(2, level + 1):
        step = cycle[(lv - 2) % 4]
        for k, delta in step.items():
            vals[k] += delta
    return Stats(
        vit=vals["VIT"],
        pwr=vals["PWR"],
        agi=vals["AGI"],
        tec=vals["TEC"],
        res=vals["RES"],
        foc=vals["FOC"],
    )


def weapon_stat_at(weapon: Equipment, upgrade_tier: int) -> int:
    ratios = {0: 0.0, 1: 0.30, 2: 0.65, 3: 1.0}
    if upgrade_tier not in ratios:
        raise ValueError(f"Invalid upgrade tier: {upgrade_tier}")
    if upgrade_tier == 3:
        return weapon.max_val
    return weapon.base + math.floor((weapon.max_val - weapon.base) * ratios[upgrade_tier])


def derived_stats(stats: Stats, level: int, armor_pdef: int = 0, armor_tdef: int = 0, equip_spd: int = 0) -> Dict[str, float]:
    max_hp = 80 + stats.vit * 12 + level * 8
    pdef = math.floor(stats.vit * 0.8) + armor_pdef
    tdef = math.floor((stats.tec + stats.res) * 0.5) + armor_tdef
    init_val = stats.agi + equip_spd
    eva = min(25, math.floor(stats.agi * 0.35))
    status_res = min(75, math.floor(stats.res * 1.2))
    crit = max(5.0, min(45.0, 5.0 + stats.foc * 0.6))
    tec_heat_reduction = min(15, (stats.tec // 10) * 3)
    return {
        "max_hp": max_hp,
        "pdef": pdef,
        "tdef": tdef,
        "init": init_val,
        "eva_pct": eva,
        "status_res_pct": status_res,
        "crit_pct": round(crit, 2),
        "tec_heat_reduction": tec_heat_reduction,
    }
