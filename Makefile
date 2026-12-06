# Lệnh tắt. Cần: latexmk + xelatex (TeX Live / MiKTeX) và Python 3 cho scripts/.
.PHONY: pdf final clean check tables figures
pdf:      ## bản nháp -> build/main.pdf (placeholder hiện nổi bật)
	latexmk -outdir=build main.tex
final:    ## bản nộp: DỪNG với lỗi nếu còn \placeholder / \todo / \tbd
	latexmk -outdir=build/final -usepretex -pretex='\def\BaoCaoFinal{1}' main.tex
check:    ## kiểm tra nhãn, tham chiếu, placeholder còn sót; rồi tràn lề từ log (cần make pdf trước)
	python3 scripts/check_refs.py
	python3 scripts/check_layout.py
tables:
	python3 scripts/gen_tables.py
figures:
	python3 scripts/gen_figures.py
clean:
	latexmk -C -outdir=build main.tex; rm -rf build
