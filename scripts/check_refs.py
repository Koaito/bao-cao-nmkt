#!/usr/bin/env python3
"""Kiểm tra nhanh: nhãn trùng, \\ref tới nhãn không tồn tại, quy ước tên nhãn, placeholder còn sót."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
files = [p for d in ("chapters", "frontmatter", "appendix") for p in (root / d).rglob("*.tex")]
files.append(root / "preamble" / "facts.tex")   # MSSV, học hàm... còn \tbd nằm ở đây
labels, refs, left = {}, [], {"placeholder": 0, "todo": 0, "tbd": 0}
errors = 0
for p in files:
    txt = p.read_text(encoding="utf-8")
    for m in re.finditer(r"\\(?:label|reqcn|reqq|codecap)\{([^}]+)\}", txt):
        k = m.group(1)
        if k in labels:
            print(f"TRÙNG nhãn {k}: {p.relative_to(root)} và {labels[k]}"); errors += 1
        labels[k] = str(p.relative_to(root))
        if not re.match(r"^(sec|fig|tab|eq|ch|app|req|dn|vd|nx|qd|tt|cod):[a-z0-9-]+$", k):
            print(f"SAI quy ước nhãn {k} ({p.relative_to(root)})"); errors += 1
    for m in re.finditer(r"\\(?:ref|secref|Secref|figref|tabref|eqnref|chapref|appref|reqref|qref|Qref|dnref|vdref|nxref|qdref|ttref|codref)\{([^}]+)\}", txt):
        refs.append((m.group(1), str(p.relative_to(root))))
    for k in left:
        left[k] += len(re.findall(r"\\" + k + r"\{", re.sub(r"(?m)(?<!\\)%.*$", "", txt)))   # bỏ dòng chú thích
for k, f in refs:
    if k not in labels:
        print(f"THAM CHIẾU tới nhãn không có: {k} ({f})"); errors += 1
print(f"{len(files)} file, {len(labels)} nhãn, {len(refs)} tham chiếu")
print("Còn sót: " + ", ".join(f"{k}={v}" for k, v in left.items()))
sys.exit(1 if errors else 0)
