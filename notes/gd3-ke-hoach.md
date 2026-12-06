# Kế hoạch Giai đoạn 3: chuyển nội dung từ draft sang LaTeX

Nhóm duyệt ngày 06/12/2026. Hạn nộp báo cáo: 20/12/2026.
File này là nguồn duy nhất cho "đang làm tới đâu" của Giai đoạn 3. Xong bước nào thì tick ở đây, cập nhật `migration-tracker.md` và file chương trong `thay-doi-so-voi-draft/`.

## 1. Quy ước chung

**Hình thức (lề, số chương, bìa, bảng, hình) chạy song song, xem `hinh-thuc-ke-hoach.md`; cuối mỗi bước làm thêm "thẻ hình thức" ở mục F2 của file đó.**

**Mỗi mục làm theo năm việc:**
1. Đọc mục trong draft; đối chiếu từng số liệu, tên tệp, tham số với code hoặc file đo (`camera-ai-v2`).
2. Viết `.tex`. Mục GIỮ: sửa tối thiểu, giữ giọng văn draft. Mục VIẾT LẠI (đỏ trong docx): viết mới theo văn phong draft.
3. Điền file chương trong `thay-doi-so-voi-draft/` (cột "Đã đổi thực tế", số liệu cũ → mới kèm nguồn) và cập nhật tracker.
4. Ghi gợi ý hình, bảng, đồ thị vào `figure-plan.md` (Giai đoạn 4 chạy song song).
5. `make check` và build bản nháp.

**Mỗi bước kết thúc bằng:** một zip, kèm đoạn ngắn "đã đổi gì" và "chỗ chưa chắc" để nhóm duyệt. Nhóm có thể bảo gộp các bước nhỏ vào một zip.

**Nguyên tắc:**
- Báo cáo không nêu số phiên bản sản phẩm; chỉ dùng ngày tháng.
- Số liệu truy được về file trong `data/measurements/` hoặc commit của sản phẩm; chưa có số thì dùng `\tbd{}` hoặc `\placeholder{}`, không đoán.
- Giá trị dùng nhiều nơi lấy từ macro trong `preamble/facts.tex`.
- Nhóm cho phép cắt bớt chữ khi cần (nhất là Chương 2): mỗi lần cắt ghi vào file chương trong `thay-doi-so-voi-draft/`, mục "Nội dung bị bỏ hẳn và lý do".
- Gặp chỗ nghi ngờ thì ghi `còn nghi ngờ` trong tracker, không tự quyết.

**Độ lớn:** nhỏ (≤ 1 mục ngắn) · vừa (vài mục, ít phải viết lại) · lớn (nhiều viết lại hoặc cần đọc code kỹ). Bước nào lớn hoặc khó đã được chia nhỏ.

## 2. Các bước

### Bước 0. Chuẩn bị (nhỏ)
- [x] Nhập tài liệu [1]–[24] vào `bib/references.bib`, bật `\citationstrue`. Đánh dấu [7], [20], [23], [24] (không được trích hoặc hết căn cứ). Chưa kiểm chứng nguồn (để Giai đoạn 5).
- [x] Rà `frontmatter/abbreviations.tex`.
- Xong khi: build có danh mục tài liệu tham khảo. **Đã xong 06/12/2026** (build ra 20 mục; chi tiết ở `gd3-buoc0.md`).

