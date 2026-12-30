"""Main-Path 7-Arc Economy Stress Tester (Approved experimental 29,000 Cred + legacy 27,000 comparison)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple

# (Arc, LegacyIncome27k, Buffer2k, WpnUpg, Armor, Module, ConsumablesMaint, BaseCalKit)
MAIN_PATH_LEDGER: List[Tuple[str, int, int, int, int, int, int, int]] = [
    ("Arc I",   1200, 200,    0,  600,    0,  360,   0),
    ("Arc II",  2200, 200,  940,  500,  450,  300,   0),
    ("Arc III", 3000, 200,    0, 1500,  450,  560,   0),
    ("Arc IV",  3800, 300, 2350,  950,  400,  480,   0),
    ("Arc V",   4800, 300, 1950, 1200,  400,  580,   0),
    ("Arc VI",  5600, 400, 2700, 1450,  950,  580, 450),
    ("Arc VII", 6400, 400, 1300, 3400,  880,  720, 450),
]


def int_pct_ceil(base_amount: int, extra_pct: int) -> int:
    """Exact integer ceiling for base_amount * (100 + extra_pct) / 100 — zero float drift."""
    return (base_amount * (100 + extra_pct) + 99) // 100


@dataclass
class StressResult:
    extra_consumable_pct: int
    extra_cal_kits: int
    use_experimental_29k: bool
    total_income: int
    total_expense: int
    end_balance: int
    min_balance: int
    min_arc: str
    per_arc_balances: Dict[str, int]


def run_economy_stress(
    extra_consumable_pct: int = 0,
    extra_cal_kits: int = 0,
    use_experimental_29k: bool = True,
) -> StressResult:
    bal = 0
    min_bal = 10**9
    min_arc = ""
    tot_inc = 0
    tot_exp = 0
    per_arc: Dict[str, int] = {}

    for idx, (arc, inc27, buf, w, a, m, cm, cal) in enumerate(MAIN_PATH_LEDGER):
        adj_inc = inc27 + (buf if use_experimental_29k else 0)
        adj_cm = int_pct_ceil(cm, extra_consumable_pct)
        adj_cal = cal
        if extra_cal_kits >= 1 and idx == 3:
            adj_cal += 450
        if extra_cal_kits >= 2 and idx == 4:
            adj_cal += 450
        exp = w + a + m + adj_cm + adj_cal
        bal += adj_inc - exp
        tot_inc += adj_inc
        tot_exp += exp
        per_arc[arc] = bal
        if bal < min_bal:
            min_bal = bal
            min_arc = arc

    return StressResult(
        extra_consumable_pct=extra_consumable_pct,
        extra_cal_kits=extra_cal_kits,
        use_experimental_29k=use_experimental_29k,
        total_income=tot_inc,
        total_expense=tot_exp,
        end_balance=bal,
        min_balance=min_bal,
        min_arc=min_arc,
        per_arc_balances=per_arc,
    )
