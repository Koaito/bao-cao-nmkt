# Chương 4: Khảo sát và yêu cầu hệ thống: thay đổi so với bản draft

> Mục đích: ghi lại **đã đổi gì** khi chuyển từ draft Word sang LaTeX, để nhóm đối chiếu mà không phải đọc lại cả hai bản.
> Cột "Dự kiến" lấy từ bố cục chốt ở Giai đoạn 2. Cột "Đã đổi thực tế" điền khi chuyển xong từng mục (nhớ ghi số liệu cũ → mới và nguồn).

## Tổng quan chương

- Vị trí trong draft: Chương IV ("Khảo sát và thiết kế hệ thống"), mục 4.1 đến 4.5. Mục 4.1–4.2 đã chuyển ở Bước 1a, mục 4.3–4.5 ở Bước 1b (06/12/2026).
- Thay đổi về cấu trúc (thêm, bỏ, gộp, tách mục): 4.3 (draft) gộp với 2.8 thành mục "Đề xuất phương án và lựa chọn giải pháp" gồm hai tiểu mục (Phương án lựa chọn; Lý do lựa chọn công nghệ). Yêu cầu chức năng: 15 → 14 dòng (bỏ #15), mỗi dòng có nhãn `req:ch04-cn-...`. Mục chỉ tiêu Q1–Q5 để Bước 1c.
- Nội dung bị bỏ hẳn và lý do: yêu cầu #15 "Chế độ demo" (chỉ xét vùng cắt nhỏ, xử lý cách khung, không lưu ảnh người lạ): sản phẩm không có chế độ này (chỉ có `tools.demo_server` để xem thử web không cần webcam, không phải chức năng của hệ thống). Đoạn 2.8 "Bộ ba YOLOv8, ByteTrack và InsightFace vì vậy cân bằng được yêu cầu thời gian thực" viết lại thành kỳ vọng, vì Q1 chưa đo xong.

## Từng mục

| Mục | Hành động | Nguồn trong draft | Dự kiến đổi | Đã đổi thực tế | Trạng thái |
|---|---|---|---|---|---|
| Khảo sát các sản phẩm camera chống trộm hiện có | GIỮ | 4.1 | Kiểm lại thông số và giá (15/11/2026) với nguồn [8]-[15] | Thông số đối chiếu lại với trang/datasheet hãng, đều khớp; thêm 15 FPS cho Tapo; bỏ tên gói "Imou Protect"; giá giữ như draft (xem "Việc còn nghi ngờ"); bỏ hình ba camera (nhóm quyết định) | đã chuyển; còn nghi ngờ |
| So sánh các giải pháp trên thị trường | GIỮ | 4.2 | Cột hệ thống của nhóm: YOLO11m; chi phí 450.000 đồng cần chốt | Cột nhóm đối chiếu với `config.default.yaml` và code; dòng "Phát hiện AI" của 3 camera viết lại; tách dòng nhận diện khuôn mặt; chi phí ghi 450.000 đồng (webcam); nhận xét bám tài liệu hãng | đã đối chiếu code; còn nghi ngờ |
| Đề xuất phương án và lựa chọn giải pháp | GỘP | 4.3 + 2.8 | Bảng lý do: YOLO11m; phương án thay thế chỉ so đặc tính, trừ n/s/m đã đo tốc độ | Giữ ý draft 4.3; chi phí dẫn `\WebcamCost`; RTSP ghi là hướng phát triển. Bảng 4.2: YOLOv8s → `\YoloModel`; thêm DeepSORT làm lựa chọn thứ hai; không dán số đo tốc độ (dẫn Q5 và mục 7.4). Một `\todo` về lý do chọn YOLO11m@960 | đã chuyển; còn nghi ngờ |
| Yêu cầu chức năng của hệ thống | GIỮ | 4.4 | Sửa #7 (nghiêm ngặt = chụp ảnh), #15 (bỏ chế độ demo) | Sửa #7, bỏ #15 như dự kiến; đối chiếu từng dòng với code và web nên sửa thêm #3, #4, #6, #8, #9, #11, #12, #13 (xem bảng dưới); "ba mức" → "hai mức"; #13, #14 Mức 3 → 2 | đã đối chiếu code; còn nghi ngờ |
| Yêu cầu kỹ thuật của hệ thống | GIỮ | 4.5 | Sửa NextJS; Python 3.12-3.14, máy demo 3.14 | Đã sửa như dự kiến; sửa thêm dòng Cấu hình, Lưu trữ; thêm dòng Máy xử lý; 4.5.2 thêm DeepSORT, tham chiếu yêu cầu bằng `\reqref` | đã đối chiếu code |
| Chỉ tiêu đánh giá Q1-Q5 | MỚI | (không có) | Excel mục E; Q5 = so n/s/m theo imgsz | _(điền)_ | chưa chuyển |

## Số liệu và tên gọi đã đổi

| Nội dung | Draft ghi | Bản LaTeX ghi | Nguồn |
|---|---|---|---|
| Dòng "Phát hiện AI" của 3 camera | "Không công bố" (cả ba), trái với đoạn văn 4.1 ngay trên | Tapo: chuyển động, người, phương tiện, xâm nhập, vượt vạch, can thiệp. EZVIZ: hình dáng người, tự theo dõi. Imou: người, thú cưng, âm thanh bất thường, tự theo dõi | Trang/datasheet hãng [8], [11], [13] |
| Nhận diện khuôn mặt (ba camera) | Gộp trong dòng "Phát hiện AI" | Tách thành dòng riêng "Nhận diện khuôn mặt, phân biệt người quen và người lạ": "Không nêu" | Datasheet ba hãng không đề cập |
| Phát hiện người của nhóm | YOLOv8s | `\YoloModel` (YOLO11m) | `detect.model` trong `config.default.yaml` |
| Độ phân giải, tốc độ của nhóm | 1280×720 (HD), 10-15 fps | Rapoo C260, 1280×720 (HD); luồng xem trên web tối đa 15 FPS | `\Webcam`, `\CamResolution`; `capture.stream_fps: 15`. Bỏ "10-15" vì chưa có số đo Q1 chuẩn (Chương 7) |
| Chi phí hệ thống của nhóm | 450.000 đồng (highlight vàng) | 450.000 đồng, ghi là giá webcam (laptop có sẵn) | Nhóm xác nhận 06/12 |
| Tapo C320WS, độ phân giải | 2560×1440 | 2560×1440, 15 FPS | Trang thông số Tapo [8] |
| Imou, đám mây | "Imou Protect" | "dịch vụ đám mây của hãng" | Datasheet [13] chỉ ghi Cloud Storage, không ghi tên gói |
| Nhận xét "Về dữ liệu" | Ba camera đều có đám mây riêng nên có thể phát sinh chi phí thuê bao | Thêm "nếu dùng dịch vụ này" | Đám mây của cả ba là tùy chọn; trang EZVIZ quảng cáo không phí thuê bao cho chức năng cơ bản |
| Nhận xét "Về phần cứng" | "ngoài ra còn có camera có thể xoay" | "riêng EZVIZ và Imou còn xoay được" | Tapo cố định |
| Câu kết mục 4.2 | "chưa được công bố công khai trên các sàn thương mại" | "tài liệu thông số của hãng không nêu" (cùng ý, bám nguồn) | Datasheet ba hãng |
| Tham chiếu bảng | "bảng 3.1" gõ tay (sai số chương) | `\tabref{tab:ch04-so-sanh-camera}` (Bảng 4.1) | Quy ước nhãn trong README |
| Cách viết độ phân giải | `\num{2560}` (tách nhóm nghìn thành "2.560") | Viết liền `2560\texttimes1440`; sửa `\CamResolution` trong `preamble/facts.tex` | Tránh đọc nhầm dấu chấm là dấu thập phân |
| Số "ba mức ưu tiên đã nêu ở mục 1.3" | ba mức | "hai mức" (Mức 1, Mức 2), tham chiếu `\secref{sec:ch01-muc-tieu}` | Kế hoạch GĐ3: Mức 3 chuyển sang hướng phát triển (Bước 2b). **Bước 2b phải viết mục tiêu đúng hai mức này** |
| Yêu cầu #3, theo dõi | "ByteTrack hoặc DeepSORT, chọn được trên web" | "chọn bằng cấu hình" | Web chỉ hiển thị tên thuật toán; chọn bằng `track.algorithm` trong `config.default.yaml` (`web/js/select.js` `TRACKER_NAME`; `DetectorUpdate` ở `app/server.py` chỉ có model, imgsz, conf) |
| Yêu cầu #4, trạng thái thứ ba | "đang xác minh (checking)" | "chưa rõ (`pending`)", thêm "liên tục quá \PendingSec giây thì xử lý như người lạ" | `app/rules.py` (`status` là known / stranger / pending); quyết định 28/11, `rules.pending_sec` = 6 (tạm) |
| Yêu cầu #6 | "Chế độ thường: cảnh báo khi ... vùng cấm hoặc ... 10 giây" | "Ở mọi chế độ, cảnh báo khi ...; người quen không bao giờ bị cảnh báo" | Quyết định nhóm 04/12: báo động chỉ còn vùng cấm và ở lại quá T, ở mọi chế độ (`docs/brain/quyet-dinh/che-do-nghiem-ngat-chi-chup-anh.md`) |
| Yêu cầu #7 | "Chế độ nghiêm ngặt: cảnh báo ngay khi người lạ xuất hiện bất kỳ đâu" | Công tắc tay, nhớ qua khởi động; khi bật thì chụp ảnh người lạ (sự kiện `capture`), không phát âm, không phải lý do cảnh báo | Như trên; `app/rules.py` (`Capture`), `rules_store.py` |
| Yêu cầu #8, cooldown | "thời gian chờ 30 giây giữa hai cảnh báo của cùng một camera" | Cooldown chỉ áp cho **âm thanh**; mọi vi phạm vẫn có ảnh và log | `app/alerting.py`; Excel mục D: "Cooldown không làm mất vi phạm" |
| Yêu cầu #9, các loại log | known, stranger, intruder, down | thêm `capture` | `EVENT_TYPES` ở `app/events.py` |
| Yêu cầu #11, bộ lọc log | "lọc theo loại, theo camera và trạng thái chưa check" | "lọc theo Cần kiểm tra hoặc Tất cả" | `web/js/ui/events.js`: chỉ hai nút lọc. API `/api/events` có lọc `camera`, `type`, `needs_check` nhưng web chưa dùng |
| Yêu cầu #12, banner | "nhãn chữ LỖI hoặc CẢNH BÁO" | giữ, thêm ví dụ (mất kết nối, AI hạ cấp vì hết bộ nhớ GPU) | `web/js/ui/banners.js` (`KIND`), `collect_warnings` |
| Yêu cầu #13, tham số chỉnh trên web | "kích thước ảnh đầu vào, độ tin cậy, thuật toán theo dõi, ngưỡng nhận mặt ... áp dụng tức thì hay phải nạp lại" | model, kích thước ảnh, ngưỡng tin cậy; tham số luật (T, cooldown, chờ "chưa rõ", khung giờ tự bật); ghi chú "có hiệu lực ngay, có được lưu hay không" | `DetectorUpdate`, `RulesUpdate` ở `app/server.py`. **Thuật toán theo dõi và ngưỡng nhận mặt không chỉnh được trên web**. Ghi chú trên web (`ui/detector.js`, `ui/rules.js`) nói về "có hiệu lực ngay, có được lưu", không có "phải nạp lại" |
| Yêu cầu #13, #14, cột Mức | 3 | 2 | Xem dòng "ba mức" ở trên |
| Yêu cầu #15 | Chế độ demo | bỏ | Không có trong sản phẩm (`docs/brain/quyet-dinh/`, ra soát GĐ2) |
| 4.5.1, Python | "Python 3.12 trên mọi máy của nhóm" | `\PythonRange` (máy demo `\PythonDemo`) | `check_env.py`: 3.12 ≤ Python ≤ 3.14; xác nhận 06/12 |
| 4.5.1, Cấu hình | "giá trị chỉnh trên web lưu trong SQLite và phủ lên mặc định" | "có hiệu lực ngay nhưng không được lưu; hai công tắc của luật được nhớ" | Chỉ có một bảng `events` trong SQLite; web ghi "Không được lưu: tắt máy chủ là về lại config"; hai công tắc lưu ở `data/rules_state.json` |
| 4.5.1, Lưu trữ | "giữ 30 ngày" | ảnh xóa sau 30 ngày, dòng sự kiện vẫn giữ | `events.keep_image_days` trong `config.default.yaml` |
| 4.5.1, Giao diện | "HTML, Javascript thuần, NextjS" | "HTML, CSS và JavaScript thuần, không bước biên dịch, không thư viện ngoài; FastAPI phục vụ" | `docs/brain/thanh-phan/web.md` |
| 4.5.1, dòng mới "Máy xử lý" | (không có) | Laptop Windows; nên có GPU NVIDIA (CUDA), không có thì tự chạy CPU | `detect.device: auto` (`app/detector.py`); README sản phẩm (máy demo Windows, Quadro T2000) |
| 4.5.2, theo dõi | "ByteTrack [5] mặc định" | thêm DeepSORT là lựa chọn thứ hai, chọn bằng `track.algorithm` | `app/tracker.py` |
| 4.5.2, mô hình phát hiện | "YOLO [17]" | `\YoloModel` | `detect.model`; [17] vẫn ghi YOLOv8 (xem bib) |
| 2.8, bảng lý do, ô phát hiện | YOLOv8s ("nhanh gần bằng SSD nhưng chính xác hơn") | `\YoloModel`, nêu mặc định 960 và đổi được trên web; thêm phương án thay thế "các cỡ YOLO nhỏ hơn (n, s)" | `config.default.yaml`; lý do chọn chưa ghi, xem `\todo` |
| 2.8, câu kết | "cân bằng được yêu cầu thời gian thực" | "kỳ vọng cân bằng ...; mức đáp ứng kiểm tra theo Q1, Q3, Q5" | Q1 ở YOLO11m@960 chỉ sát ngưỡng 10 FPS (`docs/notes/S10.md`: trung vị 11,8, p5 7,8) nên không khẳng định |

## Hình, bảng thay mới hoặc thêm

| Hình/bảng | Thay đổi | Nguồn |
|---|---|---|
| Hình ba camera (nhãn dự kiến `fig:ch04-ba-camera`; draft Hình 4.1–4.3) | Nhóm quyết định bỏ hình (06/12), không đưa vào báo cáo. Ảnh trong draft là ảnh nhà bán lẻ: ảnh Tapo có logo APSHOP; ảnh Imou ghi "IPC-A52P (RANGER 2)", không phải bản Pro; ảnh EZVIZ có logo hãng nhưng chưa rõ lấy từ trang nào. Cần ảnh từ trang hãng (ghi đúng nguồn) hoặc bỏ hình | Ba ảnh trong draft; `figure-plan.md` |
| Bảng lý do chọn công nghệ (`tab:ch04-ly-do-cong-nghe`, draft "Bảng 1" ở 2.8) | Dựng bằng `longtable`; thêm cột trích dẫn; thêm DeepSORT; bỏ số tay | Draft 2.8 |
| Bảng yêu cầu chức năng (`tab:ch04-yeu-cau-chuc-nang`) | `longtable`, STT tự đánh bằng `\reqcn{req:ch04-cn-...}` (macro mới trong `preamble/macros.tex`, `scripts/check_refs.py` hiểu tiền tố `req:`) | Draft 4.4 |
| Bảng phần cứng, phần mềm (`tab:ch04-yeu-cau-phan-cung-mem`) | Bảng thường, thêm dòng "Máy xử lý" | Draft 4.5.1 |
| Bảng so sánh (`tab:ch04-so-sanh-camera`, draft "bảng 3.1") | Dựng bằng `longtable`, tự đánh số Bảng 4.1, lặp tiêu đề khi qua trang; thêm một dòng (nhận diện khuôn mặt) | Draft 4.2 |

## Việc còn nghi ngờ hoặc chờ số liệu

- **Giá**: nhóm chọn lấy giá cao nhất có nguồn. Tapo 890.000 và EZVIZ 920.000 giữ theo ghi chép 15/11. Imou Pro đổi 670.000 → 720.000 đồng (giá hãng ở Điện máy Chợ Lớn, 06/12/2026, bib `dmcl-imou-a52p-pro`); 670.000 có thể là giá mẫu IPC-A52P không Pro. CellphoneS hiện niêm yết Imou Pro 640.000 (gạch giá cũ 890.000).
- **Chi phí 450.000 đồng**: nhóm xác nhận là giá webcam; hệ thống chỉ gồm laptop có sẵn và webcam. Không dẫn trang bán Rapoo C260 ([23], [24]).
- Nguồn đã mở lại ngày 06/12: [8] (đổi sang URL trang thông số đã mở được), [10], [11], [13]. Chưa mở lại: [9] (chỉ thấy tiêu đề trang), [12], [14], [15] (trang bán lẻ, chủ yếu để dẫn giá). Đã cập nhật ngày truy cập của [8], [11], [13] thành 06/12/2026.
- Một số nhà bán lẻ ghi thẻ nhớ tối đa 256 GB cho Tapo và Imou; báo cáo theo hãng (512 GB).
- **Chuyển sang Bước 1b:** draft yêu cầu #3 ghi ByteTrack/DeepSORT "chọn được trên web", nhưng code chỉ chọn bằng cấu hình `track.algorithm` (không thấy trong web). Cột "Hệ thống của nhóm" ở Bảng 4.1 đã ghi "chọn bằng cấu hình".
- **Bước 1b, chờ nhóm:**
  1. Lý do chọn \YoloModel ở 960 làm mặc định (04/12): chưa có trong CHANGELOG hay quyết định, nên Bảng 4.2 để `\todo` thay vì tự bịa lý do. Giả thuyết "yolov8 báo thừa người" trong `S10.md` còn chưa kiểm, chưa dùng.
  2. Mức của yêu cầu #13, #14 (3 → 2) và việc chỉ còn hai mức: cần khớp với Bước 2b.
  3. Web chưa lọc log theo loại, camera (báo cáo ghi đúng như web).
  4. Số đo tốc độ n/s/m (`bench_repeat_20261127`) chưa nằm trong `data/measurements/`; Bước 6c cần chép CSV vào và ghi `MANIFEST.md`. Hai dòng YOLO11m trong lượt đo này bị cờ "dao động" (`S2.md`).
  5. Tài liệu [17] (`jocher-2024-yolo11` từ 06/12, đã thay YOLO11) vẫn ghi YOLOv8 ver. 8.0.0 trong khi sản phẩm dùng YOLO11m; để Bước 3a/5b như đã ghi ở `gd3-buoc0.md`.
  6. Đã bỏ 6 khóa khỏi khối `\nocite` tạm trong `main.tex` (redmon-2016-yolo, jocher-2023-ultralytics, zhang-2022-bytetrack, wojke-2017-deepsort, deng-2019-arcface, deepinsight-insightface-zoo) vì đã có `\cite`. Còn 6 khóa.
- **Bước 1c, nửa đầu (06/12):** `chi-tieu-danh-gia.tex` có bảng `tab:ch04-chi-tieu` (Q1–Q3) và ba tiểu mục; nhãn `req:ch04-q1..q3`, macro `\reqq`, `\qref`, `\Qref`. Mục tiêu lấy từ macro `\QOneTarget`... trong `facts.tex` (nguồn Excel mục E). Q1 ghi hai điều kiện đo (chuẩn, bình thường). Q2 ghi hai giới hạn cách đo (chưa gồm trễ camera→AI với luật vùng cấm, chưa gồm trễ loa; nguồn `docs/brain/thanh-phan/alerting.md`). Q3: `\todo` đơn vị đếm. Nhóm đã đồng ý đổi Mức #13, #14 sang 2; lọc log theo loại/camera trên web để sau khi xong dashboard.
- **Bước 1c, nửa sau (06/12):** thêm Q4 (ba trạng thái đạt/không đạt/chưa đủ dữ liệu; chỉ đếm báo động bấm "Giả"; ảnh chụp không tính, nguồn `do-luong.md`) và Q5 (đổi từ "model gốc so với fine-tune" thành "so n/s/m theo imgsz"; độ chính xác chờ clip có nhãn, nguồn `evaluate.py`). Bước 1 xong. **Còn việc cho Excel của nhóm:** sửa định nghĩa Q5 trong sheet "Phạm vi và quy tắc" cho khớp.
- **Bước 1c, rà lại (06/12):** Q1 ghi lấy trung vị FPS và trần 15 FPS của webcam; Q2 ghi tiêu chí của công cụ (p95 ≤ mục tiêu, dưới 10 lần đo là chưa đủ dữ liệu) và nói rõ mức chấp nhận ≤ 5 s chỉ là ngưỡng của nhóm; Q4 ghi rõ quy tắc ba trạng thái và cửa sổ trượt 30 phút (theo `app/quality.py`). Tên mục 7.6 đổi `Q1-Q5` → `Q1--Q5` cho khớp mục 4.6.
