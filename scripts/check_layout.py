#!/usr/bin/env python3
"""Kiểm tra hình thức từ log biên dịch (mặc định build/main.log): dòng/bảng tràn lề, hình quá lớn,
tham chiếu/trích dẫn chưa định nghĩa, ký tự thiếu trong font, nhãn trùng.
Dùng: python3 scripts/check_layout.py [đường-dẫn-log] [--max-overfull PT]
Mã thoát 1 nếu có lỗi. Chưa có log thì báo BỎ QUA (mã thoát 0): chạy `make pdf` trước."""
import argparse, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(description="Kiểm tra hình thức từ log biên dịch")
ap.add_argument("log", nargs="?", default=str(root / "build" / "main.log"))
ap.add_argument("--max-overfull", type=float, default=1.0,
                help="tràn lề tối đa chấp nhận, đơn vị pt (mặc định 1 pt, khoảng 0,35 mm)")
opt = ap.parse_args()
log_path = pathlib.Path(opt.log)
if not log_path.exists():
    print(f"BỎ QUA kiểm tra hình thức: chưa có {log_path} (chạy make pdf trước).")
    sys.exit(0)
log = log_path.read_text(encoding="utf-8", errors="replace")

# Ước lượng tệp nguồn bằng ngăn xếp "(./tệp.tex" ... ")" trong log (chỉ gần đúng).
pat = re.compile(
    r"\((\.?/?[^\s()]+\.tex)|(\))"
    r"|Overfull \\([hv])box \(([\d.]+)pt too (?:wide|high)\)([^\n]*)"
    r"|Underfull \\hbox \(badness (\d+)\)([^\n]*)"
    r"|(LaTeX Warning: (?:Reference|Citation) `[^']+' on page \d+ undefined)"
    r"|(LaTeX Warning: Label `[^']+' multiply defined)"
    r"|(Package natbib Warning: Citation `[^']+' on page \d+ undefined)"
    r"|(Missing character: There is no [^\n]+)"
    r"|(LaTeX Warning: Float too large[^\n]*)")
stack, errors, notes = [], [], []
for m in pat.finditer(log):
    if m.group(1):
        stack.append(m.group(1))
    elif m.group(2):
        if stack:
            stack.pop()
    else:
        where = stack[-1] if stack else "?"
        if m.group(3):
            amount = float(m.group(4))
            msg = f"{where}: Overfull \\{m.group(3)}box {amount}pt{m.group(5)[:60]}"
            (errors if amount > opt.max_overfull else notes).append(msg)
        elif m.group(6):
            if int(m.group(6)) >= 5000:
                notes.append(f"{where}: Underfull \\hbox badness {m.group(6)}{m.group(7)[:60]}")
        else:
            for g in range(8, 13):
                if m.group(g):
                    errors.append(f"{where}: {m.group(g)[:120]}")
if re.search(r"Label\(s\) may have changed", log):
    errors.append("Nhãn/số trang có thể đã đổi: biên dịch lại (latexmk tự chạy lại khi cần).")

for n in notes:
    print("GHI CHÚ", n)
for e in errors:
    print("LỖI", e)
shown = log_path.relative_to(root) if log_path.is_absolute() and root in log_path.parents else log_path
print(f"{shown}: {len(errors)} lỗi, {len(notes)} ghi chú (ngưỡng tràn lề {opt.max_overfull} pt)")
sys.exit(1 if errors else 0)
