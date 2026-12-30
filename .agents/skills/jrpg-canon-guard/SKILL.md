---
name: jrpg-canon-guard
description: >-
  Enforces UTOPIA canon continuity, character disambiguation, DREAM hardware limits,
  council voting rules, and HD-2D turn-based JRPG ludonarrative design principles.
  Use this skill whenever planning, drafting, revising, or reviewing UTOPIA story outlines,
  scene scripts, character arcs, branching choices, or worldbuilding documents.
---

# DELUTOPIA / UTOPIA — JRPG Canon & Ludonarrative Guard

Protect canon integrity and translate systemic technocratic conflicts into concrete, emotional HD-2D JRPG scenes without turning dialogue into a policy simulator.

> **Naming Convention:** The official game title is **DELUTOPIA** (*Delusion + Utopia*), while the in-world civilization, 6-corporation Council, 3-tier Network, and core AI remain **UTOPIA** / **UTOPIA Core**.

## Workflow

1. **Verify Canon Precedence Before Drafting**
   - Read [`04_Tong_hop/UTOPIA_Canon_Tom_tat.md`](../../../04_Tong_hop/UTOPIA_Canon_Tom_tat.md) and [`references/utopia-canon-matrix.md`](./references/utopia-canon-matrix.md).
   - Never treat archived files in `01_Nguon_goc/` (versions `0.3`–`1.0`) as authoritative when they conflict with `1.1`/`1.2`/`0.8` canon notes (for example, `1.0` called the 12-year-old VITA patient "Mira", which was permanently corrected to **Nia Senn** in `1.1`).
   - Clearly label new exploratory details as **đề xuất** (e.g., `0.1` / `[ĐỀ XUẤT]`), never silently promoting them to locked canon.

2. **Apply JRPG Ludonarrative Translation Rules**
   - **Policy Beneath, People in Front**: Keep firmware licenses, debt formulas, legal thresholds (`4/6`, `5/6`, `6/6`), and state variables (`MEDICAL_REDUNDANCY`, `FOOD_BUFFER`, `CLEARING_BRIDGE`) in system logs/UI/state tracking. On screen, show physical objects and human stakes: locked sleep pods, trembling hands holding an invoice, a heart monitor's pulse, an unauthorized surgical tray.
   - **Distinct Arc Conflict Modes**: Prevent structural repetition across the six corporate arcs:
     - Arc I (`VITA`): Điều tra (Investigation)
     - Arc II (`LABORA`): Thương lượng (Negotiation)
     - Arc III (`DOMUS`): Sinh tồn (Survival)
     - Arc IV (`AURUM`): Đấu trí tài chính (Financial Duel)
     - Arc V (`SENTINEL`): Xét xử / Phán quyết (Judgment)
     - Arc VI (`MNEMOS`): Tranh luận bản sắc (Identity Debate)
   - **Combat & Slice-of-Life Balance**: Every arc needs human-motivated boss opposition (not just faceless security drones) and **at least 2 non-combat slice-of-life scenes** revealing character habits, fears, and relationships.
   - **Player Agency Protection**: Never use "gotcha" moral traps where every choice mechanically kills someone arbitrarily. Preparation variables determine the human cost of the endings, and Lyra's final decision in Ending III must emerge causally from the player's choices across the journey.

3. **Run Canon Validation Script After Drafting or Editing**
   - Run the automated canon checker against any created or modified Markdown/text file:
     ```bash
     python3 .agents/skills/jrpg-canon-guard/scripts/check_utopia_canon.py <path-to-file-or-dir>
     ```
   - Resolve all `ERROR` findings immediately and review any `WARNING` flags against [`references/utopia-canon-matrix.md`](./references/utopia-canon-matrix.md) before handing off to the user.
   - **Negation Wording Tip:** When writing explicit canon reminders in prose or checklists, place a direct negation prefix right before the guarded phrase (e.g., `không có quyền tự bãi nhiệm Selene`, `chưa từng đồng ý hợp nhất`, `không ký thay cho Kael`) rather than indirect phrasing like `"không do ... bãi nhiệm"` or `"gán sai ... đồng ý"`, so the automated scanner does not raise false positives.
