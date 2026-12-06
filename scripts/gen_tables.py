#!/usr/bin/env python3
"""Sinh bảng LaTeX từ data/measurements/*.csv vào tables/generated/ (KHÔNG sửa tay file sinh ra).
Hiện chưa có CSV nào (xem data/measurements/MANIFEST.md); script chỉ báo và thoát bình thường."""
import csv, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src, out = root / "data" / "measurements", root / "tables" / "generated"
out.mkdir(parents=True, exist_ok=True)
csvs = sorted(src.glob("*.csv"))
if not csvs:
    print("Chưa có CSV trong data/measurements/ - chưa sinh bảng nào."); raise SystemExit(0)
def esc(s): return s.replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")
for f in csvs:
    rows = list(csv.reader(f.open(encoding="utf-8")))
    cols = "l" + "r" * (len(rows[0]) - 1)
    lines = [rf"\begin{{tabular}}{{{cols}}}", r"\toprule",
             " & ".join(rf"\textbf{{{esc(c)}}}" for c in rows[0]) + r" \\", r"\midrule"]
    lines += [" & ".join(esc(c) for c in r) + r" \\" for r in rows[1:]]
    lines += [r"\bottomrule", r"\end{tabular}"]
    (out / f"{f.stem}.tex").write_text("% FILE SINH TỰ ĐỘNG từ " + f.name + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
    print("đã sinh", f.stem + ".tex")
