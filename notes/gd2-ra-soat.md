# Giai đoạn 2, nửa đầu: rà soát bố cục và đề xuất sửa, xóa, thêm mục

Trạng thái: **bản đề xuất, chờ nhóm duyệt.** Chưa sửa gì trong `chapters/`, `appendix/`, `preamble/`.
Nửa sau của Giai đoạn 2 (chốt mục lục cuối, chốt phạm vi, dựng lại khung mục trong LaTeX) làm sau khi nhóm trả lời các câu ở mục 7.

Nguồn đối chiếu: bản draft `nmkt_đã_note.docx`, repo `camera-ai-v2` (ảnh chụp 05–06/12/2026), Excel `File_tong_hop_BTL_NMKT.xlsx`, `notes/gd0-bang-su-that.md`.
Quy ước: báo cáo coi repo trong zip là bản mới nhất, không nêu số phiên bản.

---

## 1. Kết luận ngắn

1. Draft có 7 chương và khung khá ổn, nhưng **Chương V (triển khai) mô tả một cấu trúc code đã không còn**, nên phải viết lại từ code mới. Đây là phần lệch nặng nhất.
2. Nên **tách Chương IV** (khảo sát + thiết kế, dài và lẫn nhiều thứ) thành hai chương, để có chỗ đặt chỉ tiêu Q1–Q5. Hiện Chương VI nhắc "chỉ tiêu đã đặt ở Chương I" nhưng Chương I không có.
3. **Chương III** nói về "huấn luyện" và "tăng cường dữ liệu", trong khi nhóm không fine-tune. Cần đổi hướng thành "dữ liệu và phương pháp đo".
4. Có **ba chỗ GD0 chưa nêu** hoặc nêu chưa đúng, nằm ở mục 3.
5. Chương VI chỉ ghi được số thật cho một phần. Q1 đang **sát hoặc dưới ngưỡng** ở cấu hình mặc định (mục 4); Q2, Q3, Q4 chưa có số đo sạch.

Đề xuất sơ bộ: 7 chương → **8 chương + 3 phụ lục**, bỏ 3 mục, gộp 2 cặp mục, thêm 7 mục (bảng ở mục 5).

---

## 2. Ranh giới giữa các chương (để hết lặp)

Draft hiện mô tả cùng một thứ ba lần: lý thuyết (II), thiết kế (IV.7) và triển khai (V). Đề xuất ranh giới:

| Chương | Trả lời câu hỏi | Không viết ở đây |
|---|---|---|
| Lý thuyết | Nó **là gì**, chạy theo nguyên lý nào | Tham số, tên tệp, kết quả đo của nhóm |
| Khảo sát và yêu cầu | Cần **làm gì**, đạt mức nào (Q1–Q5) | Cách làm |
| Thiết kế | Định **làm thế nào**: kiến trúc, luồng, luật | Mã nguồn, lỗi gặp phải |
| Triển khai | **Đã làm thế nào**: từng module, tham số thật, lỗi và cách sửa | Giải thích lý thuyết lại |
| Kiểm thử | **Kết quả** đo được và còn thiếu gì | Mô tả lại thiết kế |

Phần "hướng phát triển" (ReID thân hình, phiếu nhận mặt có trọng số, nạp lại kho người quen, TensorRT FP16, tách nhận mặt khỏi vòng YOLO, lấy từ `docs/IDEAS.md`) **chỉ viết ở Chương cuối**, không rải vào các chương khác.

---

## 3. Điều phát hiện thêm so với GD0

