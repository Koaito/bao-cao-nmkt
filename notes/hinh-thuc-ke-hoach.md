# Kế hoạch hình thức (chạy song song với Giai đoạn 3)

Lập ngày 06/12/2026 sau khi so với bài Đại số tuyến tính (ĐSTT) cùng khoa. Hạn nộp: 20/12/2026.
File này là nguồn duy nhất cho "đã làm tới đâu" về **hình thức**. Xong việc nào thì tick ở đây. Tiến độ **nội dung** vẫn theo `gd3-ke-hoach.md`.

## 1. Nguyên tắc
1. Thay đổi toàn cục làm trước, một lần, vì nó đổi ngắt trang và độ rộng bảng của mọi chương.
2. Chỉ sửa trong `preamble/`. File chương chỉ đụng vào khi bắt buộc (độ rộng cột bảng, dòng tiêu đề bảng).
3. Commit hình thức tách khỏi commit nội dung: "Định dạng F1…" khác "GĐ3 Bước X…".
4. Chưa tinh chỉnh ngắt trang bằng tay cho đến F4. Máy dựng thử không có Times New Roman (dùng TeX Gyre Termes), nên ngắt dòng khác máy nhóm; kiểm trang cuối cùng làm trên máy có Times New Roman hoặc Overleaf.
5. Mọi thay đổi lề hoặc cỡ chữ phải chạy lại kiểm tra overfull (xem F1, công cụ kiểm tra).

## 2. Quyết định đã chốt (06/12, theo phong cách bài Vật lí 1)

| Hạng mục | Quyết định |
|---|---|
| Số chương | Ả Rập: "CHƯƠNG 1: …". Phụ lục là A, B, C. Trong mục lục tên chương in hoa (tiêu đề ngắn trong `\chapter[...]{...}`) |
| Giãn dòng, đoạn | Giãn dòng 1,3; thụt đầu dòng 1 cm; cách đoạn 4 pt; không ngắt từ bằng gạch nối |
| Lề | 3 / 2 / 2 / 2 cm (trái / phải / trên / dưới); vùng chữ 16 cm |
| Đầu/chân trang | Không đầu trang. Số trang ở chân trang, góc phải |
| Bìa | Khung viền đôi xanh BK, chữ xanh, logo 3 cm. Không có danh sách sinh viên, không có bảng chấm điểm |
| Danh sách thành viên | Trang riêng sau bìa, bảng kẻ ô như Vật lí 1: STT, Họ và tên, MSSV, Nhiệm vụ (vai trò ghi trong ô nhiệm vụ) |
| Bảng khác | `booktabs` thuần (như bảng ký hiệu Vật lí 1): không kẻ dọc, không nền màu, tiêu đề đậm; cột ký hiệu/đơn vị/số căn giữa; chữ `\small` |
| Chú thích | Nhãn đậm, phần mô tả nghiêng. Bảng: chú thích ở trên; hình: ở dưới |
| Mục lục | `tocdepth=2` (tới 1.2.1), đơn cách; chương in đậm, dấu chấm dẫn đậm; có các dòng MỤC LỤC, DANH SÁCH HÌNH ẢNH, DANH SÁCH BẢNG BIỂU, DANH MỤC TỪ VIẾT TẮT |
| Tên trang | MỤC LỤC; DANH SÁCH HÌNH ẢNH; DANH SÁCH BẢNG BIỂU (hai danh sách đi liền nhau); TÀI LIỆU THAM KHẢO |
| Danh sách | Gạch "–" và nhãn "(1)", "(2)" |
| Không làm | Lời cảm ơn, Tóm tắt, bảng chấm điểm trên bìa (bài này không yêu cầu) |

## 3. Các giai đoạn

### F1. Nền hình thức (zip riêng, trước Bước 3a)

**F1a: đã xong 06/12/2026**
- [x] Số chương Ả Rập (`layout.tex` `\thechapter`; `headings.tex` độ rộng ô số chương lấy max của "CHƯƠNG 8:" và "PHỤ LỤC C:").
- [x] Lề trái 3,5 cm; chỉnh độ rộng cột các bảng bị tràn: `pham-vi-khai-niem.tex` (2 bảng), `so-sanh-giai-phap.tex`, `de-xuat-phuong-an.tex`, `chi-tieu-danh-gia.tex`, `frontmatter/members.tex`. Thêm `\emergencystretch=3em` cho các chuỗi không ngắt được (như `2304×1296`).
- [x] Bỏ đầu trang, số trang góc phải (kể cả trang chương và phần đầu).
- [x] Mục lục `tocdepth=1`: mục lục từ khoảng 4 xuống 2 trang.
- [x] Bìa: khung viền đôi xanh BK, tên trường màu xanh, logo 3 cm, đường kẻ, tiêu đề cân 3 dòng; ngày "TP. Hồ Chí Minh, tháng 12 năm 2026" (macro `\ReportMonth`, `\ReportYear`); màu `bkblue`, `bklight` khai báo trong `layout.tex`.
- Kết quả đo: 41 trang; 0 overfull (trước khi đổi lề là 0, ngay sau khi đổi lề là 28, đã xử lý hết); `make check` không lỗi.

