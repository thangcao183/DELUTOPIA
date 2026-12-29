"""Bổ sung kiểm tra cho UTOPIA, chạy từ thư mục gốc bằng Python 3."""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] /
                       ".agents/skills/jrpg-canon-guard/scripts"))
import check_utopia_canon as base

LEVELS = ("Thiếu", "Đủ cục bộ", "Bền vững")
VERDICTS = ("Giết Thane", "Không giết Thane")
STATES = dict.fromkeys(
    "MEDICAL_REDUNDANCY CIVIL_MANDATE RIN_RECORD LABOR_AUTONOMY FOOD_BUFFER "
    "CLEARING_BRIDGE SENTINEL_REFORM DREAM_SAFEGUARD".split(), LEVELS)
STATES["LYRA_BOUNDARY_STANCE"] = ("Giữ ranh giới", "Dao động", "Nghiêng về tháo khóa")
BOSS = "05_Boss_Cam_xuc_va_Bieu_hien_Bien.md"
SERA_FILES = ("02_Ho_so_Orin_Seraphine.md", "03_Ma_tran_Xung_dot_Nhom.md")
ARC = re.compile(r"\bArc\s+(VII|VI|IV|V|III|II|I)\b", re.I)
VOICE = set(STATES) | set("CLINICAL_EVIDENCE PATIENT_OVERSIGHT TESTED_PROTOCOL "
                          "NIA_CARE DATA_INTEGRITY NIA_STATUS".split())
RULES = {
    "VOICE": (r'[“"][^”"\n]{0,120}\b(?:' + "|".join(sorted(VOICE)) + r')\b[^”"\n]{0,100}[”"]',
              "Kiểm tra tên biến trong thoại, phân biệt với trích dẫn UI."),
    "SIGN": (r"Thane(?: Arkwright)? (?:đã )?ký thay (?:cho )?Kael",
             "Kael tự ký 47/47 trong Đêm 47."),
    "CORE": (r"[1-5]/6 (?:phiếu )?(?:là )?đủ (?:để )?(?:đổi|sửa|thay đổi) (?:mục tiêu|kiến trúc) (?:của )?(?:UTOPIA )?Core",
             "Đổi mục tiêu hoặc kiến trúc Core cần 6/6 ghế hợp lệ."),
    "NIA": (r"D01 (?:tự động|trực tiếp) (?:quyết định|ấn định) (?:ca mổ|số phận|D02)",
            "Đối chiếu D01 với quyết định điều trị riêng D02."),
    "RETURN": (r"\b(Rin|Seraphine|Thane|Nia) (?:đã |vừa )?(?:chết|tử vong)[^.!?;|]{0,70}\b\1 (?:vẫn |lại )?(?:tham chiến|xuất hiện|trực tiếp|nói)",
               "Xem lại nhánh tử vong, hồi tưởng và người thay thế."),
    "ENDING": (r"Lyra (?:tự ý )?tháo khóa (?:bất kể|bất chấp|không phụ thuộc) (?:mọi |các )?(?:lựa chọn|hành động|LYRA_BOUNDARY_STANCE)",
               "Kiểm tra ảnh hưởng của lựa chọn tích lũy lên Ending III."),
}
EARLY = {
    "TEAM": (r"Seraphine(?: Dune)? (?:trực tiếp |đã )?(?:tham chiến|gia nhập đội hình chiến đấu|tung (?:kỹ năng )?Kiểm Toán Sai Lệch|đứng trong đội hình chiến đấu)",
             "Đề xuất 1.2 [5B(i)] xếp Seraphine vào đội chiến đấu từ Arc IV."),
    "VOSS": (r"Lyra (?:đã )?(?:đối chất (?:với )?Kael về|giải mã toàn bộ) Hồ sơ Voss",
             "Đối chiếu tiến độ Hồ sơ Voss, đối chất khi chuyển Arc V → VI."),
}


def prose(lines):
    section = {}
    fence = None
    for n, raw in enumerate(lines, 1):
        if fence:
            if raw.strip() == fence:
                fence = None
            continue
        diagram = re.fullmatch(r"(`{3,}|~{3,})\s*mermaid", raw.strip(), re.I)
        if diagram:
            fence = diagram[1]
            continue
        line = raw.translate(str.maketrans("", "", "*`")).strip()
        arcs = ARC.findall(line.upper())
        heading = re.match(r"^(#+) ", line)
        if heading:
            depth = len(heading[1])
            section = {k: v for k, v in section.items() if k < depth}
            if arcs:
                section[depth] = arcs
        scope = arcs or section.get(max(section, default=0), [])
        rules = dict(RULES)
        if len(scope) == 1 and scope[0] in ("I", "II", "III"):
            rules.update(EARLY)
        for code, (pattern, msg) in rules.items():
            for match in re.finditer(pattern, line, re.I):
                if code == "VOICE" or not base.is_negated_editorial_reminder(line, match):
                    yield n, code, msg
                    break
        for sentence in re.split(r"[.!?;|]", line):
            if not re.search(r"\bDREAM\b", sentence, re.I):
                continue
            if re.search(r"(?:nhiều|[2-9]|\d{2,}|các) (?:trạm|phiên)|toàn (?:mạng|thành phố)", sentence, re.I):
                continue
            for m in re.finditer(r"\b(\d{1,6})\s*(chủ thể|người|phút)\b", sentence, re.I):
                limit = 20 if m[2].lower() == "phút" else 12
                if int(m[1]) > limit and not base.is_negated_editorial_reminder(sentence, m):
                    yield n, "DREAM", f"Đối chiếu {m[0]} với mức tạm dùng 12 chủ thể/20 phút mỗi phiên mỗi trạm."