| # | Phát hiện | Bằng chứng | Hướng xử lý |
|---|---|---|---|
| a | **GD0 ghi web có "dashboard đo (CPU/RAM/GPU, Q2, Q4)", nhưng giao diện này chưa có.** Mới có API `/api/metrics/live` và `/api/metrics/quality` (S10.0–S10.3, "chưa có giao diện") | `README.md` dòng S10; `docs/notes/S10.md`; `web/js/ui/` không có tệp nào gọi `api/metrics` | Báo cáo chỉ mô tả phần backend đo; trang `/dashboard` ghi là chưa làm. Cần sửa lại dòng Web trong `gd0-bang-su-that.md` |
| b | **Excel sheet "Phạm vi và quy tắc" còn hai chỗ lệch**: hàng Web (mục B) còn "bảng tham số và preset" (preset đã bỏ, xem `docs/brain/quyet-dinh/bo-preset.md`); Q5 (mục E) còn "so model gốc với model fine-tune" | Excel, sheet "Phạm vi và quy tắc" | Nhóm sửa Excel cùng lúc với Q5 đã nêu trong todo |
| c | Draft và repo **lệch cấu trúc code**: draft dùng `trackers.py`, `face_id.py`, `gallery.py`, `identity.py`, `store.py`, `alerts.py`, `pipeline.py`, `imageio.py`, `downtime.py`, `app/api/*` (5 router, WebSocket). Repo hiện có 22 module phẳng: `capture, detector, tracker, faces, naming, known, rules, rules_store, analyzer, alerting, events, retention, metrics, sysmon, quality, signals, evaluate, overlay, mjpeg, config, server, faces_api` | `ls app/`; `grep -i websocket` chỉ ra ghi chú "không cần WebSocket như bản cũ" ở `web/js/ui/live.js` và `docs/WEB.md` | Viết lại toàn bộ Chương V, kể cả bảng thành phần ở 4.6. **Bỏ mọi chỗ nhắc WebSocket** (draft có 6 chỗ); sản phẩm dùng MJPEG qua HTTP và hỏi REST định kỳ |

Các lệch khác đã có trong GD0 (mục 3) vẫn đúng, tôi chỉ bổ sung thông số cụ thể ở mục 6.

---

## 4. Số đo hiện có trong repo hỗ trợ được chỉ tiêu nào

Tính trực tiếp từ `data/metrics/*.csv`, `data/bench/*`, `data/events.db` của zip.

| Chỉ tiêu | Hiện có gì | Dùng được cho báo cáo? |
|---|---|---|
| **Q1** FPS ≥ 10 | 9 phiên chạy YOLO11m @ 960 dài từ 3,5 đến 15,3 phút. Trung vị `ai_fps` mỗi phiên: 8,4; 12,1; 12,0; 12,6; 12,3; 10,1; 9,7; 9,5; 9,5. Bốn phiên gần nhất (04–05/12) chỉ 9,5–10,1 FPS, thời gian YOLO tăng từ khoảng 77 ms lên 96–102 ms | **Chưa.** Chưa có lần đo chuẩn (5 phút sau khi máy nóng, cấu hình chốt). Nguyên nhân tụt FPS chưa rõ (nguồn điện, nhiệt, xung GPU hay thay đổi khác); cần xác minh. Cùng bộ dữ liệu, YOLOv8s @ 640 đạt trần 15 FPS của webcam (14.136 mẫu) |
| **Q2** độ trễ ≤ 3 s | `events.db` có 13 báo động (đều `dwell`), `latency_ms` từ 6 ms đến 230 s | **Không.** Đây là các lần chạy thử trong lúc phát triển, 9/13 đã gắn "Giả". Độ trễ của luật `dwell` được tính từ lúc điều kiện bắt đầu đúng nên rất lớn (xem `docs/brain/thanh-phan/do-luong.md`); chưa phải phép đo Q2 theo quy trình. Cần ≥ 10 lần đo sạch |
| **Q3** nhận đúng ≥ 85% | `face_eval` 28/11: quét ngưỡng 0,30–0,60 trên 23 ảnh đăng ký của 3 người; **0,36–0,56 đều đúng 23/23, 0 nhầm, 0 người lạ lọt**; ≤ 0,34 bắt đầu nhận nhầm người lạ (10, 5, 2 trường hợp ở 0,30; 0,32; 0,34); ≥ 0,58 bắt đầu bỏ sót | **Chỉ là số phụ.** Là ảnh đăng ký, không phải clip. Q3 cần clip test (mục S4.5 đã hoãn vì chưa có người quay) |
| **Q4** ≤ 3 giả / 30 phút | Chưa có phiên 30 phút chuẩn. `events.db` có 13 báo động, 9 đã gắn "Giả", 4 chưa gắn nhãn, không gắn được với phiên nào | **Chưa.** Cần chạy 30 phút ở kịch bản thường |
| **Q5** so n/s/m | `bench_repeat` 27/11 (máy cắm sạc, GPU Quadro T2000): trung vị ms/khung ở 640: v8n 11,3; v8s 21,8; v8m 45,3; yolo11m 49,6; yolo26m 49,8; yolo26l 62,2. Ở 416: 10,3; 12,7; 25,4; 25,6; 25,7; 31,6. Không có 960 trong bench (960 chỉ thấy trong `metrics`). **Không có recall** vì chưa có clip gán nhãn | **So tốc độ làm được ngay.** So độ chính xác cần clip có nhãn |

