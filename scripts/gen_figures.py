#!/usr/bin/env python3
"""Vẽ đồ thị từ data/measurements/*.csv vào figures/generated/ (KHÔNG sửa tay). Thêm hàm vẽ cho từng đồ thị ở Giai đoạn 4-5."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
csvs = sorted((root / "data" / "measurements").glob("*.csv"))
if not csvs:
    print("Chưa có CSV trong data/measurements/ - chưa vẽ đồ thị nào.")