**F1b: đã xong 06/12/2026** (các mục về bìa, nền xám bảng đã được F1c thay thế)
- [x] Danh sách sinh viên (STT, họ tên, MSSV) đưa lên bìa. Dữ liệu thành viên nằm một chỗ: `\MembersData` trong `preamble/facts.tex`; bìa và trang Phân công nhiệm vụ (`frontmatter/members.tex`, nay chỉ còn STT, họ tên, nhiệm vụ, vai trò) cùng đọc từ đó.
- [x] Trang nhận xét: có tiêu đề, dòng kẻ chấm, ô điểm (bằng số, bằng chữ), ngày và chỗ ký. Tên "giám khảo" hay "giảng viên" vẫn chờ nhóm chốt.
- [x] Hàng tiêu đề bảng nền xám (`bklight`): gắn vào `\toprule` trong `floats.tex`, nên chương không phải sửa gì, áp được cho cả `longtable`.
- [x] `preamble/envs.tex` (mới): `dinhnghia`, `vidu`, `nhanxet`, `quyetdinh`, `thuattoan` (đánh số theo chương), `cacbuoc` (các "Bước n." trong thuật toán), `khoima` và `\khoimafile` (khối mã có số dòng), `\codecap` (chú thích mã, đặt trên); macro tham chiếu `\dnref \vdref \nxref \qdref \ttref \codref`. Nhãn dùng tiền tố `dn: vd: nx: qd: tt: cod:`. Chưa chương nào dùng.
- [x] Hạ tầng hình: kiểu TikZ `bk module / store / ext / decision / term / flow / flow dash / lbl` trong `tikz.tex`; `\shot[độ rộng]{tệp}` (ảnh chụp có viền mảnh) và `\figsrc{...}` (dòng "Nguồn:") trong `floats.tex`; quy ước hình con ghi ngay trong `floats.tex`.
- [x] `scripts/check_layout.py` đọc `build/main.log` (overfull, hình quá lớn, tham chiếu/trích dẫn chưa định nghĩa, ký tự thiếu font, nhãn trùng), gắn vào `make check`. `check_refs.py` nhận thêm các tiền tố nhãn và macro tham chiếu mới, và đếm cả `\tbd` trong `facts.tex`.
- [x] Gạch đầu dòng "–" như ĐSTT (`layout.tex`).
- [x] Dọn file build cũ ở thư mục gốc (đều đã bị `.gitignore` chặn, chỉ là rác cục bộ); thêm `missfont.log` vào `.gitignore`.
- Kết quả đo: 41 trang, 0 overfull; `make check` không lỗi. Đã thử các môi trường mới, TikZ, khối mã và công thức trên một bản sao có chương thử (không đưa vào repo): build sạch, 0 overfull.
- Nhóm cần duyệt (ảnh các trang bìa, mục lục, một chương, một bảng): bìa có danh sách sinh viên, lề 3,5 cm.

**F1c: đã xong 06/12/2026** (đổi sang phong cách Vật lí 1, thay một số quyết định của F1a/F1b)
- [x] Bỏ danh sách sinh viên khỏi bìa. Trang "Danh sách thành viên" kiểu Vật lí 1; `\member` còn 3 tham số (họ tên, MSSV, nhiệm vụ).
- [x] Bỏ nền xám hàng tiêu đề bảng (xóa `bklight` và phần gắn vào `\toprule`); chú thích bảng/hình: nhãn đậm, mô tả nghiêng.
- [x] Mục lục `tocdepth=2`, kiểu Vật lí 1; thêm dòng các trang đầu vào mục lục; đổi tên danh sách hình/bảng; hai danh sách liền nhau; tên chương trong mục lục in hoa.
- [x] Lề 3/2/2/2 cm, cách đoạn 4 pt, tắt ngắt từ, nhãn "(1)" cho danh sách có thứ tự. Nới lại cột bảng `so-sanh-giai-phap.tex` (tràn do tắt ngắt từ).
- Kết quả đo: 40 trang; 0 overfull; `make check` không lỗi.

