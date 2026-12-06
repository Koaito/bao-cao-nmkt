# Cấu hình latexmk: biên dịch bằng XeLaTeX (cần cho font Unicode / tiếng Việt).
# Không đặt $out_dir ở đây để tương thích Overleaf; Makefile và VS Code tự truyền -outdir=build.
$pdf_mode = 5;      # 5 = xelatex
$xelatex  = 'xelatex -interaction=nonstopmode -halt-on-error -file-line-error %O %S';
$bibtex_use = 2;    # chạy bibtex khi cần, xóa .bbl khi `latexmk -C`
