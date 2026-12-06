# Chương 4: Khảo sát và yêu cầu hệ thống: thay đổi so với bản draft

> Mục đích: ghi lại **đã đổi gì** khi chuyển từ draft Word sang LaTeX, để nhóm đối chiếu mà không phải đọc lại cả hai bản.
> Cột "Dự kiến" lấy từ bố cục chốt ở Giai đoạn 2. Cột "Đã đổi thực tế" điền khi chuyển xong từng mục (nhớ ghi số liệu cũ → mới và nguồn).

## Tổng quan chương

- Vị trí trong draft: Chương IV ("Khảo sát và thiết kế hệ thống"), mục 4.1 đến 4.5. Mục 4.1–4.2 đã chuyển ở Bước 1a (06/12/2026).
- Thay đổi về cấu trúc (thêm, bỏ, gộp, tách mục): _(điền)_
- Nội dung bị bỏ hẳn và lý do: _(điền)_

## Từng mục

| Mục | Hành động | Nguồn trong draft | Dự kiến đổi | Đã đổi thực tế | Trạng thái |
|---|---|---|---|---|---|
| Khảo sát các sản phẩm camera chống trộm hiện có | GIỮ | 4.1 | Kiểm lại thông số và giá (15/11/2026) với nguồn [8]-[15] | Thông số đối chiếu lại với trang/datasheet hãng, đều khớp; thêm 15 FPS cho Tapo; bỏ tên gói "Imou Protect"; giá giữ như draft (xem "Việc còn nghi ngờ"); ảnh ba camera đang là `\placeholder` | đã chuyển; còn nghi ngờ |
| So sánh các giải pháp trên thị trường | GIỮ | 4.2 | Cột hệ thống của nhóm: YOLO11m; chi phí 450.000 đồng cần chốt | Cột nhóm đối chiếu với `config.default.yaml` và code; dòng "Phát hiện AI" của 3 camera viết lại; tách dòng nhận diện khuôn mặt; chi phí chuyển thành `\tbd{}`; nhận xét bám tài liệu hãng | đã đối chiếu code; còn nghi ngờ |
| Đề xuất phương án và lựa chọn giải pháp | GỘP | 4.3 + 2.8 | Bảng lý do: YOLO11m; phương án thay thế chỉ so đặc tính, trừ n/s/m đã đo tốc độ | _(điền)_ | chưa chuyển |
| Yêu cầu chức năng của hệ thống | GIỮ | 4.4 | Sửa #7 (nghiêm ngặt = chụp ảnh), #15 (bỏ chế độ demo) | _(điền)_ | chưa chuyển |
| Yêu cầu kỹ thuật của hệ thống | GIỮ | 4.5 | Sửa NextJS; Python 3.12-3.14, máy demo 3.14 | _(điền)_ | chưa chuyển |
| Chỉ tiêu đánh giá Q1-Q5 | MỚI | (không có) | Excel mục E; Q5 = so n/s/m theo imgsz | _(điền)_ | chưa chuyển |

## Số liệu và tên gọi đã đổi

| Nội dung | Draft ghi | Bản LaTeX ghi | Nguồn |
|---|---|---|---|
| Dòng "Phát hiện AI" của 3 camera | "Không công bố" (cả ba), trái với đoạn văn 4.1 ngay trên | Tapo: chuyển động, người, phương tiện, xâm nhập, vượt vạch, can thiệp. EZVIZ: hình dáng người, tự theo dõi. Imou: người, thú cưng, âm thanh bất thường, tự theo dõi | Trang/datasheet hãng [8], [11], [13] |
| Nhận diện khuôn mặt (ba camera) | Gộp trong dòng "Phát hiện AI" | Tách thành dòng riêng "Nhận diện khuôn mặt, phân biệt người quen và người lạ": "Không nêu" | Datasheet ba hãng không đề cập |
| Phát hiện người của nhóm | YOLOv8s | `\YoloModel` (YOLO11m) | `detect.model` trong `config.default.yaml` |
| Độ phân giải, tốc độ của nhóm | 1280×720 (HD), 10-15 fps | Rapoo C260, 1280×720 (HD); luồng xem trên web tối đa 15 FPS | `\Webcam`, `\CamResolution`; `capture.stream_fps: 15`. Bỏ "10-15" vì chưa có số đo Q1 chuẩn (Chương 7) |
| Chi phí hệ thống của nhóm | 450.000 đồng (highlight vàng) | `\tbd{450.000 đồng}`, ghi là chi phí thêm cho webcam | Chờ nhóm chốt (tracker, `todo.md`) |
| Tapo C320WS, độ phân giải | 2560×1440 | 2560×1440, 15 FPS | Trang thông số Tapo [8] |
| Imou, đám mây | "Imou Protect" | "dịch vụ đám mây của hãng" | Datasheet [13] chỉ ghi Cloud Storage, không ghi tên gói |
| Nhận xét "Về dữ liệu" | Ba camera đều có đám mây riêng nên có thể phát sinh chi phí thuê bao | Thêm "nếu dùng dịch vụ này" | Đám mây của cả ba là tùy chọn; trang EZVIZ quảng cáo không phí thuê bao cho chức năng cơ bản |
| Nhận xét "Về phần cứng" | "ngoài ra còn có camera có thể xoay" | "riêng EZVIZ và Imou còn xoay được" | Tapo cố định |
| Câu kết mục 4.2 | "chưa được công bố công khai trên các sàn thương mại" | "tài liệu thông số của hãng không nêu" (cùng ý, bám nguồn) | Datasheet ba hãng |
| Tham chiếu bảng | "bảng 3.1" gõ tay (sai số chương) | `\tabref{tab:ch04-so-sanh-camera}` (Bảng 4.1) | Quy ước nhãn trong README |
| Cách viết độ phân giải | `\num{2560}` (tách nhóm nghìn thành "2.560") | Viết liền `2560\texttimes1440`; sửa `\CamResolution` trong `preamble/facts.tex` | Tránh đọc nhầm dấu chấm là dấu thập phân |

