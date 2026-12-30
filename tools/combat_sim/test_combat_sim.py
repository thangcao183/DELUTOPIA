"""Comprehensive automated unit, ObjectiveState, supported_effects, Capstone, Build & Enemy Framework tests (3d.2b-1)."""

from __future__ import annotations

import copy
import unittest

from tools.combat_sim.builder import BuildValidationError, validate_and_build_unit, validate_party_builds
from tools.combat_sim.economy import int_pct_ceil, run_economy_stress
from tools.combat_sim.enemy_ai import instantiate_enemy, load_enemy_templates, select_enemy_action
from tools.combat_sim.engine import CombatSimulator, calc_effective_tp_cost, calc_status_res
from tools.combat_sim.metrics import aggregate_metrics, extract_run_metrics
from tools.combat_sim.progression import ap_at, ap_cap, auto_stats_at, sp_at, weapon_stat_at
from tools.combat_sim.schemas import load_arc_encounters, load_encounters, load_equipment, load_json


class TestRegressionAndStrictObjectives(unittest.TestCase):
    def test_all_seven_regression_fixtures_pass_all_3_modes(self) -> None:
        encounters = load_encounters()
        self.assertEqual(len(encounters), 7)
        for eid, enc in encounters.items():
            for mode in ("standard", "adverse", "seeded_rng"):
                state = CombatSimulator(mode=mode, seed=47 if mode == "seeded_rng" else None).run_encounter(enc)
                self.assertEqual(state.audit_issues, [], f"{eid} [{mode}]: {state.audit_issues}")
                self.assertEqual(state.outcome, "VICTORY", f"{eid} [{mode}]: {state.outcome_reason}")

    def test_dream_rejects_out_of_order_and_forged_events(self) -> None:
        # 1. Attempting debate BEFORE clearing Magnetic Anchor
        enc1 = copy.deepcopy(load_encounters()["dream_lv30_sync0"])
        enc1["rounds"][0][0] = {"actor": "lyra", "skill": "objective_action", "target": "solen", "obj_event": "debate_step"}
        st1 = CombatSimulator("standard").run_encounter(enc1)
        self.assertIn("INVALID_OBJECTIVE_ORDER", {i.code for i in st1.audit_issues})
        self.assertNotEqual(st1.outcome, "VICTORY")

        # 2. Attempting Page 4 + Emergency Exit at V2 before 3/3 debate
        enc2 = copy.deepcopy(load_encounters()["dream_lv30_sync0"])
        enc2["rounds"][1][0] = {"actor": "lyra", "skill": "objective_action", "target": "solen", "obj_events": ["debate_step", "page4_presented", "emergency_exit_triggered"]}
        st2 = CombatSimulator("standard").run_encounter(enc2)
        self.assertIn("INVALID_OBJECTIVE_ORDER", {i.code for i in st2.audit_issues})

        # 3. Attempting Kael forging Lyra's debate_step
        enc3 = copy.deepcopy(load_encounters()["dream_lv30_sync0"])
        enc3["rounds"][1][1] = {"actor": "kael", "skill": "objective_action", "target": "solen", "obj_event": "debate_step"}
        st3 = CombatSimulator("standard").run_encounter(enc3)
        self.assertIn("INVALID_OBJECTIVE_EVENT", {i.code for i in st3.audit_issues})

    def test_argus_rejects_basic_attack_advancing_rin_and_proves_honest_stb90_limit(self) -> None:
        # 1. Kael basic_phys CANNOT advance Rin escort!
        enc_bad = copy.deepcopy(load_encounters()["argus_lv22_3p"])
        enc_bad["rounds"][2][1] = {"actor": "kael", "skill": "basic_phys", "target": "wall_pwr", "obj_event": "rin_escort_step"}
        st_bad = CombatSimulator("standard").run_encounter(enc_bad)
        self.assertIn("INVALID_OBJECTIVE_EVENT", {i.code for i in st_bad.audit_issues})

        # 2. Honest check: wall_pwr has ORIGINAL STB=90 (NOT lowered!). One Clamp from Orin deals 51 STB -> leaves 39 STB > 0!
        # Attempting clean_detach after 1 Clamp MUST fail audit (proving no 1-turn non-destructive disable at STB=90!)
        enc_nd = copy.deepcopy(load_encounters()["argus_lv22_3p"])
        self.assertEqual(enc_nd["enemies"][0]["stb"], 90)
        enc_nd["rounds"][1][2] = {"actor": "orin", "skill": "clamp_lock_clean", "target": "wall_pwr"}
        enc_nd["rounds"][2][1] = {"actor": "kael", "skill": "clean_detach_action", "target": "wall_pwr"}
        st_nd = CombatSimulator("standard").run_encounter(enc_nd)
        self.assertEqual(st_nd.units["wall_pwr"].stb, 39)
        self.assertIn("INVALID_EQUIPMENT_OR_STATE", {i.code for i in st_nd.audit_issues})
        self.assertNotEqual(st_nd.outcome, "VICTORY")

    def test_kors_order_validation_blocks_pin_pull_before_frame_cut(self) -> None:
        enc = copy.deepcopy(load_encounters()["kors_lv9_build_a"])
        enc["rounds"][4][1] = {"actor": "kael", "skill": "priority_guard", "target": "self"}  # Skip frame cut in V5
        st = CombatSimulator("standard").run_encounter(enc)
        self.assertIn("INVALID_OBJECTIVE_ORDER", {i.code for i in st.audit_issues})


