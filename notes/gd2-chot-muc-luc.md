# Giai đoạn 2: mục lục và phạm vi đã chốt

Kết quả nửa sau của Giai đoạn 2, dựa trên `gd2-ra-soat.md` và các câu trả lời của nhóm ngày 06/12/2026.
Danh sách mục chi tiết (hành động, nguồn trong draft, ghi chú) nằm ở `migration-tracker.md`; đó là nguồn duy nhất cho Giai đoạn 3.

## 1. Quyết định của nhóm (06/12)
1. **Q1:** cấu hình hiện tại sát ngưỡng 10 FPS; các lần chạy gần đây thấp hơn do đang mở nhiều ứng dụng. Giữ cấu hình, **đo hai điều kiện** (chuẩn và bình thường) và báo cáo trung thực, ghi rõ điều kiện.
2. **Clip kiểm thử:** quay trong tuần 07–13/12, đã có một nhóm đồng ý. Q3 và so độ chính xác ở Q5 chờ clip; nếu không kịp thì ghi "chưa kiểm" ở Chương 7 và hướng phát triển.
3. **Tách Chương IV** thành "Khảo sát và yêu cầu" và "Thiết kế": đã áp dụng.
4. **Video trên mạng:** chỉ để làm quen thuật toán, không dùng để đo. Giữ thành một mục con ngắn ở Chương 3, bỏ ý "huấn luyện".
5. **Webcam** Rapoo C260; **Python máy demo 3.14** (yêu cầu 3.12–3.14).
6. **Hạn nộp:** 20/12/2026.
7. **Excel** sửa sau (xem `todo.md`).

## 2. Mục lục chốt: 8 chương + 3 phụ lục (44 mục)

| Chương | Tên | Số mục |
|---|---|---|
| 1 | Tổng quan đề tài | 5 |
| 2 | Cơ sở lý thuyết | 6 |
| 3 | Dữ liệu và phương pháp đo | 4 |
| 4 | Khảo sát và yêu cầu hệ thống | 6 |
| 5 | Thiết kế hệ thống | 3 |
| 6 | Triển khai và xây dựng sản phẩm | 10 |
| 7 | Kiểm thử và đánh giá sản phẩm | 7 |
| 8 | Kết luận và hướng phát triển | 3 |
| Phụ lục | A Tham số cấu hình · B API chính · C Công cụ AI | 3 |

So với draft: bỏ 2.8 (chuyển vào 4.3), 2.4.3 (chuyển sang 5.2), 3.2.2 tăng cường dữ liệu; gộp 2.5+2.6 và 4.3+2.8; thêm 7 mục mới (phạm vi và khái niệm, bố cục, số đo vận hành, quyền riêng tư, chỉ tiêu Q1–Q5, công cụ đo, tổng hợp theo chỉ tiêu). Ranh giới giữa các chương xem `gd2-ra-soat.md` mục 2.

## 3. Phạm vi sản phẩm trong báo cáo

**A. Đã xong và có số đo thật (viết chắc):** thu nhận camera (15 FPS, thử 10 phút, tự nối lại), phát hiện người YOLO (so tốc độ n/s/m ngày 27/11), theo dõi ByteTrack (đo `track_clip` 28/11, ghi rõ đo trước khi hạ `lost_s`), nhận mặt (quét ngưỡng 23 ảnh: 0,36–0,56 đều đúng 23/23), luật cảnh báo, lưu sự kiện SQLite, giao diện web, công cụ đo (backend).

**B. Đã xong nhưng chưa đo đủ (viết kèm "chưa kiểm", điền sau khi đo):** Q1 (đo lại hai điều kiện), Q2, Q3, Q4, so độ chính xác n/s/m, so ByteTrack với DeepSORT, hai người đi sát nhau định lượng, số test trên máy demo.

**C. Chưa làm, chỉ nêu ở Chương 8 (hạn chế và hướng phát triển):** trang dashboard giao diện (mới có API), fine-tune YOLO, nhận biết hành vi, camera IP/RTSP, gửi thông báo ra ngoài máy, đăng nhập và phân quyền, nhiều camera, ban đêm hồng ngoại; từ `IDEAS.md`: ReID thân hình, phiếu nhận mặt có trọng số, nạp lại kho người quen, TensorRT FP16, tách nhận mặt khỏi vòng YOLO.

Các mục thuộc nhóm B được để trống bằng `\placeholder` (hiện màu ở bản nháp, chặn bản nộp), nên bổ sung sau khi đo mà không phải đổi cấu trúc.

## 4. Lịch đề xuất đến hạn 20/12

| Ngày | Việc |
|---|---|
| 06–07/12 | Nhóm duyệt bố cục; bắt đầu Giai đoạn 3 |
| 07–13/12 | Giai đoạn 3 và 4 cho các chương không cần số đo (1, 2, 4, 5, 6, phụ lục); nhóm quay clip |
| 12–15/12 | Đo Q1–Q5 (sau khi có clip); điền Chương 3, 7, 8 |
| 15–18/12 | Giai đoạn 5: rà số liệu, hình, định dạng, trích dẫn; `make final` |
| 19–20/12 | Đệm; nộp |

Nếu trễ, cắt theo thứ tự: so độ chính xác n/s/m, so ByteTrack với DeepSORT, hình trang trí. Không cắt: bảng Q1–Q4 và mục "Hạn chế về kiểm chứng".
