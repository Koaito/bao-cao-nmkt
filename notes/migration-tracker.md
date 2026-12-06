# Theo dõi chuyển nội dung (Giai đoạn 3)

Trạng thái: `chưa chuyển` → `đã chuyển` → `đã đối chiếu code` · phụ: `còn nghi ngờ`, `chờ số liệu`.
Hành động: GIỮ (sửa nhẹ) · VIẾT LẠI · MỚI · GỘP · CHỜ SỐ LIỆU. Bố cục **đã chốt ở Giai đoạn 2** (xem `gd2-chot-muc-luc.md`).

| Chương | File | Hành động | Nguồn trong draft | Trạng thái | Ghi chú |
|---|---|---|---|---|---|
| 01-tong-quan | dat-van-de.tex | GIỮ | 1.1 | đã chuyển | Dẫn \secref/\tabref sang mục 4.1 và Bảng so sánh; bỏ câu về giá camera có nhận mặt (không có nguồn) |
| 01-tong-quan | ly-do-chon-de-tai.tex | GIỮ | 1.2 | đã chuyển | Đã mở lại trang gốc [1]–[3] (06/12): số liệu và ngày khớp; bỏ "huấn luyện"; bỏ câu "chưa được thực hiện ở các camera AI trên thị trường" (quá rộng) |
| 01-tong-quan | muc-tieu.tex | VIẾT LẠI | 1.3 | đã chuyển; còn nghi ngờ (luật ở lại thuộc Mức 1 nhưng cần ID theo dõi) | Hai mức, gắn Q1/Q2/Q5 với Mức 1 và Q3/Q4 với Mức 2; không còn "3 tiếng", "theo khung giờ", "3 ngày", Mức 3 |
| 01-tong-quan | pham-vi-khai-niem.tex | MỚI | (không có) | đã chuyển | Bảng 1.1 (làm / không làm) và Bảng 1.2 (người quen, người lạ, người qua đường, kẻ đột nhập); nguồn Excel mục B, C, `docs/brain/tu-dien.md`, `quyet-dinh/khong-fine-tune-yolo.md` |
| 01-tong-quan | bo-cuc.tex | MỚI | (không có) | chưa chuyển | Viết sau cùng |
| 02-co-so-ly-thuyet | yolo.tex | GIỮ | 2.1 | đã chuyển 06/12 | Tên model YOLO11m; thay tài liệu [17] |
| 02-co-so-ly-thuyet | theo-doi.tex | GIỮ | 2.2 | đã chuyển 06/12 | DeepSORT chỉ nhắc ngắn |
| 02-co-so-ly-thuyet | nhan-mat.tex | GIỮ | 2.3 | đã chuyển 06/12 | Ngưỡng 0,45; phần bỏ phiếu chỉ nêu nguyên lý |
| 02-co-so-ly-thuyet | vung-cam.tex | GIỮ | 2.4.1-2.4.2 | đã chuyển 06/12 | Bỏ 2.4.3 (luật cảnh báo) chuyển sang Chương 5 |
| 02-co-so-ly-thuyet | luu-tru-truyen.tex | GỘP | 2.5 + 2.6 | đã chuyển 06/12 | Không dùng WebSocket; xử lý tài liệu [20] |
| 02-co-so-ly-thuyet | dai-luong-danh-gia.tex | GIỮ | 2.7 | đã chuyển 06/12 | Bỏ câu "tập huấn luyện"; Q1-Q5 định nghĩa ở Chương 4 |
| 03-du-lieu | anh-nguoi-quen.tex | VIẾT LẠI | 3.1.3 | chưa chuyển | 3 người, 8 ảnh mỗi người; không đưa ảnh vào repo |
| 03-du-lieu | video-kich-ban.tex | CHỜ SỐ LIỆU | 3.1.1-3.1.2, 3.2.1 | chờ số liệu | Video mạng chỉ để làm quen, không dùng để đo; clip nhóm quay tuần 07-13/12, đã có 1 nhóm đồng ý |
| 03-du-lieu | so-do-van-hanh.tex | MỚI | (không có) | chưa chuyển | data/metrics, data/bench, tools/*, /api/events/summary |
| 03-du-lieu | rieng-tu.tex | MỚI | (không có) | chưa chuyển | Excel mục H |
| 04-khao-sat-yeu-cau | khao-sat-san-pham.tex | GIỮ | 4.1 | đã chuyển | Thông số khớp trang hãng (06/12). Imou lấy 720.000 (06/12, nguồn Điện máy Chợ Lớn); Tapo, EZVIZ giữ giá ghi 15/11. Bỏ hình ba camera |
| 04-khao-sat-yeu-cau | so-sanh-giai-phap.tex | GIỮ | 4.2 | đã đối chiếu code | Cột nhóm khớp `config.default.yaml`; chi phí 450.000 đồng = giá webcam |
| 04-khao-sat-yeu-cau | de-xuat-phuong-an.tex | GỘP | 4.3 + 2.8 | đã chuyển; còn nghi ngờ | Bảng 4.2 so đặc tính; số đo n/s/m dẫn sang Q5 và Chương 7, không dán số. `\todo`: lý do chọn YOLO11m@960 chưa có trong CHANGELOG/quyết định |
| 04-khao-sat-yeu-cau | yeu-cau-chuc-nang.tex | GIỮ | 4.4 | đã đối chiếu code; còn nghi ngờ | 14 yêu cầu (bỏ #15). Đối chiếu từng dòng với code/web: sửa thêm #3, #4, #6, #8, #9, #11, #12, #13. Cột Mức: #13, #14 đổi 3 → 2 (Bước 2b phải khớp: chỉ còn Mức 1–2) |
| 04-khao-sat-yeu-cau | yeu-cau-ky-thuat.tex | GIỮ | 4.5 | đã đối chiếu code | Bỏ NextJS; Python 3.12–3.14 (máy demo 3.14); dòng Cấu hình sửa (web không lưu vào SQLite); thêm dòng Máy xử lý; ảnh xóa sau 30 ngày, dòng sự kiện giữ |
| 04-khao-sat-yeu-cau | chi-tieu-danh-gia.tex | MỚI | (không có) | đã chuyển; còn nghi ngờ (Q3 đơn vị đếm) | Excel mục E; Q5 = so n/s/m theo imgsz |
| 05-thiet-ke | kien-truc.tex | VIẾT LẠI | 4.6 | chưa chuyển | docs/brain/luong-chay.md, thanh-phan/*; MJPEG + REST; vẽ lại sơ đồ |
| 05-thiet-ke | quy-trinh-canh-bao.tex | VIẾT LẠI | 4.7 + 2.4.3 | chưa chuyển | Luật chỉ còn vùng cấm + ở lại quá T; nghiêm ngặt = chụp ảnh |
| 05-thiet-ke | giao-dien-web.tex | GIỮ | 4.8 | chưa chuyển | Thêm nút Chế độ nghiêm ngặt, thẻ Người quen; ảnh chụp web thật |
| 06-trien-khai | moi-truong.tex | VIẾT LẠI | 5.1 | chưa chuyển | constraints.txt, check_env.py; Python máy demo 3.14 |
| 06-trien-khai | camera.tex | VIẾT LẠI | 5.2 | chưa chuyển | app/capture.py |
| 06-trien-khai | yolo.tex | VIẾT LẠI | 5.3 | chưa chuyển | app/detector.py; docs/notes/S2.md |
| 06-trien-khai | theo-doi.tex | VIẾT LẠI | 5.4 | chưa chuyển | app/tracker.py; lost_s 1,5, match_thresh 0,6, new_thresh 0,5 |
| 06-trien-khai | nhan-mat.tex | VIẾT LẠI | 5.5 | chưa chuyển | app/faces.py, naming.py, known.py; recheck_s 3 |
| 06-trien-khai | luat.tex | VIẾT LẠI | 5.6 | chưa chuyển | app/rules.py, rules_store.py |
| 06-trien-khai | canh-bao-luu-tru.tex | VIẾT LẠI | 5.7 | chưa chuyển | app/alerting.py, events.py, retention.py; 1 bảng events 19 cột |
| 06-trien-khai | may-chu-web.tex | VIẾT LẠI | 5.8 + 5.9 | chưa chuyển | app/server.py, faces_api.py, web/; không WebSocket, không preset |
| 06-trien-khai | cong-cu-do.tex | MỚI | (không có) | chưa chuyển | app/metrics.py, sysmon.py, quality.py, signals.py; trang /dashboard chưa có giao diện |
| 06-trien-khai | tich-hop-kiem-thu.tex | VIẾT LẠI | 5.9 | chưa chuyển | Chạy lại pytest trên máy demo rồi ghi số |
| 07-kiem-thu-danh-gia | muc-tieu-moi-truong.tex | GIỮ | 6.1 | chưa chuyển | Webcam Rapoo C260 (xác nhận); Python 3.14; trỏ về Chương 4 bằng \ref |
| 07-kiem-thu-danh-gia | truong-hop.tex | GIỮ | 6.2 | chưa chuyển | Dòng "Vắng nhà" -> chế độ nghiêm ngặt (chụp ảnh); thêm kịch bản kế thừa ID |
| 07-kiem-thu-danh-gia | ket-qua-chuc-nang.tex | GIỮ | 6.3 | chưa chuyển | 21,8 ms = YOLOv8s@640; ngưỡng 0,45; bỏ số phiên bản; thêm dòng "Kiểm thử sau sửa" |
| 07-kiem-thu-danh-gia | hieu-nang.tex | CHỜ SỐ LIỆU | 6.4 | chờ số liệu | Q1 và Q5; đo 2 điều kiện (sạch và bình thường); bảng theo (model, imgsz) |
| 07-kiem-thu-danh-gia | do-chinh-xac.tex | CHỜ SỐ LIỆU | 6.5 | chờ số liệu | Q2, Q3, Q4; số theo dõi cũ đo trước khi hạ lost_s |
| 07-kiem-thu-danh-gia | tong-hop-chi-tieu.tex | MỚI | (không có) | chưa chuyển | Một bảng: chỉ tiêu, mục tiêu, số đo, đạt/chưa kiểm |
| 07-kiem-thu-danh-gia | han-che.tex | VIẾT LẠI | 6.6 | chưa chuyển | Chỉ hạn chế của việc đo; nhược điểm sản phẩm ở Chương 8 |
| 08-ket-luan | uu-nhuoc-diem.tex | GIỮ | 7.1 | chưa chuyển | Bỏ "chạy 3 tiếng"; số FPS lấy từ Q1 thật |
| 08-ket-luan | ket-luan.tex | GIỮ | 7.2.1 | chưa chuyển | Mức 1-2 đối chiếu kết quả đo; Mức 3 ghi không thực hiện |
| 08-ket-luan | huong-phat-trien.tex | VIẾT LẠI | 7.2.2 | chưa chuyển | docs/IDEAS.md + mục "Không làm" của Excel |
