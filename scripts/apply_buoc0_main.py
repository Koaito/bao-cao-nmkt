#!/usr/bin/env python3
"""Giai đoạn 3, Bước 0: bật danh mục tài liệu tham khảo trong main.tex.
Chạy từ thư mục gốc bao-cao-nmkt:  python3 scripts/apply_buoc0_main.py
Dừng và báo lỗi (không sửa gì) nếu main.tex không còn đúng dạng cũ."""
import re, sys, pathlib
p = pathlib.Path("main.tex")
s = p.read_text(encoding="utf-8")
if "TẠM (Giai đoạn 3)" in s:
    sys.exit("Bước 0 đã áp dụng cho main.tex, không làm gì.")
m = re.search(r"\\newif\\ifcitations\s*\\citationsfalse\s*\\ifcitations\s*(.*?)\\else.*?\\fi\n", s, re.S)
if not m:
    sys.exit("LỖI: không thấy khối \\ifcitations ... \\else ... \\fi trong main.tex; chưa sửa gì.")
keep = m.group(1).rstrip() + "\n"
# BibTeX báo lỗi nếu không có \cite nào; các chương chưa trích dẫn nên tạm dùng \nocite theo thứ tự trong draft.
# Khi chương nào có \cite thật thì bỏ khóa tương ứng; khi đủ trích dẫn thì xóa cả khối TẠM này.
tmp = r"""% ===== TẠM (Giai đoạn 3): \nocite theo thứ tự trong draft để danh mục đã in được trước khi các chương có \cite.
% Bỏ dần khi chương có \cite thật; xóa cả khối này khi hoàn tất Giai đoạn 3.
% Cố ý không đưa vào: sultani-2018-anomaly, fette-2011-rfc6455, hacom-rapoo-c260, gearvn-rapoo-c260 (xem bib/references.bib).
\nocite{hang-2026-toi-pham,ngan-2026-trom-cap,sggp-2026-camera-co-so,
  redmon-2016-yolo,zhang-2022-bytetrack,deng-2019-arcface,
  tplink-tapo-c320ws-specs,tplink-tapo-c320ws-vn,cellphones-tapo-c320ws,
  ezviz-h8c-pro-2k,cellphones-ezviz,imou-ranger2-pro-datasheet,cellphones-imou-a52-pro,hacom-imou-a52-pro,
  deepinsight-insightface-zoo,jocher-2023-ultralytics,wojke-2017-deepsort,deng-2020-retinaface,
  ramirez-fastapi,sqlite-consortium-sqlite}
% ===== HẾT KHỐI TẠM
"""
new = "\\newif\\ifcitations\n\\citationstrue\n\\ifcitations\n" + keep + "\\fi\n" + tmp
s = s[:m.start()] + new + s[m.end():]
p.write_text(s, encoding="utf-8")
print("Đã sửa main.tex: bật danh mục tài liệu, thêm khối \\nocite tạm.")
