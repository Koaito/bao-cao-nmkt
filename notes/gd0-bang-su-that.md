# Giai đoạn 0: Bảng sự thật của sản phẩm và đối chiếu với draft

Nguồn: `camera-ai-v2.zip` (ảnh chụp ngày 05–06/12/2026) và `nmkt_đã_note.docx`.
Quy ước: báo cáo coi bản trong zip là bản mới nhất, **không nêu số phiên bản**; khi cần mốc thì dùng ngày tháng.

---

## 1. Sản phẩm hiện tại (nguồn: `config/config.default.yaml`, `docs/CONTEXT.md`, `docs/KE_HOACH.md`)

| Hạng mục | Giá trị hiện tại | Ghi chú cho báo cáo |
|---|---|---|
| Camera | Webcam USB, 1280×720, MJPG, DirectShow, 15 FPS; nguồn video khai báo trong cấu hình | RTSP: chỉ là hướng phát triển |
| Phát hiện người | YOLO11m, imgsz 960, conf 0,2, device tự chọn (GPU nếu có) | Draft đang ghi YOLOv8s ở nhiều chỗ |
| Theo dõi | ByteTrack mặc định; DeepSORT là lựa chọn thứ hai. `lost_s` = 1,5; `match_thresh` = 0,6; `new_thresh` = 0,5 | Các giá trị còn là giá trị tạm, chưa đo lại trên clip thật |
| Nhận mặt | InsightFace buffalo_l (ArcFace); ngưỡng cosine **0,45**; bỏ phiếu nhiều khung; mỗi tên chỉ gắn cho một track | Draft đang ghi ngưỡng 0,50 |
| Luật cảnh báo | Chỉ xét người lạ. Hai lý do báo động ở mọi chế độ: **vùng cấm** và **ở lại quá T giây** (T = 10, cooldown = 30 s). "Chưa rõ" quá 6 s thì xử như người lạ | |
| Chế độ nghiêm ngặt | Công tắc tay (nhớ qua lần khởi động) + tùy chọn tự bật theo khung giờ (mặc định tắt). **Chỉ chụp ảnh**, không phải lý do báo động, không tính Q2/Q4 | Draft đang mô tả "Vắng nhà" và "ban đêm" như lý do báo động riêng |
| Cảnh báo | Âm thanh ở máy chủ + ảnh bằng chứng + dòng log SQLite; xóa ảnh cũ sau 30 ngày | |
| Web | FastAPI; xem live; vẽ vùng cấm; chỉnh tham số luật/AI; log cuộn ảo; đăng ký người quen. **Trang dashboard đo chưa có giao diện**: mới có API `/api/metrics/live` và `/api/metrics/quality` (đã sửa ở Giai đoạn 2) | **Preset đã bỏ khỏi phạm vi**; draft còn nhắc 2 chỗ (dòng 739, 757) |
| Kiểm thử tự động | Khoảng 900 test (905 đạt, 5 bỏ qua ở môi trường thử), có test giao diện bằng Chromium thật | Chưa chạy lại trên máy demo; **phải chạy lại và ghi con số thật** |

## 2. Định nghĩa Q1–Q5 (nguồn: Excel, sheet "Phạm vi và quy tắc", mục E)

| Mã | Chỉ tiêu | Mục tiêu khởi điểm | Cách đo |
|---|---|---|---|
| Q1 | FPS toàn pipeline trên laptop demo | ≥ 10 FPS | Ghi FPS trong 5 phút chạy, sau khi máy đã nóng |
| Q2 | Độ trễ cảnh báo | ≤ 3 s (chấp nhận ≤ 5 s) | Từ lúc người lạ vi phạm đến lúc phát âm; ít nhất 10 lần đo |
| Q3 | Nhận đúng người quen / nhầm người lạ thành người quen | ≥ 85% / ≤ 2% | Chạy trên clip test có người đã và chưa đăng ký |
| Q4 | Báo động giả | ≤ 3 lần / 30 phút | Chạy liên tục 30 phút ở kịch bản thường |
| Q5 | Phát hiện người: so các cấu hình model | Không đặt ngưỡng cứng | Cùng bộ clip test cố định |

**Cần chỉnh Q5:** Excel định nghĩa "model gốc so với model fine-tune", nhưng nhóm đã quyết định **không fine-tune** (Cổng 1 = KHÔNG ĐI, 28/11). Q5 nên đổi thành "so sánh model gốc n / s / m theo imgsz". Nhóm cần đồng ý chỉnh Excel cho khớp.

**Chỗ đặt trong báo cáo:** định nghĩa Q1–Q5 nên nằm ở Chương IV (yêu cầu chức năng/kỹ thuật, mục 4.4–4.5) hoặc một mục "Chỉ tiêu đánh giá" riêng ở cuối Chương I; Chương VI chỉ tham chiếu lại bằng `\ref`. Hiện Chương VI nhắc "chỉ tiêu đã đặt ở Chương I" nhưng Chương I không có.