Hai điểm rút ra:

- Con số **"21,8 ms/khung (≈ 46 FPS)" trong draft đúng là YOLOv8s ở imgsz 640**, không phải 960 như draft ngụ ý. Giữ số, sửa mô tả.
- Q1 là chỉ tiêu có rủi ro không đạt ở cấu hình mặc định (YOLO11m @ 960). Chuyện này ảnh hưởng đến cách viết "Ưu điểm" và "Kết luận", nên cần nhóm quyết (câu hỏi 1, mục 7).

---

## 5. Đề xuất mục lục: từng mục giữ, sửa, xóa, gộp, thêm

Ký hiệu hành động: **GIỮ** (sửa nhẹ), **VIẾT LẠI**, **MỚI**, **GỘP**, **BỎ**, **CHỜ SỐ LIỆU**.

### Chương 1. Tổng quan đề tài (draft: Chương I)

| Mục | Hành động | Lý do và ghi chú |
|---|---|---|
| Đặt vấn đề | GIỮ | Đối chiếu với ba camera khảo sát ở Chương 4 bằng `\secref` |
| Lý do chọn đề tài | GIỮ | Kiểm lại nguồn [1]–[3] (số liệu, ngày); bỏ chữ "huấn luyện" ở ý "tính mới" |
| Mục tiêu thực hiện đề tài | **VIẾT LẠI** | Bỏ "ổn định tối thiểu 3 tiếng" (bằng chứng hiện có: phiên ghi dài nhất 39,5 phút, thử camera 10 phút). Bỏ "theo từng khung giờ". Bỏ highlight "khoảng 3 ngày". Mức 3 ("tinh chỉnh mô hình", nhận biết hành vi, ban đêm, đổi góc máy) đều ngoài phạm vi: chuyển sang hướng phát triển |
| Phạm vi và các khái niệm | **MỚI** | Định nghĩa người quen, người lạ, người qua đường, kẻ đột nhập (kẻ đột nhập là một sự kiện, không phải nhãn ngoại hình); lấy từ Excel mục B, C |
| Bố cục báo cáo | **MỚI** | Một đoạn ngắn, viết sau cùng |

### Chương 2. Cơ sở lý thuyết (draft: Chương II, 8 mục → 6 mục)