class TestEverySupportedEffectAndDefensiveCapstone(unittest.TestCase):
    def test_lyra_a1_passive_adds_10_stb_and_auto_tp_reduction_works(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        # Compare Lyra WITH lyra_a1_passive vs WITHOUT lyra_a1_passive
        p_with = copy.deepcopy(profiles["lyra_lv8_ls03"])
        p_without = copy.deepcopy(profiles["lyra_lv8_ls03"])
        p_without["sp_nodes"].remove("lyra_a1_passive")
        p_without["sp_nodes"].remove("lyra_a2_active")  # Respect Tier-2 >=2 SP prereq!
        u_with = validate_and_build_unit("l_with", p_with).unit
        u_without = validate_and_build_unit("l_without", p_without).unit
        self.assertEqual(u_with.tech_stb_bonus, 10)
        self.assertEqual(u_without.tech_stb_bonus, 0)

        enc = {
            "id": "stb_test", "title": "STB passive test", "arc": 2, "is_dream": False,
            "enemies": [{"id": "d", "name": "D", "init": 1, "hp": 500, "stb": 200, "pdef": 10, "tdef": 10, "pwr": 1, "wpn": 1, "script": [{"action": "none"}]}],
            "rounds": [[{"actor": "lyra", "skill": "circuit_isolate", "target": "d"}]],
            "objective_config": {"type": "all_enemies_down"},
        }
        st1 = CombatSimulator("standard").run_encounter(enc, party_override=[u_with])
        st2 = CombatSimulator("standard").run_encounter(enc, party_override=[u_without])
        # Exact +10 STB delta proven in live combat!
        self.assertEqual(st2.units["d"].stb - st1.units["d"].stb, 10)

        # Verify AUTO TP reduction on built UTOPIA unit (Kael K1+1 = UTOPIA -> -5 TP on shock_baton 25 -> 20 TP, no flag needed!)
        kael = validate_and_build_unit("k_tp", profiles["kael_lv8_ls03"]).unit
        enc_tp = copy.deepcopy(enc)
        enc_tp["rounds"] = [[{"actor": "kael", "skill": "shock_baton", "target": "d"}]]
        st_tp = CombatSimulator("standard").run_encounter(enc_tp, party_override=[kael])
        self.assertEqual(st_tp.units["kael"].tp, 10)  # Started 30, spent 20 (25 - 5 UTOPIA auto!) -> 10 TP!

    def test_kael_a1_b1_passives_orin_b1_passive_indep1_and_sync1(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        # Kael A-T1 passive (+10 TP & +15% next skill dmg on counter)
        kael_a = validate_and_build_unit("ka", profiles["kael_lv5_arc1"]).unit
        self.assertEqual(kael_a.counter_bonus_tp, 10)
        # Kael B-T1 passive (+15% PDEF while guarding)
        kael_b = validate_and_build_unit("kb", profiles["kael_lv9_arc2"]).unit
        self.assertAlmostEqual(kael_b.guard_pdef_bonus_pct, 0.15)
        # Orin B-T1 passive (-5 TP on rigging skills automatically)
        orin_b = validate_and_build_unit("ob", profiles["orin_lv9_arc2"]).unit
        self.assertEqual(orin_b.rigging_tp_red, 5)
        enc_rig = {
            "id": "rig_tp", "title": "Rig TP test", "arc": 2, "is_dream": False,
            "enemies": [{"id": "d", "name": "D", "init": 1, "hp": 500, "stb": 200, "pdef": 10, "tdef": 10, "pwr": 1, "wpn": 1, "script": [{"action": "none"}]}],
            "rounds": [[{"actor": "orin", "skill": "clamp_lock_clean", "target": "d"}]],
            "objective_config": {"type": "all_enemies_down"},
        }
        st_r = CombatSimulator("standard").run_encounter(enc_rig, party_override=[orin_b])
        self.assertEqual(st_r.units["orin"].tp, 10)  # 30 - (25 - 5 rigging) = 10 TP!
        # indep_1 (+10 TP start V2 when Nấc 0) & sync_1 (0.62x shared guard!)
        kael_6 = validate_and_build_unit("k6", profiles["kael_lv30_arc6"]).unit
        self.assertTrue(kael_6.indep1_active)
        self.assertAlmostEqual(kael_6.sync1_guard_mult, 0.62)

    def test_defensive_capstone_is_active_only_timed_and_blocks_offensive_second_reaction(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        kael = validate_and_build_unit("k_cap", profiles["kael_lv35_endgame_b"]).unit
        # Learning kael_b4_cap does NOT permanently raise max_reactions!
        self.assertEqual(kael.max_reactions, 1)
        self.assertEqual(kael.defensive_capstone_rounds, 0)
        self.assertIn("capstone_kael_anchor", kael.unlocked_skills)

        # Activate capstone_kael_anchor in V1 (TP 35 -> need start TP 40) -> active in V1, V2, V3 (2 full rounds after V1), expires end V3!
        kael.tp = 50
        lyra = validate_and_build_unit("l_cap", profiles["lyra_lv35_arc7"]).unit
        orin = validate_and_build_unit("o_cap", profiles["orin_lv35_arc7"]).unit
        # Build battle where enemy attacks Orin TWICE in V2 while Kael has capstone active & anchor_split on Orin -> 2 defensive reactions ALLOWED!
        enc_cap = {
            "id": "cap_test", "title": "Capstone defensive reaction test", "arc": 7, "is_dream": False,
            "enemies": [{
                "id": "e", "name": "E", "init": 10, "hp": 2000, "stb": 200, "pdef": 20, "tdef": 20, "pwr": 30, "wpn": 30,
                "script": [
                    {"round": 1, "action": "none"},
                    {"round": 2, "action": "multi_attack", "attacks": [{"target": "orin", "mult": 1.0}, {"target": "orin", "mult": 1.0}]},
                    {"round": 3, "action": "none"},
                    {"round": 4, "action": "multi_attack", "attacks": [{"target": "orin", "mult": 1.0}, {"target": "orin", "mult": 1.0}]},
                ],
            }],
            "rounds": [
                [{"actor": "kael", "skill": "capstone_kael_anchor", "target": "self"}, {"actor": "orin", "skill": "priority_guard", "target": "self"}],
                [{"actor": "kael", "skill": "anchor_split", "target": "orin"}, {"actor": "orin", "skill": "priority_guard", "target": "self"}],
                [{"actor": "kael", "skill": "priority_guard", "target": "self"}, {"actor": "orin", "skill": "priority_guard", "target": "self"}],
                [{"actor": "kael", "skill": "anchor_split", "target": "orin"}, {"actor": "orin", "skill": "priority_guard", "target": "self"}],
            ],
            "objective_config": {"type": "all_enemies_down"},
        }
        st_cap = CombatSimulator("standard").run_encounter(enc_cap, party_override=[kael, orin])
        self.assertEqual(st_cap.audit_issues, [])
        # Verify V2 absorbed BOTH hits via Anchor Brace Split, whereas V4 (after capstone expired!) only absorbed 1st hit!
        v2_enemy_log = [l for l in st_cap.logs if l.round_num == 2 and l.phase == "ENEMY"][0]
        v4_enemy_log = [l for l in st_cap.logs if l.round_num == 4 and l.phase == "ENEMY"][0]
        self.assertEqual(v2_enemy_log.detail.count("San tải 0.50x"), 2)
        self.assertEqual(v4_enemy_log.detail.count("San tải 0.50x"), 1)

        # Verify offensive 2nd reaction (Overdrive) is BLOCKED even while defensive Capstone is active!
        kael2 = validate_and_build_unit("k_cap2", profiles["kael_lv35_endgame_b"]).unit
        kael2.tp = 80
        orin2 = validate_and_build_unit("o_cap2", profiles["orin_lv35_arc7"]).unit
        orin2.tp = 80
        sim = CombatSimulator("standard")
        st_off = sim.build_state(enc_cap, party_override=[kael2, orin2])
        st_off.round_num = 2
        orin2.defensive_capstone_rounds = 2
        orin2.reactions_used = 1  # Already used its 1 standard reaction!
        sim._consume_reaction(st_off, orin2, is_defensive=False, label="Overdrive")
        self.assertIn("ACTION_BUDGET_EXCEEDED", {i.code for i in st_off.audit_issues})


class TestBuildValidationAndEnemyFramework(unittest.TestCase):
    def test_validates_module_arc_inherited_ownership_unique_relics_and_unlearned_skills(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        # 1. Module from future Arc (analog_tape_2 min_arc=6 in Arc 2)
        p_mod = copy.deepcopy(profiles["lyra_lv8_ls03"])
        p_mod["module_id"] = "analog_tape_2"
        with self.assertRaises(BuildValidationError):
            validate_and_build_unit("bad_mod_arc", p_mod)

        # 2. Inherited terminal while Seraphine is present in party
        r_s = validate_and_build_unit("s", profiles["seraphine_lv20_aurum"])
        p_l = copy.deepcopy(profiles["lyra_lv22_argus"])
        p_l["encounter_arc"] = 4
        with self.assertRaises(BuildValidationError):
            validate_and_build_unit("bad_inh_arc4", p_l)

        r_l5 = validate_and_build_unit("l5", profiles["lyra_lv22_argus"])
        p_s5 = copy.deepcopy(profiles["seraphine_lv20_aurum"])
        p_s5["encounter_arc"] = 5
        r_s5 = validate_and_build_unit("s5", p_s5)
        with self.assertRaises(BuildValidationError):
            validate_party_builds([r_l5, r_s5], encounter_arc=5)

        # 3. Duplicate unique relic weapon in party (synthetic check)
        r_k = validate_and_build_unit("k", profiles["kael_lv22_argus"])
        r_k_dup = copy.deepcopy(r_k)
        r_k_dup.unit.id = "kael_clone"
        r_k.weapon_id = "K6"
        r_k_dup.weapon_id = "K6"
        with self.assertRaises(BuildValidationError):
            validate_party_builds([r_k, r_k_dup], encounter_arc=5)

        # 4. Built unit using an UNLEARNED skill in combat triggers UNLEARNED_SKILL_USED!
        kael5 = validate_and_build_unit("k5", profiles["kael_lv5_arc1"]).unit
        enc_unl = {
            "id": "unl", "title": "Unlearned test", "arc": 1, "is_dream": False,
            "enemies": [{"id": "d", "name": "D", "init": 1, "hp": 300, "stb": 100, "pdef": 10, "tdef": 10, "pwr": 1, "wpn": 1, "script": [{"action": "none"}]}],
            "rounds": [[{"actor": "kael", "skill": "shock_baton", "target": "d"}]],  # Lv 5 Kael hasn't learned T2 shock_baton!
            "objective_config": {"type": "all_enemies_down"},
        }
        st_unl = CombatSimulator("standard").run_encounter(enc_unl, party_override=[kael5])
        self.assertIn("UNLEARNED_SKILL_USED", {i.code for i in st_unl.audit_issues})

    def test_exact_18_world_bible_enemy_templates_and_state_based_ai(self) -> None:
        templates = load_enemy_templates()
        self.assertEqual(len(templates), 18)
        indices = sorted(t["index"] for t in templates.values())
        self.assertEqual(indices, list(range(1, 19)))
        # Verify state-based AI switches skill dynamically when condition changes (Shared Perfusion Node heals <75% HP!)
        node = instantiate_enemy("shared_perfusion_node", level=5)
        enc_ai = {"id": "ai", "title": "AI", "arc": 1, "is_dream": False, "party": [{"id": "k", "name": "K", "level": 5, "hp": 300, "init": 10, "vit": 15, "pwr": 15, "agi": 10, "tec": 10, "res": 10, "foc": 10, "pdef": 15, "tdef": 15, "wpn": 20}], "enemies": [], "rounds": []}
        st = CombatSimulator("standard").build_state(enc_ai)
        st.units[node.id] = node
        dec_full = select_enemy_action(node, st, templates)
        self.assertEqual(dec_full.skill_id, "pulse_surge")
        node.hp = int(node.max_hp * 0.50)
        dec_low = select_enemy_action(node, st, templates)
        self.assertEqual(dec_low.skill_id, "perfusion_regen")

    def test_all_seven_arc_real_build_encounters_and_metrics_schema(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        arc_encs = load_arc_encounters()
        self.assertEqual(len(arc_encs), 7)
        runs = []
        for eid, enc in arc_encs.items():
            for mode in ("standard", "adverse", "seeded_rng"):
                reports = [validate_and_build_unit(pid, profiles[pid]) for pid in enc["party_profiles"]]
                validate_party_builds(reports, enc["arc"])
                st = CombatSimulator(mode=mode, seed=47 if mode == "seeded_rng" else None).run_encounter(enc, party_override=[r.unit for r in reports])
                self.assertEqual(st.audit_issues, [], f"{eid} [{mode}]: {st.audit_issues}")
                self.assertEqual(st.outcome, "VICTORY", f"{eid} [{mode}]: {st.outcome_reason}")
                runs.append(extract_run_metrics(st))
        agg = aggregate_metrics(runs)
        self.assertEqual(agg.total_runs, 21)
        self.assertEqual(agg.win_rate, 100.0)
        self.assertEqual(agg.total_civilian_loss, 0)

    def test_economy_29k_vs_27k_and_exact_integer_ceil(self) -> None:
        # Verify exact integer ceiling avoids IEEE-754 float error (e.g. 580 * 1.10 must be 638, not 639!)
        self.assertEqual(int_pct_ceil(580, 10), 638)
        self.assertEqual(int_pct_ceil(360, 10), 396)
        self.assertEqual(int_pct_ceil(360, 30), 468)
        r29_max = run_economy_stress(30, 2, use_experimental_29k=True)
        r27_max = run_economy_stress(30, 2, use_experimental_29k=False)
        self.assertEqual(r29_max.total_income, 29000)
        self.assertEqual(r27_max.total_income, 27000)
        self.assertGreater(r29_max.min_balance, 0)
        self.assertLess(r27_max.end_balance, 0)

    def test_living_consciousness_1hp_floor_and_occupied_machine_civilian_loss(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        # 1. Living consciousness (The Choir) NEVER drops below 1 HP from accidental direct damage!
        orin30 = validate_and_build_unit("o30", profiles["orin_lv30_arc6"]).unit
        choir = instantiate_enemy("the_choir", level=30, instance_id="choir")
        choir.hp = 10  # Nearly empty HP
        enc_c = {
            "id": "choir_floor", "title": "Choir 1HP floor", "arc": 6, "is_dream": True,
            "enemies": [], "rounds": [[{"actor": "orin", "skill": "basic_phys", "target": "choir"}]],
            "objective_config": {"type": "dream_rescue_choir", "required_splits": 3},
        }
        sim = CombatSimulator("standard")
        st_c = sim.build_state(enc_c, party_override=[orin30])
        st_c.units["choir"] = choir
        # Run round 1 directly via run_encounter by passing choir inside encounter
        enc_c2 = copy.deepcopy(enc_c)
        enc_c2["enemies"] = [{"id": "choir", "template_id": "the_choir", "level": 30}]
        st_c2 = sim.run_encounter(enc_c2, party_override=[orin30])
        self.assertGreaterEqual(st_c2.units["choir"].hp, 1)

        # 2. Breaking Dead-Man Press Rig chest (HP -> 0) causes civilian_loss = 1 & DEFEAT!
        orin22 = validate_and_build_unit("o22", profiles["orin_lv22_argus"]).unit
        enc_dm = {
            "id": "dm_fail", "title": "Dead-Man chest break", "arc": 2, "is_dream": False,
            "enemies": [{"id": "press_rig", "template_id": "dead_man_press_rig", "level": 9}],
            "rounds": [
                [{"actor": "orin", "skill": "prewar_piston_orin", "target": "press_rig"}],
                [{"actor": "orin", "skill": "offline_piston", "target": "press_rig"}],
            ],
            "objective_config": {"type": "clean_detach_target", "clean_part": "press_rig:escape_pin"},
        }
        orin22.tp = 100
        st_dm = CombatSimulator("standard").run_encounter(enc_dm, party_override=[orin22])
        self.assertEqual(st_dm.outcome, "DEFEAT")
        self.assertEqual(st_dm.objective.civilian_loss, 1)

    def test_kael_a1_passive_counter_tp_and_b1_guard_pdef_in_live_combat(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        # Kael A-T1 passive (+10 TP on counter hit) vs without
        p_a = copy.deepcopy(profiles["kael_lv5_arc1"])
        p_no = copy.deepcopy(profiles["kael_lv5_arc1"])
        p_no["sp_nodes"].remove("kael_a1_passive")
        u_a = validate_and_build_unit("ka_w", p_a).unit
        u_no = validate_and_build_unit("ka_wo", p_no).unit
        enc = {
            "id": "cnt_p", "title": "Counter passive", "arc": 1, "is_dream": False,
            "enemies": [{"id": "e", "name": "E", "init": 10, "hp": 300, "stb": 100, "pdef": 10, "tdef": 10, "pwr": 15, "wpn": 18, "script": [{"action": "phys_attack", "target": "kael", "mult": 1.0}]}],
            "rounds": [[{"actor": "kael", "skill": "counter_stance", "target": "self"}]],
            "objective_config": {"type": "all_enemies_down"},
        }
        st_a = CombatSimulator("standard").run_encounter(enc, party_override=[u_a])
        st_no = CombatSimulator("standard").run_encounter(enc, party_override=[u_no])
        self.assertEqual(st_a.units["kael"].tp - st_no.units["kael"].tp, 10)
        self.assertAlmostEqual(st_a.units["kael"].counter_next_dmg_bonus, 0.15)

        # Kael B-T1 passive (+15% PDEF while guarding) vs without -> takes strictly less damage!
        pb_w = copy.deepcopy(profiles["kael_lv9_arc2"])
        pb_wo = copy.deepcopy(profiles["kael_lv9_arc2"])
        pb_wo["sp_nodes"].remove("kael_b1_passive")
        pb_wo["sp_nodes"].remove("kael_b2_equip")  # Keep T2 prereq valid
        ub_w = validate_and_build_unit("kb_w", pb_w).unit
        ub_wo = validate_and_build_unit("kb_wo", pb_wo).unit
        enc_g = copy.deepcopy(enc)
        enc_g["enemies"][0]["pwr"] = 30
        enc_g["enemies"][0]["wpn"] = 30
        enc_g["rounds"] = [[{"actor": "kael", "skill": "priority_guard", "target": "self"}]]
        stb_w = CombatSimulator("standard").run_encounter(enc_g, party_override=[ub_w])
        stb_wo = CombatSimulator("standard").run_encounter(enc_g, party_override=[ub_wo])
        self.assertGreater(stb_w.units["kael"].hp, stb_wo.units["kael"].hp)

    def test_indep1_v2_tp_and_sync1_062_guard_in_live_combat(self) -> None:
        profiles = load_json("builds.json")["profiles"]
        k_sync = validate_and_build_unit("ks", profiles["kael_lv30_arc6"]).unit
        o_sync = validate_and_build_unit("os", profiles["orin_lv30_arc6"]).unit
        # Also test indep_1: Kael starts V1 at 30 TP, guards (+20=50), start of V2 NOT in sync -> +10 TP from indep_1!
        enc_i = {
            "id": "indep_t", "title": "Indep1 & Sync1", "arc": 6, "is_dream": True,
            "enemies": [{"id": "s", "name": "S", "init": 10, "hp": 999, "stb": 999, "pdef": 50, "tdef": 50, "tec": 56, "wpn": 60, "script": [
                {"round": 1, "action": "none"},
                {"round": 2, "action": "dual_tech_attack", "targets": ["kael", "orin"], "mult": 1.45},
            ]}],
            "rounds": [
                [{"actor": "kael", "skill": "priority_guard", "target": "self"}, {"actor": "orin", "skill": "priority_guard", "target": "self"}],
                [{"round_setup": "enable_sync_1", "pair": ["kael", "orin"]}, {"actor": "kael", "skill": "basic_phys", "target": "s"}, {"actor": "orin", "skill": "basic_phys", "target": "s"}],
            ],
            "objective_config": {"type": "all_enemies_down"},
        }
        st = CombatSimulator("standard").run_encounter(enc_i, party_override=[k_sync, o_sync])
        # Verify Sync 1 log specifically used 0.62x instead of 0.70x AND indep_1 did NOT cheese +10 TP when Sync enabled in V2!
        v2_enemy = [l for l in st.logs if l.round_num == 2 and l.phase == "ENEMY"][0]
        self.assertIn("0.62x", v2_enemy.detail)
        v2_kael = [l for l in st.logs if l.round_num == 2 and l.actor_id == "kael"][0]
        self.assertEqual(v2_kael.tp_before, 50)
        # Now stay in Nấc 0 at V2 -> indep_1 DOES grant +10 TP (50 -> 60 TP)!
        k_n0 = validate_and_build_unit("kn0", profiles["kael_lv30_arc6"]).unit
        enc_n0 = copy.deepcopy(enc_i)
        enc_n0["rounds"][0] = [{"actor": "kael", "skill": "priority_guard", "target": "self"}]
        enc_n0["rounds"][1] = [{"actor": "kael", "skill": "basic_phys", "target": "s"}]
        enc_n0["enemies"][0]["script"][1] = {"round": 2, "action": "none"}
        st_n0 = CombatSimulator("standard").run_encounter(enc_n0, party_override=[k_n0])
        v2_n0 = [l for l in st_n0.logs if l.round_num == 2 and l.actor_id == "kael"][0]
        self.assertEqual(v2_n0.tp_before, 60)


if __name__ == "__main__":
    unittest.main()
