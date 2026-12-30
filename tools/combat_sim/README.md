# DELUTOPIA Combat Simulator (`tools/combat_sim/` — Đợt 3d.2b-1)

Công cụ Python 3 cục bộ (thuần thư viện chuẩn, **0 dependency ngoài**) tách hoàn toàn dữ liệu JSON khỏi mã xử lý để kiểm chứng công thức, `ObjectiveState` nghiêm ngặt, 18 mẫu kẻ địch World Bible Tập 7, AI theo trạng thái, bộ dựng build thực tế, kinh tế `29.000 Cred` và schema telemetry.

## Cấu trúc thư mục
- `data/`: 9 tệp JSON tách khỏi mã: `characters.json`, `equipment.json`, `armor.json`, `skill_trees.json`, `skills.json`, `builds.json`, `encounters.json` (7 fixture regression), `enemies.json` (đúng 18 mẫu World Bible Tập 7), `arc_encounters.json` (7 trận build động Arc I–VII).
- `schemas.py` & `progression.py`: Schema chuẩn & bộ tính `Lv 1–40`, `EXP`, `AP`, `SP`, 28 vũ khí `+0/+1/+2/+3`.
- `builder.py`: Dựng `BattleStats` động không nhập tay, xác thực `AP/SP`/Level/Tier/Arc/Module `min_arc`/Inherited Terminal/Unique relics/kỹ năng đã học, và báo cáo tường minh `supported` vs. `unsupported` effects.
- `enemy_ai.py`: Khởi tạo 18 mẫu kẻ địch theo cấp & chọn hành động động theo trạng thái trận đấu.
- `engine.py`: Bộ mô phỏng chiến đấu tất định (`standard 1.00`, `adverse 0.95/1.05`, `seeded_rng`) với kiểm tra nghiêm ngặt thứ tự mục tiêu, Capstone phòng thủ có thời hạn, khóa an toàn `1 HP` ý thức sống và kiểm thử bất biến trực tiếp.
- `economy.py`: Stress test ngân sách mạch chính `29.000 Cred` (đối chiếu `27.000 Cred`) dùng làm tròn trần số nguyên chính xác.
- `metrics.py`: Schema ghi nhận `Win Rate`, `Clean Victory Rate`, `Average Rounds`, `HP/Item Consumption`, `Heat`, `Joint Stress`, `Civilian Loss`, `Infrastructure Damage`.
- `run_sim.py` & `test_combat_sim.py`: CLI thực thi và bộ `14` `unittest` tự động.

## Lệnh chạy cục bộ
```bash
python3 tools/combat_sim/run_sim.py --suite all --mode all --seed 47 --economy
python3 -m unittest discover -s tools/combat_sim -v
```
