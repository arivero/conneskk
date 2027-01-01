# Connes / Kaluza-Klein limits in 9, 10 and 11 dimensions: working folder

Can one Kaluza–Klein geometry give Connes’ finite Standard Model geometry at low energy and explain both $10\to9$ and $10\to11$? [Issue #43](https://github.com/arivero/conneskk/issues/43) tracks this open question. The [research priorities](STRATEGY.md#research-priorities) are to derive the finite algebra and fermion data, and to explain how the same action selects the two limits.

Start with the [endpoint reading route](results/README.md#reading-routes). Run `python3 -I tools/read_step.py endpoints --paths` to list its sources. The [topic index](INDEX.md) and [claim ledger](ledger.pl) cover the wider project.

## The two limits

A candidate for ten is a Weyl field on $M^4\times S^5\times I$ with a specified wall. Its lowest interval channel gives a twisted nine-dimensional Dirac field. Resolving a second, reflected interval opens the eleven-dimensional spectrum. Weak symmetry restoration requires a separate condition on the area. The [evolution bound and electric current test](results/issues/35.md) distinguish the energy windows and two lifts of the same light charge. The [research plan](STRATEGY.md#a-common-fermion-test-for-the-two-limits) compares the chiral interval, flux torus and gravitating vortex alternatives.

The [geometric photon calculation](results/113_reflected_photon_and_winding.md) follows this field in an applied electromagnetic background. The spin connection leaves the first excited shell's squared-charge ratio at $7/3$ and changes its pair-production threshold ratio to $4/3$ in the shrinking limit. In the proposed winding action the weak mass measures the interval aspect ratio. A shrinking square and a wide ten-dimensional window give different weak limits. [PDF](docs/reflected_photon.pdf) · [Finite comparison](paper/reflected_photon.py)

On a fixed Minkowski base, [minimization at fixed area](results/114_minkowski_aspect_selection.md) gives a nearly square geometry for periodic matter and a limiting length ratio of 1.06517 with three periodic families and a twisted fourth. A matched scalar extension gives a growing ten-dimensional band with a heavy W below the axial tower. The result depends on the boson count, boundary conditions and local matching. [PDF](docs/minkowski_aspect.pdf) · [Numerical test](paper/minkowski_aspect.py) · [Historical comparisons](paper/LITERATURE.md#the-geometric-photon-and-selection-of-the-interval-lengths-12-december-2026)

## Results and review status

[A gauge circle with one tail, two winding terms and a measurable subdivision](results/issues/gauge-circle.md) compares a finite gauge cycle with its continuum limit. Two winding terms fix the relative Wilson sign on the three-plus-two branch. Unequal link strengths cancel from a combination of vector and chiral masses. The momentum dependence of boundary currents can resolve subdivisions invisible to the static contact. [TeX](paper/gauge-circle.tex) · [PDF](docs/gauge-circle.pdf)

[One spin-two amplitude in four and ten dimensions](results/issues/d3-spin-two.md) compares two final states available to an opposite-helicity photon pair on one D3-brane. At leading order the summed rate into massless brane pairs equals the rate into a bulk graviton in flat ten-dimensional space. The transverse stress response leaves the trace channel and any four-dimensional Newton pole undetermined. [TeX](paper/d3-spin-two.tex) · [PDF](docs/d3-spin-two.pdf)

[Two photon rates on a wrapped D5-brane](results/issues/d5-thresholds.md) follows the same incident photons through the first momentum and winding thresholds on a flat two-torus. At leading order a positive average of the reduced open-pair rate predicts the reduced closed rate at a rescaled energy. When both towers are visible below the string scale, the two rates leave a torus shear undetermined. The Wilson-line kinetic metric measures it. [TeX](paper/d5-thresholds.tex) · [PDF](docs/d5-thresholds.pdf)

[Can the two photon rates determine the string scale?](results/issues/disk-ratio.md) With fixed opposite photon helicities, the tree-level disk amplitudes split the D3 rates monotonically below the first oscillator pole. On a wrapped D5 with both first thresholds independently measured, the ratio of rates integrated over a common calibrated bin determines the string slope in the mixed regime. [TeX](paper/disk-ratio.tex) · [PDF](docs/disk-ratio.pdf)

The [family sphere](results/issues/37.md) extends the separate sphere of result 124.6. A local first-order operator gives three chiral modes. With equal Yukawa coefficients and vectorlike masses of the same sign, the proposed positive exchange spectrum requires an extra fermion below $0.159/R$. Opposite signs allow cancellation in the transition vertex. The Higgs profile remains an input. [Three chiral modes on a sphere and a bound on the extra fermions](paper/family-sphere.tex) · [PDF](docs/family-sphere.pdf)

The supersymmetric extension of the 2004 critical-dimension proposal compares two geometric measurements of scalar curvature. On every closed Riemannian manifold of dimension $d>2$, the ordinary Hodge residue gives $-(d-2)/24$ and the residue relative to the scalar sector gives $-(d-2)/8$. In dimensions 26 and ten, respectively, their negatives equal the curvature measured by small geodesic balls. The paper identifies which other operators share the coefficients and why scalar-flat metrics cannot distinguish them. [Paper](docs/susy_curvature_residue.html) · [PDF](docs/susy_curvature_residue.pdf) · [2004 original](https://a.rivero.nom.es/research/0409022.pdf)

The project uses established monopole spectra, anomaly descent and flux compactification to test specified actions. Its finite tensor fit has two branches. A separate calculation gives the change in the colour-octet mass when the dilaton is released. The first result is numerical. The second follows from a constrained quadratic form for one colour factor. A full nonround product has additional weak energy. The literature record gives the precedent and the assumptions for each of results 59–108. Priority for these particular constructions remains open. [Result-by-result comparisons](paper/LITERATURE.md#comparisons-for-results-59108) · [Octet calculation](results/99_nonround_hopf_colour_gap_and_level_crossing.md)

A ledger grade of `proved` or `conditional` describes the statement. Its `checked_by` rows give the scope of the review. On 24 November 2026, 347 of 569 such claims had exactly one named non-author checker in those rows, including 190 with Opus 5.5 alone. The count merges known aliases of the same model and includes explicitly partial checks. Each of the 168 claims originally awaiting review now has a named non-author check. The three fitted premises reproduce in Python/SciPy and 47 further claims still depend on them. Independent human review remains open. [Response to the eleven observations](paper/NUMERICAL_CHECKS.md#response-to-the-review-of-20-november) · [Ledger](ledger.pl)

## Querying the ledger

SWI-Prolog 9.2.9 (`swipl`; here a user-local install in `~/.local/opt/swipl`).

```
swipl -g run_tests -t halt ledger.pl            # consistency tests
swipl ledger.pl
?- falls_if_false(hyp(ccm_relation), C).        % what rests on a hypothesis or claim
?- numerical_only(C).                            % claims backed only by a numerical check
?- language_not_recorded(C).                     % computations whose tool the source omits
?- self_checked_only(C).                         % every recorded checker is also an author
?- non_author_checkers(C, [Model]).               % a single named non-author checker
?- unchecked(C).                                  % proved or conditional with no recorded checker
?- open_items(X).                                % conjectures, open strategy items, open contradictions, missing records
?- show(l12_towerless).                          % statement, status and location
```

Facts: `claim/5`, `source/3`, `depends/2`, `hypothesis/2`, `attempted_by/2`, `checked_by/3`, `overturn/2`, `strategy/3`, `addresses/2`, `contradiction/5` (documented at the top of the file). The ledger is edited by hand; new lemmas add their facts there.

## Reading order

The live set, read by agents and by readers:

1. `STRATEGY.md`: the question, hypothesis H, the ranked items and what would count against H.
2. `lemmas/`: the proofs, one file per lemma (01 to 53, job 04 parked; 31 to 40 are the eleven-dimensional line, moved here on 4 Nov 2026), with [lemmas/README.md](lemmas/README.md) as the table of their main statements; every proved statement is a row of `ledger.pl`.
3. `results/`: the results whose proof is written there, one file each. Start from the [reading routes](results/README.md#reading-routes) or run `python3 -I tools/read_step.py` to list the questions. The [full catalogue](results/README.md#all-results) includes the specialised cases.
4. `paper/`: the papers and notes (REVTeX; `make` builds the Phys Rev two-column PDF and a one-column PDF of the same width for phones; `make docs` rebuilds `docs/`), the Supplemental Material built from `lemmas/`, `results/` and `paper/` only, and the two literature records: `paper/LITERATURE.md` (prior work for each claim, with verdicts known / partial / not found) and `paper/NCG_HISTORY.md` (noncommutative geometry in particle physics and its ramifications, to November 2026, beside the closure of the Kaluza-Klein programme).
5. [The Connes framework](current_framework.md) explains what truncation reaches (T0b). The [nine-to-four-dimensional mass proposal](d9_masses_fermi_qcd_steer.md) concerns the QCD and Fermi scales after reduction (T13).
6. `INDEX.md`: the index of the live set by topic.
7. The [research plan](STRATEGY.md#research-priorities) sets the direction. [GitHub issues](https://github.com/arivero/conneskk/issues) track individual questions and calculations.

`historical/` is never read into context (AGENTS.md). It holds, as provenance: `historical/corpus/` (the files the project started from: the consolidated paper *Nine, Ten and Eleven Dimensions*, its three appendices, the finite checks and the research-state notes, all read in full on 4 Nov 2026 with the outcome in `historical/CORPUS_SALVAGE.md`); `historical/reviews/` (the referee reports, verbatim; what they established is written into the lemmas and `results/`); `historical/prompts/` (the prompts of the Astra and Terra jobs); `historical/transcripts/` (the four chat printouts); `historical/11D/` (the plan, the README with the results table and the unfinished file 06 of the eleven-dimensional line); the two dated evaluations and `DUPLICATES.md`.

## HTML edition

The [integrated discussion](docs/index.html) links the shared themes to complete HTML editions of the papers, alongside their PDFs and supplements. From the repository root, `make -C paper html` regenerates the site from the LaTeX papers, bibliography, `paper/site_overview.md`, and the shared stylesheet. It needs Python 3 and Pandoc 3.1 or later; equations are rendered as MathML without a network dependency. Three SVG plots are generated from the formulas by `paper/figures.py`, with their assumptions and source links in the discussion. The build checks source sections, result headings, equations, citations, labels, local links and plot calculations. `make -C paper docs` also rebuilds the HTML when rebuilding the PDFs.

The illustrated graduate lecture includes fourteen solved exercises on the point-particle limit, toroidal winding and the five-, six- and seven-dimensional examples. The last two exercises compute a fermion determinant on a doubly wrapped weak sphere and test how auxiliary gauge charge compensates the Hopf spin sign. From a checkout, `make -C paper lecture` builds the print and mobile handouts. The lecture illustrations use NumPy and Matplotlib. [Lecture](docs/kk_strings_lecture.html) · [Print](docs/kk_strings_lecture.pdf) · [Mobile](docs/kk_strings_lecture_mobile.pdf)

The weak-root phase and wrapped-string determinant have a dedicated reading route. A second route follows the harmonic form reduction, the K3 charge table, the chiral interval and the spectator tensor completion. [Phase and ADE routes](results/README.md#reading-routes) · [Full supplement, Parts S239–S244](docs/supplemental.pdf)

The graduate summer lectures bring the main calculations together in eight lectures with four figures and ten solved exercises. They start with scalar resolution and finite Dirac windows, then follow particle identification, infrared matching, tensor periods, string resolution and the M-theory circle. The last lecture gives the corrected two-D0 spectral test and an exact weak-sector pole calculation. The same `lecture` target builds both PDF editions. [Summer lectures](docs/conneskk_summer_lectures.html) · [Print](docs/conneskk_summer_lectures.pdf) · [Mobile](docs/conneskk_summer_lectures_mobile.pdf)

## Removed sources

The live tree includes the Python spectrum and fit programs, website and document build scripts, and the PDFs served from [docs/](docs/index.html). The following items from the original corpus were retired after their content was written out (details and recovery commits in [historical/DUPLICATES.md](historical/DUPLICATES.md)):

- zips: unpacked; zip A tree in commit 54445a4, zip B tree in `historical/corpus/`;
- chat PDFs: `historical/transcripts/`, checked against the PDFs (see the header of each transcript);
- mobile PDF of the paper: typeset copy of `historical/corpus/canonical_research.md`;
- check scripts: `historical/corpus/research_checks_knowledge.md`, code in commit 54445a4;
- JSON check records and figures: `historical/corpus/research_checks_knowledge.md` §7 and text descriptions in place of the figures;
- the LaTeX paper `connes_kk_9_10_11_mobile.tex`: a condensation of `historical/corpus/connes_kk_research_state.md`, into which its unique sentences and references were merged;
- conversion and duplicate-finding tools: `git show 24bb2c6:tools/pdf2ascii.py`, `git show 24bb2c6:tools/find_duplicates.py`.

## License

Text, figures, PDFs and data: CC BY 4.0 (LICENSE). Code, including
scripts, Lean and code blocks: MIT (LICENSE-CODE). Third-party material
keeps its own terms and is not covered. Please credit Alejandro Rivero
and link the commit used.

For CC BY 4.0, citing this repository alone is sufficient attribution to
Alejandro Rivero. A separate name credit and commit link are optional.
