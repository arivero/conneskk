# Each paper in two forms: Phys Rev two-column, and one column of the same width for phones.
SUPPLEMENTED_PAPERS = towerless_intervals chiral_limit_note boundary_condition_note joint_limit_note connes_kk_dictionary_note generations_note real_structure_note two_endpoint_limits seven_m_theory
PAPERS = $(SUPPLEMENTED_PAPERS) susy_curvature_residue
LECTURE = kk_strings_lecture
SUMMER_LECTURE = conneskk_summer_lectures
LECTURES = $(LECTURE) $(SUMMER_LECTURE)
LECTURE_PDFS = $(LECTURES:%=%.pdf) $(LECTURES:%=%_mobile.pdf)
LECTURE_PLOTS = $(addprefix plots/lecture-,worldsheet.pdf circle-spectrum.pdf interval-window.pdf fibre-winding.pdf m-circle.pdf phase-torus.pdf)
SUMMER_PLOTS = $(addprefix plots/summer-,window.pdf shared-circle.pdf running.pdf soft-mode.pdf)
.PHONY: all lecture supplement supplements html docs clean
all: $(PAPERS:%=%.pdf) $(PAPERS:%=%_mobile.pdf) $(LECTURE_PDFS) ../docs/magnetic_period_response.pdf ../docs/interval_leptoquark_current.pdf ../docs/hopf_angular_current.pdf ../docs/reflected_photon.pdf ../docs/minkowski_aspect.pdf ../docs/lepton_current_moments.pdf

../docs/lepton_current_moments.pdf: ../results/118_third_lepton_moment.md ../tools/issue_pdfs.py
	python3 -I ../tools/issue_pdfs.py 118

../docs/magnetic_period_response.pdf: ../results/110_quark_sources_and_the_magnetic_period.md
	pandoc $< --pdf-engine=xelatex -V papersize:a4 -V geometry:margin=22mm -V colorlinks=true -o $@

../docs/interval_leptoquark_current.pdf: ../results/111_fourth_colour_current_on_the_chiral_interval.md
	pandoc $< --pdf-engine=xelatex -V papersize:a4 -V geometry:margin=22mm -V colorlinks=true -o $@

../docs/hopf_angular_current.pdf: ../results/112_restored_hopf_current_and_angular_threshold.md
	pandoc $< --pdf-engine=xelatex -V papersize:a4 -V geometry:margin=22mm -V colorlinks=true -o $@

../docs/reflected_photon.pdf: ../results/113_reflected_photon_and_winding.md
	pandoc $< --pdf-engine=xelatex -V papersize:a4 -V geometry:margin=22mm -V colorlinks=true -o $@

../docs/minkowski_aspect.pdf: ../results/114_minkowski_aspect_selection.md
	pandoc $< --pdf-engine=xelatex -V papersize:a4 -V geometry:margin=22mm -V colorlinks=true -o $@

define build
	pdflatex -interaction=nonstopmode $(2) $(3) >/dev/null || true
	bibtex $(1) >/dev/null || true
	pdflatex -interaction=nonstopmode $(2) $(3) >/dev/null || true
	pdflatex -interaction=nonstopmode $(2) $(3) >/dev/null
endef

%_mobile.pdf: %.tex towerless_intervals.bib
	$(call build,$*_mobile,-jobname=$*_mobile,'\def\mobile{}\input{$*}')

%.pdf: %.tex towerless_intervals.bib
	$(call build,$*,,$*)

$(LECTURE).pdf $(LECTURE)_mobile.pdf: $(LECTURE_PLOTS)
$(SUMMER_LECTURE).pdf $(SUMMER_LECTURE)_mobile.pdf: $(SUMMER_PLOTS)

$(LECTURE_PLOTS) &: lecture_figures.py
	python3 lecture_figures.py --pdf-dir plots

$(SUMMER_PLOTS) &: summer_lecture_figures.py
	python3 summer_lecture_figures.py --pdf-dir plots

lecture: $(LECTURE_PDFS)
	cp $(LECTURE_PDFS) ../docs/

# Rebuild the Supplemental Material in both forms; run from the repository root by the script.
supplement:
	cd .. && sh paper/build_supplement.sh && sh paper/build_supplement.sh mobile

# One Supplemental Material for each paper, in both forms, from the parts list supplement_parts/<name>.txt.
# The output names are supplemental_<name>.pdf and supplemental_<name>_mobile.pdf, with <name> = towerless for the main paper.
supplements:
	cd .. && for t in $(SUPPLEMENTED_PAPERS); do sh paper/build_supplement.sh $$t && sh paper/build_supplement.sh $$t mobile || exit 1; done

# Build the HTML edition independently of the PDF toolchain.
html:
	python3 build_html.py
	python3 check_html.py
	python3 -m unittest -q test_figures

# Copy all PDFs and rebuild the HTML edition served by GitHub Pages.
# The supplement scripts share a scratch manuscript, so run the two targets in order.
docs: all
	$(MAKE) supplement
	$(MAKE) supplements
	cp $(PAPERS:%=%.pdf) $(PAPERS:%=%_mobile.pdf) $(LECTURE_PDFS) supplemental.pdf supplemental_mobile.pdf ../docs/
	for t in $(SUPPLEMENTED_PAPERS); do n=$$t; [ $$t = towerless_intervals ] && n=towerless; cp supplemental_$$n.pdf supplemental_$${n}_mobile.pdf ../docs/; done
	$(MAKE) html

clean:
	rm -f *.aux *.log *.bbl *.blg *.out *Notes.bib