| Mục | Hành động | Lý do và ghi chú |
|---|---|---|
| Phát hiện người bằng YOLO | GIỮ | Sửa tên model (YOLO11m); thay tài liệu [17] cho khớp |
| Theo dõi bằng ByteTrack | GIỮ | DeepSORT chỉ nhắc ngắn, là lựa chọn thứ hai |
| Nhận diện khuôn mặt (InsightFace, ArcFace) | GIỮ | Ngưỡng 0,45; bỏ câu "đặt theo hướng chặt" nếu không còn đúng; phần bỏ phiếu chỉ nêu nguyên lý |
| Vùng cấm và Ray-Casting | GIỮ, **bỏ 2.4.3** | Mục "Luật cảnh báo" trùng với phần thiết kế, chuyển sang Chương 5 |
| SQLite, FastAPI, MJPEG | **GỘP** (2.5 + 2.6) | Gộp thành "Lưu trữ và truyền dữ liệu"; thay phần WebSocket bằng MJPEG qua HTTP; xử lý tài liệu [20] |
| Các đại lượng đánh giá | GIỮ | Bỏ câu về "tập huấn luyện"; chỉ tiêu Q1–Q5 định nghĩa ở Chương 4, không lặp ở đây |
| Lý do lựa chọn công nghệ (2.8) | **BỎ khỏi chương này** | Chuyển vào mục đề xuất phương án (Chương 4) để chương lý thuyết chỉ nói "là gì" |

### Chương 3. Dữ liệu và phương pháp đo (draft: "Tổng quan về thu thập dữ liệu")

| Mục | Hành động | Lý do và ghi chú |
|---|---|---|
| Ảnh đăng ký người quen | **VIẾT LẠI** | Dữ liệu thật: 3 người, 8 ảnh mỗi người (thẳng, trái, phải, ngửa, cúi, cười, khác, xa). Không đưa ảnh khuôn mặt vào repo |
| Video và kịch bản thử nghiệm | **VIẾT LẠI, cần nhóm xác nhận** | Không có clip nào trong zip. Cần biết: hiện có bao nhiêu clip, ai quay, ai đồng ý (Excel "Tài liệu và báo cáo" dòng 5) |
| Số đo vận hành và công cụ đo | **MỚI** | `data/metrics` (CSV mỗi 0,5 s), `data/bench`, `tools/` (`bench_repeat`, `track_clip`, `face_eval`), `/api/events/summary` |
| Quyền riêng tư và sự đồng ý | **MỚI** | Excel mục H |
| ~~Chuẩn hóa và tăng cường dữ liệu (3.2.2)~~ | **BỎ** | Nhóm không huấn luyện nên không có tăng cường dữ liệu. Phần "làm sạch, chọn lọc" gộp vào mục video |
| ~~Video thu thập trên mạng~~ | **BỎ hoặc gộp** | Chỉ giữ nếu thật sự đã dùng để đo; nếu chỉ để "huấn luyện" thì bỏ (cần nhóm xác nhận) |

### Chương 4. Khảo sát và yêu cầu hệ thống (tách ra từ Chương IV)

| Mục | Hành động | Lý do và ghi chú |
|---|---|---|
| Khảo sát sản phẩm hiện có | GIỮ | Kiểm lại thông số và giá (15/11/2026) với nguồn [8]–[15] |
| So sánh giải pháp | GIỮ | Cột "Hệ thống của nhóm": sửa YOLOv8s → YOLO11m (ngưỡng 0,45 đã đúng); chi phí 450.000 đồng đang bị highlight, cần chốt; "bảng 3.1" thành tham chiếu tự động |
| Đề xuất phương án và lý do chọn công nghệ | **GỘP** (4.3 + 2.8) | Bảng lý do chọn ghi YOLO11m; phương án thay thế chỉ so bằng đặc tính, trừ n/s/m đã đo tốc độ |
| Yêu cầu chức năng | GIỮ, sửa 2 dòng | #7 (nghiêm ngặt = chụp ảnh, không phải lý do báo động); #15 (bỏ "chế độ demo", sản phẩm không có). #13 không nhắc preset nên giữ |
| Yêu cầu kỹ thuật | GIỮ, sửa nhẹ | "NextjS" là sai, web là HTML/CSS/JS thuần; Python 3.12–3.14 (`check_env.py`); model hiện tại |
| Chỉ tiêu đánh giá Q1–Q5 | **MỚI** | Bảng 5 chỉ tiêu (mục 2 của GD0); sửa Q5 thành "so n/s/m theo imgsz". Chương 7 chỉ tham chiếu lại bằng `\ref` |

