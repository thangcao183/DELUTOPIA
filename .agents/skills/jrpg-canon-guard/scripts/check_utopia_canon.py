#!/usr/bin/env python3
"""
UTOPIA Canon & Narrative Continuity Checker (v1.1).
Scans Markdown/text drafts by normalized paragraphs so hard-wrapped lines
(e.g., from .docx exports) never hide canon regressions.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
from dataclasses import dataclass


@dataclass
class Finding:
    level: str  # "ERROR" | "WARNING"
    code: str
    path: pathlib.Path
    line_no: int
    message: str


@dataclass
class Rule:
    level: str
    code: str
    pattern: re.Pattern[str]
    message: str
    allow_negation_guard: bool = True


NEGATION_PREFIX_RE = re.compile(
    r"(?:không\s+(?:có|dùng|được|phải|đồng\s+nghĩa|mặc\s+định|tự\s+bãi|tự\s+động|tự\s+viết|viết|nên|bao\s+giờ|hề)|"
    r"chưa\s+từng|cấm|tránh|đừng|không\s+thể)",
    re.IGNORECASE,
)


RULES: list[Rule] = [
    Rule(
        level="ERROR",
        code="CANON-MIRA-NIA-CONFLATION",
        pattern=re.compile(
            r"(cô bé\s+12\s+tuổi\s+tên\s+Mira|"
            r"Mira\b[^.!?]{0,45}12\s+tuổi|"
            r"Mira\b[^.!?]{0,55}(?:cấy\s+ghép\s+tim|ghép\s+tim)|"
            r"(?:cấy\s+ghép\s+tim|ghép\s+tim)[^.!?]{0,45}\bMira\b)",
            re.IGNORECASE,
        ),
        message="Nhầm lẫn Mira Ahn (19 tuổi, mất ở Đêm 47) với Nia Senn (12 tuổi, bệnh nhân ghép tim ở Arc I VITA).",
    ),
    Rule(
        level="ERROR",
        code="CANON-KAEL-FAKE-MEMORY",
        pattern=re.compile(
            r"(ký\s+ức\s+giả[^.!?]{0,65}(?:xóa\s+tội|tẩy\s+trắng|Đêm\s+47|cấy\s+vào\s+Kael)|"
            r"cấy\s+ký\s+ức\s+giả[^.!?]{0,55}Kael|"
            r"Kael\s+không\s+phải\s+người\s+đã\s+(?:ra\s+lệnh|ký))",
            re.IGNORECASE,
        ),
        message="Vi phạm bất biến Kael Ryn: Kael có tội thật trong Đêm 47, cấm dùng twist ký ức giả để xóa tội.",
    ),
    Rule(
        level="ERROR",
        code="CANON-DREAM-WIRELESS-BYPASS",
        pattern=re.compile(
            r"(DREAM[^.!?]{0,65}(?:phát\s+sóng\s+toàn\s+cầu|xuyên\s+qua\s+trạm\s+cách\s+ly|"
            r"điều\s+khiển\s+từ\s+xa\s+dù\s+đã\s+ngắt\s+vật\s+lý|hồi\s+sinh))",
            re.IGNORECASE,
        ),
        message="Vi phạm giới hạn kỹ thuật DREAM: cần trạm cục bộ, điện/làm mát, không xuyên cách ly vật lý và không hồi sinh ai.",
    ),
    Rule(
        level="ERROR",
        code="CANON-PATIENT-COUNCIL-DISMISS-SELENE",
        pattern=re.compile(
            r"(Selene[^.!?]{0,65}Hội\s+đồng\s+bệnh\s+nhân[^.!?]{0,55}(?:bãi\s+nhiệm|bất\s+tín\s+nhiệm|rời\s+ghế|mất\s+ghế)|"
            r"Hội\s+đồng\s+bệnh\s+nhân[^.!?]{0,55}(?:bãi\s+nhiệm|bất\s+tín\s+nhiệm)\s+Selene)",
            re.IGNORECASE,
        ),
        message="Vi phạm canon 1.1 / Arc I 0.1: Hội đồng bệnh nhân chỉ giám sát & kiểm toán, KHÔNG có quyền bãi nhiệm Selene khỏi ghế Hội đồng.",
    ),
    Rule(
        level="ERROR",
        code="CANON-VOSS-FORCED-MERGE",
        pattern=re.compile(
            r"((?:Dr\.?\s*Voss|cha\s+(?:của\s+)?Lyra)[^.!?]{0,75}(?:đồng\s+ý|ủng\s+hộ)[^.!?]{0,45}(?:hợp\s+nhất|mục\s+tiêu\s+của\s+UTOPIA))",
            re.IGNORECASE,
        ),
        message="Vi phạm canon 1.1: Dr. Voss chỉ ủng hộ liên kết hạn chế, chưa từng đồng ý hợp nhất nhân loại cưỡng bức.",
    ),
    Rule(
        level="WARNING",
        code="CANON-ADMIN-DISCONNECT-MATRIX",
        pattern=re.compile(
            r"(ngắt\s+kết\s+nối\s+hành\s+chính[^.!?]{0,55}(?:trích\s+xuất\s+ý\s+thức|hòa\s+tan\s+vào\s+Matrix))",
            re.IGNORECASE,
        ),
        message="Kiểm tra diễn đạt: ngắt kết nối hành chính (Hạt giống chuyển đỏ) KHÔNG đồng nghĩa trích xuất ý thức vào Matrix.",
    ),
    Rule(
        level="WARNING",
        code="CANON-ENDING2-USURP",
        pattern=re.compile(
            r"(Kael[^.!?]{0,45}(?:đánh\s+bại\s+Core\s+rồi\s+chiếm\s+quyền|tự\s+xưng\s+độc\s+tài|chiếm\s+quyền\s+UTOPIA))",
            re.IGNORECASE,
        ),
        message="Kiểm tra Ending II: cần thỏa thuận hợp lệ 6/6 điều chỉnh mục tiêu Core, không phải Kael thắng boss rồi chiếm quyền.",
    ),
    Rule(
        level="WARNING",
        code="LUDONARRATIVE-RAW-STAT-IN-DIALOGUE",
        pattern=re.compile(
            r'([“"][^”"\n]{0,80}(?:\d+\s+điểm\s+(?:dự\s+phòng|chứng\s+cứ|giám\s+sát)|'
            r'MEDICAL_REDUNDANCY|CLINICAL_EVIDENCE|PATIENT_OVERSIGHT|FOOD_BUFFER|CLEARING_BRIDGE)[^”"\n]{0,40}[”"])',
            re.IGNORECASE,
        ),
        message="Cảnh báo thoại hành chính hóa: tránh để nhân vật đọc tên biến trạng thái hoặc số điểm thô trong lời thoại.",
    ),
]


def should_skip_file(path: pathlib.Path, include_historical: bool) -> bool:
    parts = path.parts
    if not include_historical and "01_Nguon_goc" in parts:
        return True
    if ".agents" in parts or ".claude" in parts or ".git" in parts:
        return True
    if path.name in {"AGENTS.md", "CLAUDE.md", "README_BAT_DAU.md"}:
        return True
    return False


def split_paragraphs_with_lines(text: str) -> list[tuple[int, str]]:
    """Group non-empty lines into paragraphs (preserving start line numbers)."""
    blocks: list[tuple[int, str]] = []
    buf: list[str] = []
    start_line = 1

    for idx, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped:
            if buf:
                blocks.append((start_line, " ".join(buf)))
                buf = []
        else:
            if not buf:
                start_line = idx
            buf.append(stripped)
    if buf:
        blocks.append((start_line, " ".join(buf)))
    return blocks


def is_negated_editorial_reminder(paragraph: str, match: re.Match[str]) -> bool:
    """Check if the matched clause is actually an explicit negative canon reminder."""
    # Look at the sentence containing the match plus up to 35 chars before match start
    clause_start = max(
        0,
        paragraph.rfind(".", 0, match.start()) + 1,
        paragraph.rfind(";", 0, match.start()) + 1,
        paragraph.rfind(":", 0, match.start()) + 1,
        match.start() - 45,
    )
    window = paragraph[clause_start : match.end()]
    # Strip markdown bold/italic markers so "**không** được" matches cleanly
    clean_window = re.sub(r"[*_`]", "", window)
    return bool(NEGATION_PREFIX_RE.search(clean_window))


def scan_file(path: pathlib.Path) -> list[Finding]:
    findings: list[Finding] = []
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return findings

    lines = text.splitlines()
    blocks = split_paragraphs_with_lines(text)

    for start_line, para in blocks:
        clean_para = re.sub(r"[*_`]", "", para)
        for rule in RULES:
            for match in rule.pattern.finditer(clean_para):
                if rule.allow_negation_guard and is_negated_editorial_reminder(clean_para, match):
                    continue
                findings.append(Finding(rule.level, rule.code, path, start_line, rule.message))
                break  # One finding per rule per paragraph

    # Check if outline/script documents in 02_Kich_ban_hien_co declare status/version metadata
    if "02_Kich_ban_hien_co" in path.parts and path.suffix.lower() == ".md":
        header_sample = "\n".join(lines[:30])
        if not re.search(r"(Trạng thái|Phiên bản|Canon|Lưu ý)", header_sample, re.IGNORECASE):
            findings.append(
                Finding(
                    "WARNING",
                    "DOC-MISSING-STATUS-HEADER",
                    path,
                    1,
                    "Tài liệu kịch bản trong 02_Kich_ban_hien_co nên ghi rõ 'Trạng thái' / 'Phiên bản' (canon khóa vs. đề xuất) ở 30 dòng đầu.",
                )
            )
    return findings


def collect_targets(targets: list[str], include_historical: bool) -> list[pathlib.Path]:
    files: list[pathlib.Path] = []
    for raw in targets:
        p = pathlib.Path(raw)
        if p.is_file() and p.suffix.lower() in {".md", ".txt"}:
            if not should_skip_file(p, include_historical):
                files.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.is_file() and child.suffix.lower() in {".md", ".txt"}:
                    if not should_skip_file(child, include_historical):
                        files.append(child)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check UTOPIA narrative Markdown/text files for canon regressions."
    )
    parser.add_argument(
        "targets",
        nargs="*",
        default=["02_Kich_ban_hien_co", "04_Tong_hop"],
        help="Files or directories to check (defaults to 02_Kich_ban_hien_co and 04_Tong_hop).",
    )
    parser.add_argument(
        "--include-historical",
        action="store_true",
        help="Also scan 01_Nguon_goc historical drafts (expected to report pre-1.1 issues).",
    )
    args = parser.parse_args()

    files = collect_targets(args.targets, args.include_historical)
    if not files:
        print("NOTE: No eligible Markdown/text files found to scan.")
        return 0

    all_findings: list[Finding] = []
    for f in files:
        all_findings.extend(scan_file(f))

    errors = [x for x in all_findings if x.level == "ERROR"]
    warnings = [x for x in all_findings if x.level == "WARNING"]

    for item in all_findings:
        print(f"[{item.level}] {item.code} — {item.path}:{item.line_no}\n  ↳ {item.message}")

    print(
        f"\nScanned {len(files)} file(s): {len(errors)} ERROR(s), {len(warnings)} WARNING(s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