## Hình, bảng thay mới hoặc thêm

| Hình/bảng | Thay đổi | Nguồn |
|---|---|---|
| Hình ba camera (nhãn dự kiến `fig:ch04-ba-camera`; draft Hình 4.1–4.3) | Chưa đưa vào: đang là `\placeholder`. Ảnh trong draft là ảnh nhà bán lẻ: ảnh Tapo có logo APSHOP; ảnh Imou ghi "IPC-A52P (RANGER 2)", không phải bản Pro; ảnh EZVIZ có logo hãng nhưng chưa rõ lấy từ trang nào. Cần ảnh từ trang hãng (ghi đúng nguồn) hoặc bỏ hình | Ba ảnh trong draft; `figure-plan.md` |
| Bảng so sánh (`tab:ch04-so-sanh-camera`, draft "bảng 3.1") | Dựng bằng `longtable`, tự đánh số Bảng 4.1, lặp tiêu đề khi qua trang; thêm một dòng (nhận diện khuôn mặt) | Draft 4.2 |

## Việc còn nghi ngờ hoặc chờ số liệu

- **Giá ngày 15/11/2026 chưa kiểm lại được** (giá đổi theo ngày). Giữ 890.000 / 920.000 / 670.000 đồng theo bản ghi của nhóm. Đối chiếu 06/12: CellphoneS niêm yết Tapo C320WS 870.000 đồng và Imou IPC-A52 Pro 640.000 đồng; các nhà bán khác ghi Tapo 760.000-830.000, EZVIZ 940.000-950.000, Imou Pro 599.000-720.000. Bài đánh giá trên CellphoneS có câu "670 nghìn" nhưng nói về mẫu IPC-A52P (không Pro): **670.000 có thể là giá mẫu thường**. Nhóm cần xem lại ghi chép hoặc ảnh chụp ngày 15/11.
- **Chi phí 450.000 đồng** của hệ thống nhóm: đang `\tbd{}`. Chưa rõ đây là giá webcam hay cả bộ. Đề xuất không dẫn trang bán [Rapoo C260] (HACOM, GearVN) vì nhóm tự mua; nếu muốn dẫn thì phải đối chiếu giá trang bán với số tiền nhóm đã trả.
- Nguồn đã mở lại ngày 06/12: [8] (đổi sang URL trang thông số đã mở được), [10], [11], [13]. Chưa mở lại: [9] (chỉ thấy tiêu đề trang), [12], [14], [15] (trang bán lẻ, chủ yếu để dẫn giá). Đã cập nhật ngày truy cập của [8], [11], [13] thành 06/12/2026.
- Một số nhà bán lẻ ghi thẻ nhớ tối đa 256 GB cho Tapo và Imou; báo cáo theo hãng (512 GB).
- **Chuyển sang Bước 1b:** draft yêu cầu #3 ghi ByteTrack/DeepSORT "chọn được trên web", nhưng code chỉ chọn bằng cấu hình `track.algorithm` (không thấy trong web). Cột "Hệ thống của nhóm" ở Bảng 4.1 đã ghi "chọn bằng cấu hình".
