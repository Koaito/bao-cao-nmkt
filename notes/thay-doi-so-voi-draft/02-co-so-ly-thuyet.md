# Chương 2: Cơ sở lý thuyết: thay đổi so với bản draft

> Mục đích: ghi lại **đã đổi gì** khi chuyển từ draft Word sang LaTeX, để nhóm đối chiếu mà không phải đọc lại cả hai bản.
> Cột "Dự kiến" lấy từ bố cục chốt ở Giai đoạn 2. Cột "Đã đổi thực tế" điền khi chuyển xong từng mục (nhớ ghi số liệu cũ → mới và nguồn).

## Tổng quan chương

- Vị trí trong draft: Chương II, mục 2.1–2.7 (2.8 chuyển sang Chương 4).
- Thay đổi về cấu trúc: gộp 2.5 + 2.6 thành "Lưu trữ sự kiện và truyền dữ liệu" (SQLite, FastAPI/REST, MJPEG); bỏ 2.4.3 (luật cảnh báo, sang Chương 5); thêm Bảng 2.1 (chuỗi xử lý) ở đầu chương và "Tóm tắt chương" ở cuối; 6 file stub cũ không dùng (`bytetrack`, `chi-tieu-danh-gia`, `fastapi-web`, `ly-do-chon-cong-nghe`, `sqlite`, `vung-cam-luat`) đã xóa.
- Nội dung bị bỏ hẳn và lý do:
  - WebSocket và tài liệu [20] (RFC 6455): sản phẩm truyền video bằng MJPEG qua HTTP; `fette-2011-rfc6455` không còn được trích.
  - Câu "tập huấn luyện/chọn ngưỡng" ở 2.7.1: đổi thành "dữ liệu kiểm thử tách riêng khỏi dữ liệu chọn ngưỡng" (hệ thống không huấn luyện).
  - Câu "nhận mặt chạy luân phiên giữa các người và khung" (2.3.4): là chi tiết thiết kế, để Chương 5.
  - Câu "ba điều kiện cảnh báo, kể cả chế độ nghiêm ngặt" (2.4.3): đã đổi theo quyết định 04/12, nằm ở Chương 5.

## Từng mục

| Mục | Hành động | Nguồn trong draft | Dự kiến đổi | Đã đổi thực tế | Trạng thái |
|---|---|---|---|---|---|
| Phát hiện người bằng YOLO | GIỮ | 2.1 | Tên model YOLO11m; thay tài liệu [17] | đã chuyển 06/12 | xong |
| Theo dõi đối tượng bằng ByteTrack | GIỮ | 2.2 | DeepSORT chỉ nhắc ngắn | đã chuyển 06/12 | xong |
| Nhận diện khuôn mặt bằng InsightFace và ArcFace | GIỮ | 2.3 | Ngưỡng 0,45; phần bỏ phiếu chỉ nêu nguyên lý | đã chuyển 06/12 | xong |
| Xét vùng cấm bằng thuật toán Ray-Casting | GIỮ | 2.4.1-2.4.2 | Bỏ 2.4.3 (luật cảnh báo) chuyển sang Chương 5 | đã chuyển 06/12 | xong |
| Lưu trữ sự kiện và truyền dữ liệu | GỘP | 2.5 + 2.6 | Không dùng WebSocket; xử lý tài liệu [20] | đã chuyển 06/12 | xong |
| Các đại lượng đánh giá | GIỮ | 2.7 | Bỏ câu "tập huấn luyện"; Q1-Q5 định nghĩa ở Chương 4 | đã chuyển 06/12 | xong |

## Số liệu và tên gọi đã đổi

| Nội dung | Draft ghi | Bản LaTeX ghi | Nguồn |
|---|---|---|---|
| Tên model | YOLOv8 [17] | YOLO11m, dẫn Ultralytics YOLO11 (Jocher, Qiu, 2024, ver. 11.0.0) | docs.ultralytics.com/models/yolo11, đối chiếu 06/12/2026; khóa `jocher-2024-yolo11` thay `jocher-2023-ultralytics` (cả Chương 4 đã đổi) |
| Trạng thái nhận mặt | "đang xác minh (checking)" | "chưa rõ" | Khớp Bảng 1.2 |
| Gói mô hình mặt | (không nêu) | buffalo_l = RetinaFace + ArcFace ResNet50, WebFace600K | model zoo InsightFace [16] |

## Hình, bảng thay mới hoặc thêm

| Hình/bảng | Thay đổi | Nguồn |
|---|---|---|
| Hình 2.1–2.4, Bảng 2.1 | Thêm mới (IoU, ByteTrack hai vòng, quy trình nhận mặt, ray-casting; bảng chuỗi xử lý) | Viết tay TikZ |

## Việc còn nghi ngờ hoặc chờ số liệu

- Kalman, thuật toán Hungary, Ray-Casting, Faster R-CNN, NMS không có nguồn trích (draft cũng không trích). Có muốn thêm nguồn gốc (Kalman 1960, Kuhn 1955, Ren 2015...) không? Chưa thêm vì chưa kiểm từng trường.
- "Bộ phát hiện kiểu RetinaFace": model zoo ghi buffalo_l dùng RetinaFace-10GF; chưa mở file model trên máy demo để xác nhận.
- Mục 2.1.3 nhắc `\YoloModel` và 2.3.3 nhắc ngưỡng 0,45 để nối với Chương 4/6; muốn chương hoàn toàn "chỉ lý thuyết" thì bỏ hai câu này.