### Chương 5. Thiết kế hệ thống (tách ra từ Chương IV)

| Mục | Hành động | Lý do và ghi chú |
|---|---|---|
| Kiến trúc tổng thể | **VIẾT LẠI** (draft 4.6, đang highlight) | Dựa trên `docs/brain/luong-chay.md` và `thanh-phan/*`; tên tệp v2; MJPEG + REST; vẽ lại sơ đồ |
| Quy trình xử lý và cảnh báo | **VIẾT LẠI** (draft 4.7, highlight 4.7.2–4.7.4) | Luật chỉ còn vùng cấm + ở lại quá T; chế độ nghiêm ngặt = chụp ảnh; "chưa rõ" quá 6 s xử như người lạ. Thêm mục "Luật cảnh báo" nhận từ 2.4.3 |
| Giao diện website | GIỮ, sửa | Thêm nút Chế độ nghiêm ngặt, thẻ Người quen; thay ảnh prototype bằng ảnh chụp web thật |

### Chương 6. Triển khai và xây dựng sản phẩm (draft: Chương V, **viết lại toàn bộ**)

| Mục | Hành động | Nguồn mới |
|---|---|---|
| Môi trường và công cụ | VIẾT LẠI | `constraints.txt`, `check_env.py`; bảng thư viện lấy từ `constraints.txt`, không gõ tay |
| Module thu nhận hình | VIẾT LẠI | `app/capture.py`, `docs/brain/thanh-phan/dau-vao.md` |
| Module phát hiện người | VIẾT LẠI | `app/detector.py`, `docs/notes/S2.md` |
| Module theo dõi | VIẾT LẠI | `app/tracker.py`, `docs/notes/S3.md`; tham số mới: `lost_s` 1,5; `match_thresh` 0,6; `new_thresh` 0,5 (draft ghi 0,8 và `track_buffer` 30) |
| Module nhận diện khuôn mặt | VIẾT LẠI | `app/faces.py`, `naming.py`, `known.py`; `recheck_s` hiện 3 (draft ghi 10) |
| Module luật | VIẾT LẠI | `app/rules.py`, `rules_store.py` |
| Module cảnh báo và lưu trữ | VIẾT LẠI | `app/alerting.py`, `events.py`, `retention.py`; chỉ có **một bảng `events` (19 cột)** trong `data/events.db`; metrics CSV hiện **15 cột** (draft ghi 5 bảng, 15 cột và 7 cột) |
| Máy chủ API và giao diện web | VIẾT LẠI (gộp 5.8 + 5.9) | `app/server.py`, `faces_api.py`, `web/`; không còn WebSocket |
| Công cụ đo và giám sát | **MỚI** | `app/metrics.py`, `sysmon.py`, `quality.py`, `signals.py`; chỉ nêu phần backend (xem mục 3a) |
| Tích hợp và kiểm thử tự động | VIẾT LẠI | `run.py`; **số test chạy lại trên máy demo rồi mới ghi** (hiện ghi nhận ~905 test trong môi trường thử, chưa chạy trên máy demo; draft có hai số cũ là 162 và 345) |

### Chương 7. Kiểm thử và đánh giá (draft: Chương VI)