**F1d (06/12/2026):** hình nổi căn giữa (`\@floatboxreset`), tiểu mục in đậm thẳng (không nghiêng; nghiêng chỉ dùng cho chú thích).  giãn hàng bảng: `\arraystretch` 1,2 → 1,5 trong `preamble/floats.tex` (bỏ hệ số riêng 1,35 ở `yeu-cau-chuc-nang.tex`). Build 0 overfull. Muốn thoáng/chặt hơn chỉ sửa một số ở `floats.tex`.

### F2. "Thẻ hình thức" gắn vào mỗi zip của GĐ3
Cuối mỗi bước: `make check`, kiểm tra overfull, xem lại các trang của chương đó theo các mục sau.
- Mỗi mục có câu dẫn trước tiểu mục.
- Bảng và hình đều được nhắc trong văn bản.
- Không có overfull.
- Nhãn đúng quy ước `fig:`, `tab:`, `eq:`.
- Từ viết tắt được định nghĩa ở lần đầu dùng.
- Hình có người chỉ dùng khi có đồng ý.
- Tổng bề rộng bảng không quá 16 cm (tính cả khoảng cách giữa cột: cộng `(số cột − 1) × 0,42 cm`).

| Bước | Việc hình thức đi kèm |
|---|---|
| 3a–3c (Chương 2) | Công thức đánh số `eq:`; dùng các môi trường ở F1b; mã giả ghép cặp ByteTrack và ray-casting; hình IoU và ray-casting |
| 4a, 4c, 4d (Chương 5) | Sơ đồ kiến trúc, vòng xử lý mỗi khung, máy trạng thái người quen/người lạ/chưa rõ, lưu đồ luật cảnh báo, ảnh chụp web |
| 5a–5f (Chương 6) | Bảng tham số từ `config.default.yaml`; khối mã/YAML cho phụ lục |
| 6c | `gen_tables.py` xuất bảng đúng kiểu F1c (booktabs thuần, không nền xám, `siunitx` dấu phẩy thập phân); thêm `scripts/plot_style.py` cho `gen_figures.py` (font Times/Termes, vector PDF, khổ 16 cm, màu in đen trắng vẫn phân biệt được) |
| 7a–7d | Đồ thị FPS theo (model, imgsz), độ trễ Q2, ngưỡng nhận mặt; ảnh người ở Chương 3 theo quy tắc đồng ý |

"Tóm tắt chương" (3–5 dòng cuối chương) viết ở bước cuối của từng chương: 3c, 4d, 5f, 6c, 7b. Chương 1 và 8 không cần.

### F3. Điền `figure-plan.md` (song song với Bước 3–7)
Danh sách đề xuất ban đầu, nhóm duyệt rồi mới chốt:
- Chương 2: IoU; ghép cặp hai lượt của ByteTrack; luồng nhận mặt (vector → cosine → ngưỡng); ray-casting.
- Chương 3: quy trình thu thập và đo.
- Chương 5: kiến trúc tổng thể; vòng xử lý mỗi khung; máy trạng thái; lưu đồ luật cảnh báo; ảnh chụp web.
- Chương 7: FPS theo (model, imgsz); phân bố độ trễ Q2; đường cong ngưỡng nhận mặt; số báo động giả theo thời gian.

### F4. Rà soát cuối (15–18/12, trùng Giai đoạn 5; làm trên máy có Times New Roman hoặc Overleaf)
- [ ] Tiêu đề không đứng lẻ cuối trang; bảng dài ngắt hợp lý.
- [ ] Kiểm tra font nhúng trong PDF (`pdffonts`).
- [ ] Xem thử bản in đen trắng.
- [ ] Trang mục lục, danh mục hình, danh mục bảng.
- [ ] Danh mục từ viết tắt thu gọn (hiện tràn sang trang 2 chỉ với vài dòng).
- [ ] Tài liệu tham khảo đủ tác giả, năm, ngày truy cập.
- [ ] Xóa placeholder rồi `make final`.

## 4. Còn chờ nhóm
- Học hàm giảng viên hướng dẫn: điền `\AdvisorTitle` trong `preamble/facts.tex` (hiện là ô vàng `[học hàm]` trên bìa; `make final` sẽ dừng cho đến khi điền).
- "HK261" có đúng là học kỳ 1 năm học 2026–2027 không (bìa đang ghi nguyên "HK261").
- Trang nhận xét ghi "giám khảo" hay "giảng viên".
- Điền MSSV và nhiệm vụ (ghi cả vai trò) cho các thành viên còn ô vàng: sửa `\MembersData` trong `preamble/facts.tex`.
- Xem thử lề 3 cm, mục lục 3 trang, bìa; nhóm chốt.