## 3. Đối chiếu draft và sản phẩm: các chỗ phải viết lại

| # | Chỗ trong draft | Vấn đề | Hướng xử lý |
|---|---|---|---|
| 1 | Mô tả luật, Chương II.4, IV.7, V.6, VI.5 ("ban đêm" ×11, "Vắng nhà" ×7, "strict" ×6) | Mô tả hai lý do báo động riêng, đã bị bỏ | Viết lại: chỉ còn vùng cấm + ở lại; chế độ nghiêm ngặt = chụp ảnh |
| 2 | Chương III (thu thập, "huấn luyện", "tăng cường dữ liệu") | Nhóm không fine-tune YOLO | Viết lại thành "dữ liệu dùng để đo và đánh giá" |
| 3 | Mục tiêu Mức 3 (Chương I): "tinh chỉnh mô hình...", nhận biết hành vi, ban đêm, góc máy | Không còn trong phạm vi | Chuyển sang hướng phát triển hoặc ghi rõ "không thực hiện" |
| 4 | Mô hình YOLO: YOLOv8 ×8 | Mặc định hiện tại là YOLO11m | Xác nhận và sửa; số 21,8 ms/khung (dòng 814, 901) cần xác định đo trên model nào |
| 5 | Ngưỡng nhận mặt 0,50 (dòng 554, 816, 832, 859) | Hiện là 0,45 | Sửa; giải thích lý do hạ ngưỡng |
| 6 | "pytest: 345 đạt" (dòng 821) | Đã cũ | Chạy lại, ghi số thật |
| 7 | Preset (dòng 739, 757) | Đã bỏ | Xóa |
| 8 | Đánh số: Chương I đánh 2.1–2.3; mục lục ghi 1.3.3, 1.3.4; Chương VI gọi "Bảng 5.x" | Lỗi đánh số tay | LaTeX tự đánh số bằng `\label`/`\ref` |
| 9 | Bảng 5.5 (hiệu năng) trống gần hết; bảng 5.4 thiếu dòng "Kiểm thử sau sửa" | Thiếu số liệu | Đo thật (xem mục 5) |
| 10 | Danh sách thành viên: "Trân An Định" | Sai chính tả ("Trần An Định"); thiếu MSSV nhiều người | Hỏi nhóm bổ sung |

## 4. Đề xuất phạm vi báo cáo (để chốt ở Giai đoạn 2)

**Đã xong và có số đo thật (có thể viết chắc):** thu nhận camera (15 FPS, 10 phút không treo, tự nối lại), phát hiện người YOLO, theo dõi ByteTrack, nhận mặt (ngưỡng quét 23/23 ảnh), luật cảnh báo, lưu sự kiện SQLite, giao diện web.

**Đã xong nhưng chưa đo đủ (viết kèm mục "chưa kiểm"):** Q2 (độ trễ trên máy thật), Q4 (báo động giả 30 phút), Q3 trên clip test, so sánh ByteTrack/DeepSORT, hai người đi sát nhau định lượng, số test trên máy demo.

**Không làm (viết ở hạn chế / hướng phát triển):** fine-tune YOLO, nhận biết hành vi, camera IP/RTSP, gửi thông báo ra ngoài máy, đăng nhập/phân quyền, nhiều camera, ban đêm hồng ngoại. Từ `IDEAS.md`: ReID thân hình, phiếu nhận mặt có trọng số, nạp lại kho người quen, TensorRT FP16.

## 5. Việc đo thật cần làm để Chương VI đủ số liệu (đề xuất cho Giai đoạn 6a)

1. **Q1:** ghi FPS 5 phút sau khi máy nóng (dashboard đã có).
2. **Q2:** ít nhất 10 lần đo độ trễ cảnh báo; công cụ có sẵn trong `/api/events/summary`.
3. **Q4:** chạy 30 phút ở kịch bản thường, đếm báo động giả.
4. **Q3:** chạy trên clip test có người đã/chưa đăng ký.
5. **Bảng hiệu năng (Bảng 5.5):** YOLO, ByteTrack, nhận mặt, YOLO + nhận mặt, lớp đông, độ trễ camera→AI, độ ổn định.
6. Chạy lại `pytest` trên máy demo và ghi con số.

## 6. Việc cần nhóm trả lời

- **Hạn nộp:** Excel ghi 12/12; cần xác nhận hạn hiện tại (mốc kế hoạch Giai đoạn 2–5 phụ thuộc vào đây).
- Nhóm đồng ý chỉnh Q5 và các dòng liên quan trong Excel cho khớp quyết định không fine-tune?
- MSSV còn thiếu và tên đúng của từng thành viên.