| Mục | Hành động | Lý do và ghi chú |
|---|---|---|
| Mục tiêu và môi trường kiểm thử | GIỮ, sửa | Trỏ về mục chỉ tiêu bằng `\ref`; webcam "Rapoo C260" **không thấy trong repo**, cần nhóm xác nhận; Python ghi một giá trị (draft ghi 3.12 ở 4.5.1 và 6.1 nhưng 3.12–3.14 ở 5.1, demo dùng 3.14) |
| Các trường hợp kiểm thử | GIỮ, sửa | Bỏ dòng "Vắng nhà" → "Chế độ nghiêm ngặt: chụp ảnh, không báo động"; thêm kịch bản kế thừa ID |
| Kết quả kiểm thử từng chức năng | GIỮ, sửa | Bảng 5.3 → tự đánh số; bỏ "(bản 0.3.29)", dùng ngày; "ngưỡng chọn 0,50" → 0,45; bảng 6.3.1 còn thiếu dòng "Kiểm thử sau sửa" |
| Đánh giá hiệu năng | **CHỜ SỐ LIỆU** | Bảng hiệu năng đang trống. Điền theo (model, imgsz); chờ đo Q1 và Q5 |
| Đánh giá độ chính xác và cảnh báo | **CHỜ SỐ LIỆU** | Q2 (≥ 10 lần), Q3 (clip test), Q4 (30 phút). Số theo dõi hiện có (`track_clip` 28/11, YOLOv8s, `lost_s` = 5 s) đo **trước khi hạ `lost_s` xuống 1,5**: phải ghi rõ điều kiện đo |
| Tổng hợp theo chỉ tiêu Q1–Q5 | **MỚI** | Một bảng: chỉ tiêu, mục tiêu, số đo, đạt hoặc "chưa kiểm" |
| Hạn chế về kiểm chứng | VIẾT LẠI | Chỉ nêu hạn chế của việc **đo** (mẫu nhỏ, không có clip nhãn, đo trên một máy); nhược điểm của sản phẩm để ở Chương 8 |

### Chương 8. Kết luận và hướng phát triển (draft: Chương VII)

| Mục | Hành động | Lý do và ghi chú |
|---|---|---|
| Ưu điểm và nhược điểm | GIỮ, sửa | Bỏ "chạy 3 tiếng không treo". Ưu điểm FPS: dùng số đo thật từ Q1, không dùng số của YOLOv8s |
| Kết luận | GIỮ, sửa | Đối chiếu Mức 1–2 với kết quả đo; Mức 3 ghi rõ "không thực hiện" |
| Hướng phát triển | **VIẾT LẠI** | Lấy từ `docs/IDEAS.md` và mục "Không làm" trong Excel |

### Phụ lục

| Phụ lục | Nội dung | Nguồn |
|---|---|---|
| A. Tham số cấu hình | Bảng từ `config/config.default.yaml`, dùng macro trong `preamble/facts.tex` | config |
| B. Các API chính | Từ `app/server.py`, `faces_api.py` | code, `docs/WEB.md` |
| C. Sử dụng công cụ AI | Một đoạn ngắn nêu có dùng AI gì; nhật ký chi tiết giữ riêng, chỉ đưa khi được hỏi (theo ý nhóm) | Excel sheet "Khai báo AI" |

Danh mục hình, bảng, từ viết tắt giữ như khung GD1.

---

## 6. Các chỗ draft lệch repo, gom một nơi (để Giai đoạn 3 không phải tìm lại)

