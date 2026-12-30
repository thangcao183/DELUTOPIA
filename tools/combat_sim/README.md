# DELUTOPIA Combat Simulator (`tools/combat_sim/` — Đợt 3d.1)

Công cụ Python 3 cục bộ (chỉ dùng thư viện chuẩn, **không cài dependency ngoài**) phục vụ mô phỏng tất định, kiểm tra bất biến luật chiến đấu và đối chiếu 5 trận mẫu trong [DELUTOPIA_He_thong_Chien_dau_0.2.md](../../02_Kich_ban_hien_co/DELUTOPIA_He_thong_Chien_dau_0.2.md).

## Cấu trúc thư mục
- `data/`: Dữ liệu tách hoàn toàn khỏi mã xử lý bằng JSON (`characters.json`, `equipment.json`, `skills.json`, `encounters.json`).
- `schemas.py`: Định nghĩa cấu trúc dữ liệu (`Stats`, `Equipment`, `Skill`, `PartState`, `UnitState`, `StatusEffect`, `BattleState`) và bộ nạp JSON.
- `progression.py`: Bộ tính `Level 1–40`, `EXP`, `AP` + trần `max(1, floor(AP × 40%))`, `SP`, chu kỳ tăng trưởng tự động 4 cấp và nội suy vũ khí `+0/+1/+2/+3`.
- `engine.py`: Bộ mô phỏng chiến đấu tất định (`standard 1.00`, `adverse 0.95/1.05`, `seeded_rng`) kèm kiểm thử bất biến trực tiếp (âm `TP`, vượt ngân sách hành động, sai `INIT`, trang bị/thiết bị kế thừa sai, vượt trần `Chain`, phá nhầm `Part HP` khi `[TÁCH SẠCH]`).
- `run_sim.py`: Chạy toàn bộ 7 kịch bản (5 trận mẫu + các nhánh build/Sync) và báo cáo trực tiếp mọi sai lệch so với tài liệu gốc.
- `test_combat_sim.py`: Bộ `unittest` gồm kiểm tra dữ liệu, 7 kịch bản trên 3 chế độ và các ca tiêm lỗi (*fault-injection*).

## Lệnh chạy cục bộ
```bash
python3 tools/combat_sim/run_sim.py --mode all --seed 47
python3 -m unittest discover -s tools/combat_sim -v
```
