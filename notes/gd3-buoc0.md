# Giai đoạn 3, Bước 0: Chuẩn bị (tài liệu tham khảo, từ viết tắt)

Ngày làm: 06/12/2026. Trạng thái: **xong** (đã build thử trên repo đầy đủ, danh mục in đủ 20 mục).

## 1. Tài liệu tham khảo

- Nhập đủ 24 mục [1]–[24] của draft vào `bib/references.bib`. Khóa dạng `tacgia-nam-tukhoa`. Mỗi mục có chú thích `draft [n]` để đối chiếu số cũ.
- Chưa mở lại bản gốc để đối chiếu từng trường (tác giả, trang, năm). Việc đó làm ở **Giai đoạn 5**. Riêng ba bài báo đã tách ngày đăng sang trường `note` để khỏi in trùng năm.
- `main.tex`: bật danh mục bằng `scripts/apply_buoc0_main.py` (đổi sang `\citationstrue`, bỏ nhánh `\else` theo chú thích sẵn trong file). Vì các chương chưa có `\cite` nên BibTeX sẽ báo lỗi, script thêm khối `\nocite{...}` **tạm** (20 khóa theo thứ tự draft). Mỗi chương khi chuyển xong có `\cite` thật thì bỏ khóa tương ứng; hết Giai đoạn 3 thì xóa cả khối tạm.
- Thử trên dự án mô phỏng (natbib + unsrtnat): BibTeX chạy không lỗi, in đúng 20 mục. 11 cảnh báo `empty year` đều ở trang web không ghi năm (hãng, nhà bán lẻ, GitHub), bình thường, không sửa.

### Bốn mục đánh dấu riêng

| Draft | Khóa | Tình trạng | Việc tiếp theo |
|---|---|---|---|
| [7] Sultani 2018 | `sultani-2018-anomaly` | Draft không dẫn ở đâu | Giữ trong bib; xóa ở GĐ5 nếu không chương nào cần |
| [20] RFC 6455 | `fette-2011-rfc6455` | Draft dẫn ở câu nói WebSocket; sản phẩm nay truyền video bằng MJPEG qua HTTP (kết luận GĐ2) | Chỉ trích nếu mục "Máy chủ web" mới còn nhắc WebSocket; ngược lại bỏ |
| [23] HACOM Rapoo C260 | `hacom-rapoo-c260` | Draft không dẫn | Quyết ở Bước 1a; webcam nhóm tự mua 450.000 đồng nên có thể không cần dẫn |
| [24] GearVN Rapoo C260 | `gearvn-rapoo-c260` | Như trên | Như trên |

Hai mục cần xem lại về nội dung: [17] ghi Ultralytics YOLOv8 ver. 8.0.0 trong khi sản phẩm dùng YOLO11m (xem Bước 4a/5b); [10], [12], [14] là giá bán lẻ ghi ngày 15/11, dễ lệch (kiểm ở Bước 1a).

## 2. Danh mục từ viết tắt

- `frontmatter/abbreviations.tex` từ 7 mục lên 34 mục, theo các từ viết tắt thật sự xuất hiện trong phần thân draft (không tính mục lục).
- Thêm: CNN, COCO, CSV, CUDA, DeepSORT, FN, FP, HTTP, ID, JPEG, LAN, MJPEG, NMS, ONNX, ONVIF, RAM, REST, RTSP, SORT, SQL, SSD, TP, USB, UVC, VRAM, WAL, YAML.
- Không đưa vào: tên riêng (ByteTrack, FastAPI, InsightFace, ArcFace, SQLite, OpenCV), mã sản phẩm (C320WS, IPC-A52), đơn vị, tên lớp/hàm trong code.
- Đã bỏ dòng `\placeholder` ở cuối. Chương 5–6 được viết lại hoàn toàn nên một số từ (WAL, ONNX, REST, UVC) có thể rớt; **rà lại ở Bước 7d**.

## 3. Từ draft nhưng chưa xử lý (ghi để các bước sau)

- Draft dùng "Q1–Q6" ở vài chỗ; theo GĐ2 chỉ còn Q1–Q5.
- Chữ "YOLOv8s" trong draft (sản phẩm đang dùng YOLO11m @ 960): sửa khi chuyển Chương 2 và 6, ghi vào file chương tương ứng trong `thay-doi-so-voi-draft/`.

## 4. File thay đổi

- `bib/references.bib` (mới nội dung)
- `frontmatter/abbreviations.tex` (thay)
- `scripts/apply_buoc0_main.py` (mới; chạy một lần, có thể xóa sau)
- `main.tex` (do script sửa)
- `notes/gd3-buoc0.md` (file này)

## 5. Lỗi build trên TeX Live 2026 và cách sửa

- Triệu chứng (máy nhóm, TeX Live 2026, LaTeX 2026-06): `Missing \endcsname inserted` ngay ở `\tableofcontents`.
- Nghi ngờ chính: `\MakeUppercase` đặt cuối `\cfttoctitlefont`/`\cftlottitlefont`/`\cftloftitlefont` (tocloft) không còn hợp với LaTeX mới. **Chưa dựng lại được lỗi** (bản TeX của mình cũ hơn), nên bản sửa chưa xác nhận trên máy nhóm.
- Cách sửa: bỏ `\MakeUppercase` ở `preamble/headings.tex`; viết hoa sẵn `\contentsname`, `\listfigurename`, `\listtablename` ở `preamble/layout.tex`. Trên TeX Live 2023 bản build vẫn ra "MỤC LỤC", "DANH MỤC HÌNH", "DANH MỤC BẢNG" như cũ.
- Nếu máy nhóm vẫn lỗi cùng chỗ: gửi file `main.log` (phần quanh dòng lỗi).

## 6. Chạy trên Windows (không có `make`)

- `make check` chỉ chạy `python3 scripts/check_refs.py`; trên Windows dùng `python scripts/check_refs.py`.
- Build: `latexmk -outdir=build main.tex`, hoặc nút build trong VS Code (LaTeX Workshop). Không dùng `-pdf` (làm latexmk chạy pdflatex, không dùng được fontspec).
- Có thể xóa file sinh ra ở thư mục gốc: `main.aux`, `main.fls`, `main.log`, `main.out`, `main.xdv`, `main.tex.aux`, `main.tex.fdb_latexmk`.