### Bước 1. Chương 4: Khảo sát và yêu cầu (làm đầu tiên, các chương sau tham chiếu về đây)
- [x] **1a** (lớn vì phải tra nguồn): khảo sát 3 camera và bảng so sánh. Kiểm lại thông số và giá (15/11/2026) với nguồn [8]–[15]; sửa cột "Hệ thống của nhóm" (YOLO11m; chi phí 450.000 đồng đang chờ nhóm chốt). **Xong 06/12/2026**: thông số khớp trang hãng; nhóm đã chốt: chi phí 450.000 đồng là webcam, Imou lấy 720.000, bỏ hình ba camera, không dẫn trang bán Rapoo (chi tiết ở `thay-doi-so-voi-draft/04-khao-sat-yeu-cau.md`).
- [x] **1b** (vừa): đề xuất phương án (gộp 4.3 + 2.8, bảng lý do chọn công nghệ); yêu cầu chức năng (sửa #7, #15); yêu cầu kỹ thuật (bỏ NextJS; Python 3.12–3.14, máy demo 3.14). **Xong 06/12/2026**: bảng lý do chọn công nghệ (Bảng 4.2); 14 yêu cầu chức năng có nhãn `req:ch04-cn-...` (bỏ #15, sửa #3, #4, #6, #7, #8, #9, #11, #12, #13; #13 và #14 chuyển Mức 3 → 2); yêu cầu kỹ thuật sửa NextJS, Python, dòng Cấu hình (web không lưu vào SQLite). Còn chờ nhóm: lý do chọn YOLO11m ở 960 (`\todo` trong Bảng 4.2) và xác nhận đổi Mức (chi tiết ở `thay-doi-so-voi-draft/04-khao-sat-yeu-cau.md`).
- [x] **1c** (nhỏ; **xong 06/12/2026**: bảng chỉ tiêu và Q1–Q5 có nhãn `req:ch04-q1..q5`): mục chỉ tiêu Q1–Q5 mới (Q5 = so n/s/m theo imgsz), có `\label` cho từng chỉ tiêu.
- Xong khi: Q1–Q5 và các yêu cầu có nhãn; bảng tự đánh số.

### Bước 2. Chương 1: Tổng quan (trừ mục "Bố cục")
- [x] **2a** (nhỏ; **xong 06/12/2026**): đặt vấn đề; lý do chọn đề tài (kiểm lại nguồn [1]–[3]: số liệu, ngày; bỏ chữ "huấn luyện").
- [x] **2b** (vừa; **xong 06/12/2026**: hai mức, Mức 1 gắn Q1/Q2/Q5, Mức 2 gắn Q3/Q4; Bảng 1.1 phạm vi, Bảng 1.2 khái niệm): mục tiêu viết lại bám Q1–Q5 (bỏ "3 tiếng", "theo khung giờ", "khoảng 3 ngày"; Mức 3 chuyển sang hướng phát triển); phạm vi và khái niệm (mục mới).
- Xong khi: không còn "3 tiếng" hay Mức 3 trong chương.

### Bước 3. Chương 2: Cơ sở lý thuyết
- [x] **3a** (vừa; **xong 06/12/2026**): YOLO (dẫn YOLO11 thay YOLOv8); ByteTrack; hình IoU và ghép hai vòng; thuật toán ghép hai vòng.
- [x] **3b** (vừa; **xong 06/12/2026**): nhận diện khuôn mặt; vùng cấm và Ray-Casting (bỏ 2.4.3); hình nhận mặt và ray-casting.
- [x] **3c** (vừa; **xong 06/12/2026**): lưu trữ và truyền dữ liệu (gộp SQLite, FastAPI, MJPEG; bỏ WebSocket); các đại lượng đánh giá; Tóm tắt chương; Bảng 2.1 chuỗi xử lý.
- Xong khi: công thức có `\label{eq:...}`; chương chỉ nói "là gì", không có tham số của nhóm.

### Bước 4. Chương 5: Thiết kế (viết lại nhiều, chia bốn)
- [ ] **4a** (lớn): kiến trúc tổng thể; vẽ lại sơ đồ bằng TikZ từ `docs/brain/luong-chay.md`; bảng thành phần theo 22 module hiện tại.
- [ ] **4b** (vừa): vòng xử lý mỗi khung hình; xác định người quen và người lạ.
- [ ] **4c** (lớn): luật cảnh báo (chỉ còn vùng cấm + ở lại quá T; nghiêm ngặt = chụp ảnh; "chưa rõ" quá 6 s) kèm lưu đồ; cảnh báo, ghi sự kiện và xử lý lỗi.
- [ ] **4d** (vừa): giao diện website (bỏ preset; thêm nút Chế độ nghiêm ngặt, thẻ Người quen); ghi chỗ cần ảnh chụp web thật.
- Xong khi: sơ đồ kiến trúc và lưu đồ luật có trong bản build; không còn WebSocket hay preset.

### Bước 5. Chương 6: Triển khai (viết lại toàn bộ từ code mới, chia sáu)
- [ ] **5a** (vừa): môi trường và công cụ (bảng thư viện lấy từ `constraints.txt`); module camera.
- [ ] **5b** (vừa): module YOLO; module theo dõi (`lost_s` 1,5; `match_thresh` 0,6; `new_thresh` 0,5).
- [ ] **5c** (lớn): module nhận diện khuôn mặt (`faces.py`, `naming.py`, `known.py`; `recheck_s` 3; ngưỡng 0,45).
- [ ] **5d** (lớn): module luật; module cảnh báo và lưu trữ (một bảng `events` 19 cột; metrics CSV 15 cột).
- [ ] **5e** (vừa): máy chủ API và giao diện web; công cụ đo và giám sát (chỉ backend; dashboard chưa có giao diện).
- [ ] **5f** (vừa): tích hợp và kiểm thử tự động (số test để `\tbd{}` đến khi chạy lại trên máy demo); **Phụ lục A (tham số), Phụ lục B (API)**.
- Xong khi: tên tệp, tham số khớp code; mỗi bảng tham số lấy từ `config.default.yaml`.

### Bước 6. Chương 7: phần không cần số đo mới
- [ ] **6a** (nhỏ): mục tiêu và môi trường kiểm thử (Rapoo C260, Python 3.14); các trường hợp kiểm thử (dòng "Vắng nhà" → chế độ nghiêm ngặt; thêm kịch bản kế thừa ID).
- [ ] **6b** (vừa): kết quả từng chức năng (sửa 21,8 ms = YOLOv8s @ 640; ngưỡng 0,45; thêm dòng "Kiểm thử sau sửa"); các lỗi phát hiện qua kịch bản.
- [ ] **6c** (vừa): mở rộng `scripts/gen_tables.py` để sinh bảng từ CSV (các lần chạy Q1, tốc độ n/s/m cho Q5, quét ngưỡng nhận mặt); mục hạn chế về kiểm chứng.
- Xong khi: các bảng số liệu sinh bằng script, không dán tay; `data/measurements/MANIFEST.md` có nguồn.

### Bước 7. Sau khi có clip và số đo (12–15/12)
- [ ] **7a** (vừa): hiệu năng, Q1 (hai điều kiện: chuẩn và bình thường) và Q5.
- [ ] **7b** (vừa): độ chính xác và cảnh báo (Q2, Q3, Q4); tổng hợp theo chỉ tiêu Q1–Q5.
- [ ] **7c** (vừa): Chương 3 (ảnh người quen, video và kịch bản, số đo vận hành, quyền riêng tư).
- [ ] **7d** (vừa): Chương 8 (ưu nhược điểm bám số đo thật, kết luận, hướng phát triển từ `IDEAS.md`); Phụ lục C; mục "Bố cục"; rà từ viết tắt.
- Xong khi: không còn `\placeholder`; `make final` chạy được hoặc chỉ còn thiếu việc của Giai đoạn 5.

## 3. Lịch (đến hạn 20/12)

| Ngày | Bước |
|---|---|
| 06–07/12 | 0, 1a–1c |
| 08–09/12 | 2a–2b, 3a–3c |
| 09–11/12 | 4a–4d |
| 10–13/12 | 5a–5f, 6a–6c |
| 12–15/12 | Nhóm quay clip và đo; 7a–7d |
| 15–18/12 | Giai đoạn 5 (rà số liệu, hình, định dạng, trích dẫn) |
| 19–20/12 | Đệm; nộp |

Nếu trễ: gộp các bước nhỏ vào một zip; cắt trước so độ chính xác n/s/m và so ByteTrack với DeepSORT. Không cắt bảng Q1–Q4 và mục hạn chế về kiểm chứng.

## 4. Câu hỏi cần nhóm trả lời trong lúc làm
- Chi phí hệ thống "450.000 đồng" (Bước 1a).
- MSSV còn thiếu, nhiệm vụ và vai trò từng thành viên (`frontmatter/members.tex`).
- Bảng clip kiểm thử: mã kịch bản, người quay, người đồng ý (Bước 7c).