| Chỗ trong draft | Draft ghi | Repo hiện tại |
|---|---|---|
| Model phát hiện | YOLOv8s (nhiều chỗ), `models/yolov8s.pt` | `models/yolo11m.pt`, imgsz 960, conf 0,2 |
| Số 21,8 ms/khung | gắn với imgsz 960 | Đúng là YOLOv8s @ 640 (`bench_repeat` 27/11: 21,81 ms) |
| Ngưỡng nhận mặt | 0,50 | 0,45 (hạ từ 0,50 ở 04/12) |
| Cửa sổ bỏ phiếu | "từ ngưỡng 0,50 … ít nhất 3 phiếu" | cần đọc lại `app/faces.py` và `naming.py` khi viết (tham số đang đổi) |
| Theo dõi | `match_thresh` 0,8; `track_buffer` 30 | `lost_s` 1,5; `match_thresh` 0,6; `new_thresh` 0,5 |
| Kiểm lại danh tính | `recheck_sec` 10 | `recheck_s` 3 |
| Luật | strict là một lý do báo động, bật bằng "Vắng nhà" hoặc 22:00–05:00 | Chỉ còn `zone` và `dwell`; chế độ nghiêm ngặt chỉ chụp ảnh (`capture`); công tắc được nhớ qua khởi động |
| Giao tiếp web | REST + WebSocket | MJPEG (thẻ `<img>`) + REST |
| Preset (mục 5.7: bảng `presets`; mục 5.8: "chọn nhanh 3 preset") | có | Đã bỏ |
| "Chế độ demo" (yêu cầu #15) | có | Không có trong sản phẩm |
| Giao diện | "NextJS" | HTML/CSS/JS thuần |
| Số test | 162 (5.9) và 345 (6.3) | ~905 trong môi trường thử, chưa chạy lại trên máy demo |
| Lưu trữ | 5 bảng, bảng `events` 15 cột | 1 bảng `events`, 19 cột |
| Metrics CSV | 7 cột | 15 cột (`ts, camera, ai_fps, cam_fps, det_ms, lag_ms, n_people, skipped, model, imgsz, device, ram_mb, n_known, n_stranger, n_pending`) |
| Chạy 3 tiếng | mục tiêu và ưu điểm | Chưa có bằng chứng; dài nhất 39,5 phút |
| Chỉ tiêu | Chương VI nói "đã đặt ở Chương I" | Chương I không có; chuyển về Chương 4 |
| Đánh số | Chương I đánh 2.1, 2.2…; mục lục ghi 1.3.3; "Bảng 5.x" ở Chương VI | LaTeX tự đánh số |
| Tài liệu tham khảo | [7], [23], [24] không được trích; [20] (WebSocket) hết căn cứ | Rà ở Giai đoạn 5 |

---

## 7. Câu hỏi cần nhóm trả lời trước khi chốt (nửa sau Giai đoạn 2)

1. **Q1 và cấu hình mặc định.** Ở YOLO11m @ 960, các lần chạy gần nhất chỉ đạt khoảng 9,5–10 FPS (Q1 ≥ 10). Nhóm muốn (a) giữ YOLO11m @ 960 và báo cáo trung thực là sát hoặc dưới ngưỡng, hay (b) đo lại và chọn cấu hình khác (ví dụ 640) cho Q1? Quyết định này đổi cách viết Chương 6, 7 và 8.
2. **Clip kiểm thử.** Hiện có bao nhiêu clip, ai quay, ai đồng ý? Nếu chưa có, Q3 và phần so sánh độ chính xác ở Q5 sẽ ghi "chưa kiểm" và nằm ở hướng phát triển.
3. **Tách Chương IV thành hai chương** (Khảo sát và yêu cầu; Thiết kế). Nhóm đồng ý không?
4. **Video thu thập trên mạng** (mục 3.1.1 draft): đã dùng để đo gì chưa, hay chỉ để "huấn luyện"? Nếu chỉ để huấn luyện thì bỏ.
5. **Webcam "Rapoo C260"** và **phiên bản Python của máy demo** (3.12 hay 3.14): ghi theo giá trị nào?
6. **Hạn nộp báo cáo** (Excel ghi 12/12; phiên trước nhóm nói còn khoảng 2 tuần): cần ngày chính xác để chia lịch Giai đoạn 3–5.
7. **Sửa Excel** (nhóm tự sửa, báo cáo sẽ bám theo): Q5 (bỏ fine-tune), hàng Web ở mục B (bỏ "preset"), hạn nộp.

---

## 8. Việc làm ở nửa sau Giai đoạn 2 (sau khi nhóm duyệt)

1. Chốt mục lục theo mục 5 (có chỉnh theo câu trả lời).
2. Chốt phạm vi: ba nhóm "đã xong có số đo", "đã xong chưa đo đủ", "không làm". Bản nháp đã có ở `gd0-bang-su-that.md` mục 4; cần sửa dòng dashboard theo mục 3a.
3. Dựng lại `chapters/` và `notes/migration-tracker.md` theo mục lục đã chốt, tạo `\label` có tiền tố, cập nhật `figure-plan.md`.
4. Cập nhật `README.md` và `notes/todo.md` (xóa các câu đã được trả lời).
