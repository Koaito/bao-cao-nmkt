# Chương 1: Tổng quan đề tài: thay đổi so với bản draft

> Mục đích: ghi lại **đã đổi gì** khi chuyển từ draft Word sang LaTeX, để nhóm đối chiếu mà không phải đọc lại cả hai bản.
> Cột "Dự kiến" lấy từ bố cục chốt ở Giai đoạn 2. Cột "Đã đổi thực tế" điền khi chuyển xong từng mục (nhớ ghi số liệu cũ → mới và nguồn).

## Tổng quan chương

- Vị trí trong draft: Chương I, đánh số nhầm là 2.1–2.3 (draft); LaTeX tự đánh số lại thành 1.1–1.3.
- Thay đổi về cấu trúc (thêm, bỏ, gộp, tách mục): thêm mục 1.4 "Phạm vi và các khái niệm" (Bảng 1.1, Bảng 1.2). Mục 1.5 "Bố cục" để cuối Giai đoạn 3. Mục chỉ tiêu Q1–Q5 nằm ở 4.6, không đặt ở Chương I.
- Nội dung bị bỏ hẳn và lý do: (1) Mức 3 của draft (tinh chỉnh model, nhận biết hành vi, ban đêm, đổi góc máy): không làm, ghi ở 1.4.1 và hướng phát triển; (2) "3 tiếng", "theo từng khung giờ", "khoảng 3 ngày" (không có số đo hay tính năng tương ứng); (3) câu "sản phẩm có nhận diện khuôn mặt thường giá cao hơn đáng kể" (không có nguồn); (4) câu "nhu cầu ... chưa được thực hiện ở các camera AI trên thị trường" (khảo sát chỉ có ba camera, nên đổi thành "trong ba camera đã khảo sát, tài liệu hãng không nêu").

## Từng mục

| Mục | Hành động | Nguồn trong draft | Dự kiến đổi | Đã đổi thực tế | Trạng thái |
|---|---|---|---|---|---|
| Đặt vấn đề | GIỮ | 1.1 | Dẫn \secref sang mục khảo sát (Chương 4) | Dẫn mục 4.1 và Bảng so sánh; tên ba camera đổi cho khớp Chương 4 (EZVIZ H8c Pro 2K, Imou Ranger 2 Pro 5MP); thêm lưu ý "không nêu" ≠ "không có"; bỏ câu giá camera có nhận mặt | đã chuyển |
| Lý do chọn đề tài | GIỮ | 1.2 | Kiểm lại nguồn [1]-[3]; bỏ chữ "huấn luyện" | Mở lại trang gốc 06/12: [1] đúng (12,09 %, 9 tháng đầu 2026, Hội nghị Đảng ủy Công an T.Ư quý 3/2026, đăng 30/09/2026); [2] đúng (30/12/2025 Thành Vinh 3 đối tượng, 2 xe máy; 18/12/2025 Vinh Lộc, két sắt đền); [3] đúng (tháng 3/2026 Bình Tân chó 38 kg; Hóc Môn thêm 39 camera AI, tổng 154; đăng 27/07/2026). "Ba quý đầu" → "chín tháng đầu". Tính mới viết lại thành "ghép mô hình có sẵn"; tính khả thi nêu giá webcam \WebcamCost so với ba camera | đã chuyển |
| Mục tiêu thực hiện đề tài | VIẾT LẠI | 1.3 | Bỏ "3 tiếng", "theo khung giờ", "khoảng 3 ngày"; Mức 3 chuyển sang hướng phát triển | Hai mức; Mức 1 = Q1, Q2, Q5; Mức 2 = Q3, Q4; khớp cột Mức của Bảng 4.3. Mục tiêu chung sửa "cảnh báo qua web" thành "âm thanh + ảnh + sự kiện, xem trên web" (cảnh báo thật phát ở máy chủ) | đã chuyển; còn nghi ngờ |
| Phạm vi và các khái niệm | MỚI | (không có) | Excel mục B, C; notes/gd0 mục 4 | Bảng 1.1 lấy từ Excel mục B nhưng bỏ preset và dòng fine-tune có cổng (đã quyết định không làm, 28/11); Bảng 1.2 từ Excel mục C và tu-dien.md | đã chuyển |
| Bố cục báo cáo | MỚI | (không có) | Viết sau cùng | _(điền)_ | chưa chuyển |

## Số liệu và tên gọi đã đổi

| Nội dung | Draft ghi | Bản LaTeX ghi | Nguồn |
|---|---|---|---|
| Mức mục tiêu | 3 mức | 2 mức | Excel + nhóm đồng ý 06/12 |
| "3 tiếng", "3 ngày" | có | bỏ | không có tính năng/số đo tương ứng |
| Thời gian ở lại | "theo từng khung giờ" | luật ở lại quá \DwellSec\ giây ở mọi chế độ | `config/config.default.yaml` |

## Hình, bảng thay mới hoặc thêm

| Hình/bảng | Thay đổi | Nguồn |
|---|---|---|
| Bảng 1.1 Phạm vi của sản phẩm | mới | Excel mục B |
| Bảng 1.2 Người quen, người lạ, người qua đường, kẻ đột nhập | mới | Excel mục C, `tu-dien.md` |

## Việc còn nghi ngờ hoặc chờ số liệu

- **Luật ở lại quá T thuộc Mức 1 nhưng đếm theo ID theo dõi (Mức 2).** Bảng 4.3 (từ draft) xếp theo dõi ở Mức 2, luật ở lại ở Mức 1; trong code `dwell` đếm `present_since` theo từng track (`docs/brain/thanh-phan/rules.md`). Bước 2 giữ nguyên cách xếp của Bảng 4.3 cho khớp; nhóm cân nhắc có chuyển luật ở lại sang Mức 2 không.
- Câu "chỉ thu hình của người đồng ý" ở 1.4.1 trỏ sang mục 3.4 (`rieng-tu.tex`, chưa viết): Bước 4 phải viết khớp.
- Giá camera và webcam ở 1.2 (720.000–920.000 đồng so với 450.000 đồng) là giá ngày 15/11 và 06/12; Bước 5 kiểm lại cùng Bảng 4.1.
- Người ở xa (không chạy nhận mặt, không bị đếm "chưa rõ") chưa nêu ở 1.4.2 cho gọn; nêu ở Chương 5 (mục luật cảnh báo).
- Khi xong dashboard: thêm một dòng vào Bảng 1.1 (hàng Web, cột "Nhóm thực hiện") và Bảng 4.3.
