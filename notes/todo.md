# Việc còn dở

## Cần nhóm làm / trả lời
- [ ] MSSV còn thiếu, vai trò và nhiệm vụ từng thành viên (`frontmatter/members.tex`).
- [ ] Chốt chi phí hệ thống "450.000 đồng" (draft mục 4.2 đang highlight): là giá webcam hay cả bộ? Hiện là `\tbd{}` trong `so-sanh-giai-phap.tex`.
- [ ] Xem lại ghi chép giá ngày 15/11/2026 của ba camera, nhất là Imou 670.000 đồng (có thể là giá mẫu IPC-A52P không Pro; CellphoneS hiện ghi bản Pro 640.000).
- [ ] Ảnh ba camera cho mục 4.1: lấy ảnh từ trang hãng (ghi nguồn) hoặc bỏ hình (`figure-plan.md`).
- [ ] Quyết định có dẫn trang bán Rapoo C260 (HACOM, GearVN) không; đề xuất: không dẫn vì nhóm tự mua.
- [ ] Sửa Excel (làm sau, nhóm tập trung viết báo cáo trước): Q5 bỏ fine-tune → so n/s/m theo imgsz; hàng Web ở mục B bỏ "preset"; hạn nộp 12/12 → 20/12.
- [ ] Quay clip kiểm thử trong tuần 07–13/12 (đã có 1 nhóm đồng ý); lập bảng clip: mã kịch bản, nguồn, người quay, người đồng ý (`data/measurements/MANIFEST.md`).

## Số đo cần có cho Chương 7 (sau khi có clip)
- [ ] **Q1**: FPS 5 phút sau khi máy nóng. Đo **hai điều kiện**: (a) chuẩn: cắm sạc, High performance, đóng ứng dụng khác; (b) bình thường: đang mở nhiều ứng dụng như khi dùng hằng ngày. Ghi rõ điều kiện. Cấu hình hiện tại (YOLO11m, 960) sát ngưỡng 10 FPS.
- [ ] **Q2** ≥ 10 lần đo sạch · [ ] **Q3** clip test · [ ] **Q4** 30 phút liên tục
- [ ] **Q5**: so n/s/m theo imgsz (tốc độ đã có từ 27/11; so độ chính xác cần clip có nhãn)
- [ ] Bảng hiệu năng · [ ] chạy lại `pytest` trên máy demo, ghi số thật

## Kỹ thuật
- [ ] Khi chương đầu có `\cite`: đổi `\citationsfalse` → `\citationstrue` trong `main.tex`, xóa nhánh `\else`.
- [ ] Điền `data/measurements/MANIFEST.md` mỗi khi thêm CSV.

## Đã trả lời (06/12)
Không có quy định định dạng của thầy (dùng mặc định); hạn nộp 20/12/2026; webcam Rapoo C260; máy demo Python 3.14; video trên mạng chỉ để làm quen thuật toán; tách Chương IV thành hai chương (đã áp dụng).