def levels(cell):
    value = cell.partition("(")[0].strip()
    if value == "Bất kỳ":
        return LEVELS
    if value.startswith("≥") or "trở lên" in value:
        return LEVELS[1:] if "Đủ cục bộ" in value else ()
    return tuple(x for x in LEVELS if x in value)


def tables(path, lines):
    """Đọc đúng các bảng đề xuất 1.2, không suy diễn điều kiện từ lời kể."""
    rin = Counter()
    sera = {}
    states = {}
    headings = {}
    mode = state = None
    for n, raw in enumerate(lines, 1):
        line = raw.replace("*", "").replace("`", "").strip()
        if line.startswith("#"):
            state = None
            key = re.search(r"^### \d+\. (?:Trục Tâm lý Hợp nhất: )?([A-Z]+_[A-Z_]+)\b", line)
            if key and path.name == BOSS:
                state = key[1]
                if state in states or state not in STATES:
                    yield n, "STATE-ID", f"Kiểm tra biến trùng hoặc mới trong đề xuất 1.2 ({state})."
                states[state] = Counter()
                headings[state] = n
        if not line.startswith("|"):
            mode = None
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if "SENTINEL_REFORM" in cells and "RIN_RECORD" in cells and "Phán quyết với Thane" in cells:
            mode = "rin"
            rin_header = n
        elif "Số phận Seraphine" in cells and "CLEARING_BRIDGE" in line:
            if path.name == SERA_FILES[1]:
                yield n, "SERA-COPY", "Chỉ duy trì bảng Seraphine ở hồ sơ 02, mục 5.2."
            mode = "sera"
            sera_header = n
        elif line.startswith("|---"):
            continue
        elif mode == "rin":
            left, verdict, right, result = (cells + [""] * 4)[:4]
            verdict = verdict.partition("(")[0].strip()
            keys = list(product(levels(left), [verdict], levels(right)))
            if not keys or verdict not in VERDICTS or not result:
                yield n, "RIN-ROW", "Kiểm tra điều kiện hoặc kết cục Rin."
            else:
                rin.update(keys)
        elif mode == "sera":
            choice, condition, result, cause, reaction = (cells + [""] * 5)[:5]
            route = choice.partition(":")[0]
            cases = levels(condition)
            if route == "Đường 2":
                cases = ("đối trọng yếu",) if "đối trọng yếu" in condition else (
                    ("có bảo vệ",) if "bảo vệ" in condition else ())
            if not cases or not result or not cause or not reaction:
                yield n, "SERA-ROW", "Kiểm tra điều kiện, kết cục, nguyên nhân và hệ quả quan hệ của Seraphine."
            for case in cases:
                key = (route, case)
                fate = result.partition("(")[0].strip()
                if key in sera:
                    yield n, "SERA-DUP", f"Trùng trường hợp {key}."
                sera[key] = fate
        elif state and cells[0] not in ("Cấp độ", "Trạng thái Mô tả"):
            states[state][cells[0].partition("(")[0].strip()] += 1

    if rin or path.name == BOSS:
        expected = Counter(product(LEVELS, VERDICTS, LEVELS))
        if not rin:
            yield 1, "RIN-TABLE", "Thiếu bảng Rin hoặc không đọc được các dòng."
        elif rin != expected:
            yield rin_header, "RIN-COVER", f"Thiếu {list(expected-rin)}, trùng {list(rin-expected)}."
    if path.name == SERA_FILES[1] and not any(f"](./{SERA_FILES[0]})" in line for line in lines):
        yield 1, "SERA-LINK", "Thiếu liên kết tới bảng số phận ở hồ sơ 02."
    if sera or path.name == SERA_FILES[0]:
        expected = set(product(("Đường 1", "Đường 3"), LEVELS))
        expected.update(product(["Đường 2"], ("đối trọng yếu", "có bảo vệ")))
        if set(sera) != expected:
            yield sera_header if sera else 1, "SERA-COVER", f"Rà các trường hợp {sorted(expected ^ set(sera))}."
    if path.name == BOSS:
        for key, options in STATES.items():
            if states.get(key) != Counter(options):
                yield headings.get(key, 1), "STATE-LEVEL", f"Đối chiếu bảng {key} với ba mức {options}."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="*", default=["02_Kich_ban_hien_co", "04_Tong_hop"])
    parser.add_argument("--include-historical", action="store_true")
    args = parser.parse_args()
    files = sorted(set(base.collect_targets(args.targets, args.include_historical)))
    if not files or any(not Path(t).exists() for t in args.targets):
        parser.error("Đường dẫn không tồn tại hoặc không có tệp .md/.txt hợp lệ.")
    findings = []
    package = Path("02_Kich_ban_hien_co/Character_Arc_1.2_De_xuat")
    if any(Path(t).resolve() in (package.resolve(), *package.resolve().parents) for t in args.targets):
        for name in (*SERA_FILES, BOSS):
            if not (package / name).is_file():
                findings.append(base.Finding("WARNING", "MISSING", package / name, 1,
                                             "Thiếu nguồn đối chiếu bảng đề xuất 1.2."))
    for path in files:
        findings.extend(base.scan_file(path))
        lines = path.read_text(encoding="utf-8").splitlines()
        for scan in (prose(lines), tables(path, lines)):
            for n, code, message in scan:
                findings.append(base.Finding("WARNING", code, path, n, message))
    for item in findings:
        print(f"[{item.level}] {item.code} — {item.path}:{item.line_no}  {item.message}")
    errors = sum(item.level == "ERROR" for item in findings)
    print(f"{len(files)} tệp, {errors} ERROR, {len(findings)-errors} WARNING.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
