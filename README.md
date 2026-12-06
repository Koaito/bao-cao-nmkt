# Báo cáo Nhập môn kỹ thuật (AS1001), Nhóm 4: camera AI chống trộm

Mã nguồn LaTeX của báo cáo. Nội dung chuyển dần từ bản draft Word (`source-draft/`) theo 6 giai đoạn; hiện ở **cuối Giai đoạn 2** (bố cục 8 chương + 3 phụ lục đã chốt, xem `notes/gd2-chot-muc-luc.md`; các chương còn `\placeholder`).

## Build
Cần TeX Live (hoặc MiKTeX) có **XeLaTeX** và `latexmk`. Font ưu tiên Times New Roman; không có thì tự dùng TeX Gyre Termes.

```
make pdf      # bản nháp  -> build/main.pdf (placeholder hiện màu)
make final    # bản nộp: dừng với lỗi nếu còn \placeholder / \todo / \tbd
make check    # kiểm tra nhãn, tham chiếu, đếm placeholder còn sót
make clean
```
Không có `make`: `latexmk -outdir=build main.tex`. Trên Overleaf: chọn compiler XeLaTeX, main document `main.tex`.

## Cấu trúc và nguyên tắc
| Thư mục | Vai trò |
|---|---|
| `preamble/` | Mọi thứ về **hình thức** (font, lề, tiêu đề, bảng/hình, macro). Đổi định dạng chỉ sửa ở đây. |
| `preamble/facts.tex` | "Nguồn sự thật" cho tên model, ngưỡng, T, Q1–Q5…; dùng macro (`\FaceThreshold`) thay vì gõ số. |
| `frontmatter/` | Bìa, thành viên, nhận xét giám khảo, từ viết tắt. |
| `chapters/NN-ten/` | Mỗi chương một thư mục: `index.tex` + mỗi mục một file. Chỉ **nội dung**. |
| `appendix/`, `bib/` | Phụ lục; `references.bib` (natbib + BibTeX). |
| `figures/`, `tables/generated/` | Hình đã xuất theo chương; `generated/` do script sinh, **không sửa tay**. |
| `data/measurements/` | Bản chụp CSV số đo + `MANIFEST.md` (nguồn, ngày, máy). |
| `scripts/` | `gen_tables.py`, `gen_figures.py`, `check_refs.py`. |
| `notes/` | Tài liệu làm việc, không vào báo cáo: kế hoạch từng giai đoạn (`gd3-ke-hoach.md`), kế hoạch hình thức (`hinh-thuc-ke-hoach.md`), tracker, `thay-doi-so-voi-draft/` (đã đổi gì so với draft, mỗi chương một file), kế hoạch hình, việc còn dở, bảng sự thật GĐ0. |

Quy ước:
- Tên file/thư mục: chữ thường, không dấu, nối bằng gạch ngang.
- Nhãn có tiền tố: `sec:ch04-...`, `fig:ch05-...`, `tab:ch06-...`, `eq:...`, `req:ch04-...` (yêu cầu, chỉ tiêu: đặt bằng `\reqcn{req:...}` trong ô STT, tham chiếu bằng `\reqref`). Số thứ tự do LaTeX tự đánh; tham chiếu bằng `\secref \figref \tabref \eqnref \chapref \appref`, không gõ số tay.
- Chỗ chưa xong: `\placeholder{...}` (khung trống), `\todo{...}` (cần sửa), `\tbd{...}` (thiếu giá trị). Tìm bằng `grep -rn "placeholder\|todo{\|tbd{" chapters frontmatter`.
- Số liệu trong báo cáo phải truy được về file trong `data/measurements/` hoặc một commit của sản phẩm.
- Báo cáo không nêu số phiên bản sản phẩm; chỉ dùng ngày tháng khi cần.

## Quyền riêng tư
Không commit ảnh khuôn mặt hay clip có người (`data/raw`, `data/known`, `data/events` đã nằm trong `.gitignore`). Ảnh có mặt thành viên chỉ đưa vào báo cáo khi người đó đồng ý.

## Bản nộp
1. `make check` không còn lỗi, placeholder = 0.
2. `make final` build thành công (nó tự dừng nếu còn sót).
3. Đổi `\citationsfalse` → `\citationstrue` nếu chưa làm, rồi rà tài liệu tham khảo.
