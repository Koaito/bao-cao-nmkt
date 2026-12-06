# Việc còn dở

## Cần nhóm làm / trả lời
- [x] Học hàm thầy Mai Hữu Xuân: TS. (06/12). MSSV đã điền đủ; nhiệm vụ từng thành viên mới là bản nháp chia đều (cần nhóm xem lại, nhất là ai là trưởng nhóm).
- [ ] **Hình thức** (chi tiết ở `hinh-thuc-ke-hoach.md`, mục 4): "HK261" ghi đầy đủ thế nào; trang nhận xét ghi "giám khảo" hay "giảng viên"; xem thử lề trái 3,5 cm rồi chốt.
- [ ] **(để sau, chưa có căn cứ, 06/12)** **Lý do chọn YOLO11m ở imgsz 960 làm mặc định** (đổi ngày 04/12, CHANGELOG không ghi lý do): điền vào ô `\todo` trong Bảng 4.2 (mục 4.3.2).
- [ ] **Mức ưu tiên của yêu cầu #13 (chỉnh tham số trên web) và #14 (vẽ vùng cấm, đăng ký người quen)**: draft ghi Mức 3, mình đổi thành Mức 2 vì Mức 3 sẽ chuyển sang hướng phát triển (Bước 2b). Nhóm đồng ý không?
- [ ] Web chưa lọc log theo loại hay theo camera (chỉ có "Cần kiểm tra"/"Tất cả"; API có lọc). Báo cáo ghi đúng như web. Muốn giữ như draft thì phải thêm giao diện.
- [ ] Q3: chốt đơn vị đếm (theo ID theo dõi hay theo khung) khi có clip (`\todo` trong mục 4.6.3).
- [ ] Khi xong dashboard: thêm lọc log theo loại/camera trên web rồi cập nhật yêu cầu #11 (nhóm đồng ý 06/12 để sau).
- [x] Nhóm đồng ý đổi #13, #14 sang Mức 2 (06/12).
- [x] MSSV đã đủ; nhiệm vụ: bản nháp trong `\MembersData` (`preamble/facts.tex`), chờ nhóm duyệt.
- [x] Chi phí 450.000 đồng = giá webcam; hệ thống chỉ gồm laptop có sẵn và webcam (nhóm xác nhận 06/12).
- [ ] Sửa Excel (làm sau, nhóm tập trung viết báo cáo trước): Q5 bỏ fine-tune → so n/s/m theo imgsz; hàng Web ở mục B bỏ "preset"; hàng Fine-tune ở mục B chỉ còn "không làm (Cổng 1 = không đi, 28/11)"; hạn nộp 12/12 → 20/12.
- [ ] **Luật ở lại quá T đang ở Mức 1 nhưng cần ID theo dõi (Mức 2)**: giữ như Bảng 4.3 hay chuyển sang Mức 2? Nhóm quyết (mục 1.3.2 và Bảng 4.3 phải khớp).
- [ ] Khi xong dashboard: thêm dòng dashboard vào Bảng 1.1 (hàng Web) và Bảng 4.3.
- [ ] Quay clip kiểm thử: **chưa quay được (06/12)**, chưa có lịch; Q3 và so độ chính xác Q5 ghi "chưa kiểm" nếu không kịp. Việc: lập bảng clip: mã kịch bản, nguồn, người quay, người đồng ý (`data/measurements/MANIFEST.md`).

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
