%% ledger_11d.pl -- ledger facts of the 11D line (branch 11D), included by ../ledger.pl.
%% Same predicates and conventions as ledger.pl. Agent atom `claude`: Claude (Anthropic), the author of every claim here.
%% Claims still awaiting an independent check carry referee_pending/1; the referee request is
%% historical/prompts/terra_check_11d.md. Completed checks are recorded in historical/reviews/2026-11-04_terra_check_11d.md.

%% ---------------------------------------------------------------- 01: the interval as the eleventh dimension
claim(d11_circle, proposition, proved, "Proposition 1.1", "The chiral interval of lemma 05, eq. (8), is unitarily the antiperiodic circle of radius R = l/pi: D_l goes to -i d/dx, the grading to the reflection x -> -x, the walls to its fixed points, scalar functions to reflection-even functions; m = pi/(2l) = 1/(2R).").
source(d11_circle, 'lemmas/31_interval_as_antiperiodic_circle.md', 'proposition-11-the-chiral-interval-is-the-antiperiodic-circle').
depends(d11_circle, l05_truncation).
attempted_by(d11_circle, claude).
checked_by(d11_circle, claude, by_hand).
checked_by(d11_circle, terra_6_1, by_hand).
checked_by(d11_circle, sonnet_5_5, by_hand).

claim(d11_m_circle, conjecture, conjectural, "Proposal 1.3", "The circle of H is the M-theory circle: v -> 0 along the joint family (weak masses below a descending tower, Wilson-line angles -> 0) is strong coupling with the D0 (momentum) tower becoming light; v -> infinity is a shrinking circle with antiperiodic fermions and no bulk fermions, as in type 0 strings; light fermions of the 9 endpoint come from branes or walls.").
source(d11_m_circle, 'lemmas/31_interval_as_antiperiodic_circle.md', 'proposal-13-the-circle-of-h-as-the-m-theory-circle').
depends(d11_m_circle, d11_circle).
depends(d11_m_circle, a11_joint_limit).
attempted_by(d11_m_circle, claude).

claim(d11_casimir, proposition, proved, "Proposition 1.4 (corrected)", "Under the hypotheses of Theorem 24.9, the angle-dependent one-loop term, relative to theta = 0, is -93 zeta(5) n_f/(512 pi^2 l^4) at its minimum theta = pi/2, where M_W = M_Z = 0 at fixed l, and (3 zeta(3)/(16 pi^2))(54/5 - n_f) theta^2/l^4 near theta = 0. The angle-independent Casimir energy is not included. (The first version read the term as the whole wall energy and concluded that the walls attract; that reading is withdrawn.)").
source(d11_casimir, 'lemmas/31_interval_as_antiperiodic_circle.md', 'proposition-14-the-angle-dependent-one-loop-term-at-the-vacuum-angle').
depends(d11_casimir, l24_no_minimum).
depends(d11_casimir, l23_wz).
attempted_by(d11_casimir, claude).
checked_by(d11_casimir, claude, python("historical/11D/checks_11d.py sections F, F2: series against quadrature")).
checked_by(d11_casimir, terra_6_1, by_hand).
checked_by(d11_casimir, sonnet_5_5, by_hand).

claim(d11_scale_free, proposition, conditional, "Proposition 1.5", "For V = l^-4 G(theta), a nonzero angular minimum gives a runaway in l; with theta = l m, an isolated stationary angle gives l proportional to 1/m. A flat direction such as G(theta) = theta^4 allows other stationary paths without selecting one. The specified flat one-loop determinant has no positive stationary angles tending to zero when n_f != 54/5.").
source(d11_scale_free, 'lemmas/31_interval_as_antiperiodic_circle.md', 'proposition-15-a-scale-free-potential-with-an-isolated-stationary-angle-fixes-m_w-l').
depends(d11_scale_free, d11_casimir).
attempted_by(d11_scale_free, claude).
checked_by(d11_scale_free, claude, by_hand).
checked_by(d11_scale_free, terra_6_1, by_hand).
checked_by(d11_scale_free, sonnet_5_5, by_hand).

%% the two families of the Astra 6 audit of 3 Nov 2026 (historical/reviews/2026-11-03_astra_audit_d11.md), used by 01
claim(a11_joint_limit, proposition, proved, "Audit, section 3", "D_F = epsilon D_*, l = l_* epsilon^-alpha, 0 < alpha < 1: exact window epsilon D_*, gap >= pi/l - epsilon ||D_*||, compression error O(epsilon^{2(1-alpha)}); a cutoff epsilon^beta, alpha < beta < 1, holds exactly the r finite states, while N(E) ~ 2 r l E/pi diverges at fixed E.").
source(a11_joint_limit, 'historical/reviews/2026-11-03_astra_audit_d11.md', '3-a-positive-joint-limit-result-from-the-exact-interval').
depends(a11_joint_limit, l22_window).
depends(a11_joint_limit, l22_compression).
attempted_by(a11_joint_limit, astra6).
checked_by(a11_joint_limit, claude, python("historical/11D/checks_11d.py section H: window, gap and Weyl constant on exact spectra")).
checked_by(a11_joint_limit, terra_6_1, by_hand).
checked_by(a11_joint_limit, sonnet_5_5, by_hand).

claim(a11_localized, proposition, proved, "Audit, section 4", "Bulk mass mu = mu_* epsilon^alpha with mu l = (1 - alpha) log(1/epsilon) + c_0: light mass ~ 2 mu_* e^{-c_0} epsilon, gap ~ mu_* epsilon^alpha, localization width over l -> 0; exact tail identity e^{-2 kappa l} = (m/(mu + kappa))^2.").
source(a11_localized, 'historical/reviews/2026-11-03_astra_audit_d11.md', '4-a-localized-family-with-the-same-hierarchy').
depends(a11_localized, l09_lightpair).
attempted_by(a11_localized, astra6).
checked_by(a11_localized, claude, python("historical/11D/checks_11d.py section H: secular roots by bisection, the audit table and the identity")).
checked_by(a11_localized, terra_6_1, by_hand).
checked_by(a11_localized, sonnet_5_5, by_hand).

%% ---------------------------------------------------------------- 02: Witten spaces as the hypercharge quotient
claim(d11_quotient, theorem, conditional, "Theorem 2.1", "Y_{3,2} = (S^9 cap mu_Y^{-1}(0))/U(1)_Y is the circle bundle of O(3,2) over CP^2 x CP^1, with trivial-canonical cone and effective group (U(3) x U(2))/U(1)_Y = PSU(3) x SO(3) x U(1). Its identification with M^{111} is conditional on the recalled fibration; the Sasaki-Einstein metric requires rescaling the natural quotient metric.").
source(d11_quotient, 'lemmas/32_witten_spaces_hypercharge_quotient.md', 'theorem-21-m111-is-the-hypercharge-quotient-of-the-5-bar').
attempted_by(d11_quotient, claude).
checked_by(d11_quotient, claude, python("historical/11D/checks_11d.py sections A, B: weights, Calabi-Yau condition, Z_6")).
checked_by(d11_quotient, terra_6_1, by_hand).
checked_by(d11_quotient, sonnet_5_5, by_hand).

claim(d11_unique, proposition, proved, "Proposition 2.2", "Among circle quotients of S^5 x S^3 with coprime weights (b, -a), only (3,2) has a Calabi-Yau cone; a free circle quotient of a moment level in a complex representation of dimension n has dimension 2n - 3, which is 7 only for n = 5 (the 5 and 5-bar of SU(5)).").
source(d11_unique, 'lemmas/32_witten_spaces_hypercharge_quotient.md', 'proposition-22-uniqueness-of-the-count-7').
depends(d11_unique, d11_quotient).
attempted_by(d11_unique, claude).
checked_by(d11_unique, claude, python("historical/11D/checks_11d.py section A")).
checked_by(d11_unique, terra_6_1, by_hand).
checked_by(d11_unique, sonnet_5_5, by_hand).

claim(d11_topology, proposition, proved, "Proposition 2.3", "Circle bundle Y_{a,b} over CP^2 x CP^1, a != 0: H^2 = Z + Z/gcd(a,b), b_3 = 0, H^4 of order a^2 with Smith invariants (gcd, a^2/gcd), spin iff a odd and b even; for (3,2) H^4 = Z/9 and H^2(B) -> H^2(Y) = Z is (x,y) -> 2x - 3y.").
source(d11_topology, 'lemmas/32_witten_spaces_hypercharge_quotient.md', 'proposition-23-topology-of-y_ab').
attempted_by(d11_topology, claude).
checked_by(d11_topology, claude, python("historical/11D/checks_11d.py section C: Smith invariants, spin condition")).
checked_by(d11_topology, terra_6_1, by_hand).
checked_by(d11_topology, sonnet_5_5, by_hand).

claim(d11_z6, proposition, proved, "Proposition 2.4", "Every monomial in U, V and every state of Lambda^*(5-bar) satisfies 2t + 3d + 6Y = 0 mod 6; Y-neutral monomials have t = d = 0; tensor fields on Y_{3,2} carry representations of PSU(3) x SO(3) x U(1)_R, so every tensor mode has zero triality and integer weak isospin. The genuine semisimple action also lifts to the unique ordinary spin bundle and imposes the same centre restriction. Independently twisted spinors require the bundle action.").
source(d11_z6, 'lemmas/32_witten_spaces_hypercharge_quotient.md', 'proposition-24-the-z_6-of-the-standard-model').
depends(d11_z6, d11_quotient).
attempted_by(d11_z6, claude).
checked_by(d11_z6, claude, python("historical/11D/checks_11d.py section B")).
checked_by(d11_z6, terra_6_1, by_hand).
checked_by(d11_z6, sonnet_5_5, by_hand).

claim(d11_flux_nogo, no_go, proved, "Proposition 2.5", "Ten-dimensional Weyl fermions on M^4 x CP^2 x CP^1, one abelian line bundle per Standard Model field, canonical formal spin^c shift, Dolbeault index as chiral content: no generation, with or without nu^c, for any flux quanta along Y and B - L, since c_L = -3 c_Q while both doublets need |P^(2)| = 2. Holds for independent ten-dimensional chiralities; equal u^c and d^c images and unsigned linearity of 2j + 1 require a common one. Escapes: nonabelian bundles, several ten-dimensional fields per field, a fourth independent charge, orbifolds, walls, brane states.").
source(d11_flux_nogo, 'lemmas/32_witten_spaces_hypercharge_quotient.md', 'proposition-25-no-generation-from-fluxes-along-hypercharge-and-b---l').
attempted_by(d11_flux_nogo, claude).
checked_by(d11_flux_nogo, claude, python("historical/11D/checks_11d.py section D: required bidegrees, span test, search over a third charge in [-3,3]^6")).
checked_by(d11_flux_nogo, terra_6_1, by_hand).
checked_by(d11_flux_nogo, sonnet_5_5, by_hand).

claim(d11_flux_third_bounded, no_go, proved, "Proposition 2.5 (bounded third-charge search)", "In the stated one-line-bundle construction and common-chirality convention, adding any third integer charge in [-3,3]^6 to Y and B - L gives no generation.").
source(d11_flux_third_bounded, 'lemmas/32_witten_spaces_hypercharge_quotient.md', 'proposition-25-no-generation-from-fluxes-along-hypercharge-and-b---l').
attempted_by(d11_flux_third_bounded, claude).
checked_by(d11_flux_third_bounded, claude, python("historical/11D/checks_11d.py section D: bounded third-charge search")).
checked_by(d11_flux_third_bounded, terra_6_1, by_hand).
checked_by(d11_flux_third_bounded, sonnet_5_5, by_hand).

claim(d11_flux_third_general, no_go, proved, "Third-charge extension", "In the one-line-bundle setting of Proposition 2.5, adding any real third charge z to Y and B - L, with independent source chiralities, gives no generation: the vectors y, b, p, w have rank 4 for every sign pattern, so no three-dimensional span of charges carries both pairing components. A changed common twist is the case z = F and is covered. Open: fourth charges and nonabelian bundles; the solution of Proposition 2.6 lies outside span(Y, B - L, z).").
source(d11_flux_third_general, 'lemmas/32_witten_spaces_hypercharge_quotient.md', '').
attempted_by(d11_flux_third_general, terra_6_1).
checked_by(d11_flux_third_general, terra_6_1, by_hand).
checked_by(d11_flux_third_general, sonnet_5_5, python("rank of [y, b, p, w] over all sign patterns, exact fractions; not kept")).

claim(d11_flux_fit, proposition, conditional, "Proposition 2.6", "With fluxed charges F, chi and B - L the displayed line bundles give a one-generation index in the stated colour convention. The quotient's colour action conjugates the quark bidegrees, and the global gauge group, charge lattice and spin^c flux quantization must be specified.").
source(d11_flux_fit, 'lemmas/32_witten_spaces_hypercharge_quotient.md', 'proposition-26-one-generation-from-a-universal-charge-the-grading-and-b---l').
depends(d11_flux_fit, d11_flux_nogo).
attempted_by(d11_flux_fit, claude).
checked_by(d11_flux_fit, claude, python("historical/11D/checks_11d.py section D2")).
checked_by(d11_flux_fit, terra_6_1, by_hand).
checked_by(d11_flux_fit, sonnet_5_5, by_hand).

%% ---------------------------------------------------------------- 03: branes, hypercharge and the 84
claim(d11_betti_y, conjecture, conjectural, "Proposal 3.1", "Hypercharge is the Betti vector of Y_{3,2} (C_3 on the harmonic two-form); the gauge group of AdS4 x Y_{3,2} is SU(3) x SU(2) x U(1)_Y x U(1)_R; states with Y != 0 are wrapped branes, and the N = 1 fivebrane baryons are d^c and L.").
source(d11_betti_y, 'lemmas/39_branes_hypercharge_and_the_84.md', 'proposal-31-hypercharge-is-the-betti-vector-of-y_32').
depends(d11_betti_y, d11_topology).
depends(d11_betti_y, d11_z6).
attempted_by(d11_betti_y, claude).

claim(d11_fock, proposition, proved, "Proposition 3.2", "Lambda^odd(5-bar) = 5-bar + 10 + 1 is one generation with nu^c and Lambda^even its conjugate; X = 5 - 2k on Lambda^k. Identifying the formal 6Y divisor-class sum with wrapped-brane states remains a proposal.").
source(d11_fock, 'lemmas/39_branes_hypercharge_and_the_84.md', 'proposition-32-one-generation-is-the-odd-part-of-the-exterior-algebra-of-the-5-bar').
attempted_by(d11_fock, claude).
checked_by(d11_fock, claude, python("historical/11D/checks_11d.py section B")).
checked_by(d11_fock, terra_6_1, by_hand).
checked_by(d11_fock, sonnet_5_5, by_hand).
prior_work(d11_fock, known, "The 16 of SO(10) as the odd forms on C^5 (standard).").

claim(d11_fock_branes, conjecture, conjectural, "Conjecture 3.3", "At N = 1 one generation and its conjugate are the exterior algebra of five fermionic zero modes of fivebranes wrapped on the baryonic cycles, with hypercharge the homology class and X the number of fivebranes.").
source(d11_fock_branes, 'lemmas/39_branes_hypercharge_and_the_84.md', 'proposition-32-one-generation-is-the-odd-part-of-the-exterior-algebra-of-the-5-bar').
depends(d11_fock_branes, d11_fock).
depends(d11_fock_branes, d11_betti_y).
attempted_by(d11_fock_branes, claude).

claim(d11_higgs_m2, conjecture, conjectural, "Proposal 3.4", "The Higgs as an M2 position is a proposal; the coordinate stabilizer follows from the assumed charges. The nonzero-FI quotient has residual Z_3 or Z_2 stabilizers on its exceptional loci and is a partial orbifold resolution.").
source(d11_higgs_m2, 'lemmas/39_branes_hypercharge_and_the_84.md', 'proposal-34-the-higgs-is-the-position-of-the-m2-brane-and-the-massless-limit-is-the-apex').
depends(d11_higgs_m2, d11_betti_y).
attempted_by(d11_higgs_m2, claude).
checked_by(d11_higgs_m2, terra_6_1, by_hand).
checked_by(d11_higgs_m2, sonnet_5_5, by_hand).

claim(d11_ads5, proposition, proved, "Proposition 3.5", "AdS5 x CP^2 x S^2 with G_4 = f_1 vol(CP^2) + f_2 J ^ vol(S^2) solves the bosonic field equations of eleven-dimensional supergravity with R_AdS = -(f_1^2 + 2 f_2^2)/6, R_CP2 = f_1^2/3 + f_2^2/6, R_S2 = 2 f_2^2/3 - f_1^2/6; round factors iff abs(f_1) < 2 abs(f_2). The product is nonspin since w_2 restricts to h_1 mod 2 on CP^2. The equal-flux Kähler-Einstein subfamily is linearly unstable (Martin-Reall). Stability at other flux ratios and flux periods remain separate.").
source(d11_ads5, 'lemmas/39_branes_hypercharge_and_the_84.md', 'proposition-35-a-magnetic-completion-ads5-x-cp2-x-s2').
attempted_by(d11_ads5, claude).
checked_by(d11_ads5, claude, python("historical/11D/checks_11d.py section G: all frame components of the flux bilinear")).
checked_by(d11_ads5, terra_6_1, by_hand).
checked_by(d11_ads5, sonnet_5_5, by_hand).

claim(d11_two_completions, conjecture, conjectural, "Proposals 3.6, 3.7", "CP^2 x S^2 has an electric completion AdS4 x Y_{3,2} and a proposed magnetic geometry AdS5 x CP^2 x S^2 solving the bosonic equations, both 4 + 1 + 6 with the 1 as fibre or as AdS5 radius; the magnetic product lacks a spin bundle, and the magnetic flux couples one combination of its two harmonic vectors to the external three-form. The proposed M2/M5 exchange acts on hypercharge as electric-magnetic duality and does not permute the 96 states.").
source(d11_two_completions, 'lemmas/39_branes_hypercharge_and_the_84.md', 'proposal-36-two-completions-of-one-base').
depends(d11_two_completions, d11_ads5).
depends(d11_two_completions, d11_betti_y).
attempted_by(d11_two_completions, claude).

claim(d11_colour84, no_go, proved, "Proposition 3.8", "For every homomorphism SU(3) -> SO(9) (a linear colour action on the nine transverse directions), Lambda^3 R^9 and Lambda^6 R^9 are not the colour content of either family of 84 of lemma 21: real nine-dimensional representations give only singlets, a 6bar, or 10 + 27. Escapes: colour acting on the internal space, a nonlinear or brane realization, a map without colour equivariance.").
source(d11_colour84, 'lemmas/39_branes_hypercharge_and_the_84.md', 'proposition-38-no-colour-equivariant-identification-of-the-84-with-the-three-form').
depends(d11_colour84, l21_counts).
attempted_by(d11_colour84, claude).
checked_by(d11_colour84, claude, python("historical/11D/checks_11d.py section E: weights of Lambda^3")).
checked_by(d11_colour84, terra_6_1, by_hand).
checked_by(d11_colour84, sonnet_5_5, by_hand).

claim(d11_kk_triality, corollary, proved, "Corollary 3.9", "Under the quotient realization, on a background invariant under the displayed action, no tensor Kaluza-Klein mode of C_3 or of the metric on Y_{3,2} is a colour triplet (the same colour centre acts trivially on ordinary spinors), so the coloured states of either family of 84 are not modes of C_3 on Y_{3,2}. Escapes: wrapped M2 and M5 states, spinors twisted by an independent gauge bundle, other internal spaces.").
source(d11_kk_triality, 'lemmas/39_branes_hypercharge_and_the_84.md', 'corollary-39-the-coloured-states-of-the-84-are-not-kaluza-klein-modes-of-c_3-on-y_32').
depends(d11_kk_triality, d11_z6).
depends(d11_kk_triality, d11_colour84).
attempted_by(d11_kk_triality, claude).
checked_by(d11_kk_triality, claude, by_hand).
checked_by(d11_kk_triality, terra_6_1, by_hand).
checked_by(d11_kk_triality, sonnet_5_5, by_hand).

%% ---------------------------------------------------------------- 04: the two families and the M2/M5 sides in E8
claim(d11_blocks, proposition, proved, "Proposition 4.1", "Among blocks of 12 states made of whole Dirac species, exactly one up-type quark or the three neutrinos together keep both spectral-action values of lemma 21 (cos^2 theta_NC = 5/8 and kappa_em/kappa_s = 8/3) on removal.").
source(d11_blocks, 'lemmas/33_two_families_e8_placement.md', '1-what-singles-out-the-two-blocks').
depends(d11_blocks, l21_removal).
attempted_by(d11_blocks, claude).
checked_by(d11_blocks, claude, by_hand).
checked_by(d11_blocks, terra_6_1, by_hand).
checked_by(d11_blocks, sonnet_5_5, by_hand).

claim(d11_colour_families, no_go, proved, "Propositions 4.2(a), 4.3", "The colour contents of F1 and F2 differ, so no colour-commuting unitary exchanges them; for every SU(3) -> SU(9), Lambda^3 C^9 is neither family. It contains only 1, 3 and 3bar exactly when C^9 is 9 (1), 3 + 6 (1) or 3bar + 6 (1); the last two give 15 (3) + 6 (3bar) + 21 (1) or its conjugate. Scope: linear colour on the full exterior cube. Escapes: other dimensions, non-equivariant identifications, nonlinear or brane constructions, maps that do not preserve the colour action.").
source(d11_colour_families, 'lemmas/33_two_families_e8_placement.md', '2-colour-obstructions').
depends(d11_colour_families, d11_colour84).
attempted_by(d11_colour_families, claude).
checked_by(d11_colour_families, claude, by_hand).
checked_by(d11_colour_families, terra_6_1, by_hand).
checked_by(d11_colour_families, sonnet_5_5, by_hand).

claim(d11_e8_grading, theorem, proved, "Lemma 4.A, Theorem 4.4", "The two commuting order-3 gradings of e8 place the left-handed 10 and H_u in grade b=1 and (d^c, L) and nu^c in the b=2 and b=0 sectors according to a sign t. The top and antitop each have chiral components in both b=1 and b=2.").
source(d11_e8_grading, 'lemmas/33_two_families_e8_placement.md', '4-placement-of-the-generation').
attempted_by(d11_e8_grading, claude).
checked_by(d11_e8_grading, claude, by_hand).
checked_by(d11_e8_grading, terra_6_1, by_hand).
checked_by(d11_e8_grading, sonnet_5_5, by_hand).

claim(d11_yukawa_brackets, proposition, conditional, "Proposition 4.5", "If the stated gradings are symmetries, the up-type Yukawa grades lie inside the C_3 sector and the other Yukawa triples use one field in each sector. The physical top mass requires further family or compactification data; in the exact SU(3) family triplet the one-Higgs family tensor is antisymmetric.").
source(d11_yukawa_brackets, 'lemmas/33_two_families_e8_placement.md', '5-yukawa-couplings-as-brackets').
depends(d11_yukawa_brackets, d11_e8_grading).
attempted_by(d11_yukawa_brackets, claude).
checked_by(d11_yukawa_brackets, claude, by_hand).
checked_by(d11_yukawa_brackets, terra_6_1, by_hand).
checked_by(d11_yukawa_brackets, sonnet_5_5, by_hand).

claim(d11_m2m5_is_j, no_go, proved, "Proposition 4.6", "In the specified aligned three-family embedding, a complex e8 automorphism preserving or inverting the family grading cannot exchange the top and neutrino blocks. The complex-linear Chevalley involution preserves both families; an antiunitary J requires an additional conjugation, and its identification with physical M2/M5 duality is a proposal. Escapes: automorphisms that neither preserve nor invert the family grading (d11_transposition, with four families), other embeddings or state spaces, dualities not given by such an automorphism.").
source(d11_m2m5_is_j, 'lemmas/33_two_families_e8_placement.md', '6-the-chevalley-involution-and-the-real-structure-j').
depends(d11_m2m5_is_j, d11_e8_grading).
attempted_by(d11_m2m5_is_j, claude).
checked_by(d11_m2m5_is_j, claude, by_hand).
checked_by(d11_m2m5_is_j, terra_6_1, by_hand).
checked_by(d11_m2m5_is_j, sonnet_5_5, by_hand).

claim(d11_nu_gravity, conjecture, conjectural, "Section 7 (proposal)", "The state nu^c is the gravitational state, which agrees with its placement in the gravity sector of e8 for t = +1/2 and selects that sign.").
source(d11_nu_gravity, 'lemmas/33_two_families_e8_placement.md', '7-agreement-with-files-02-and-03-and-the-finite-geometry').
depends(d11_nu_gravity, d11_e8_grading).
depends(d11_nu_gravity, d11_z6).
depends(d11_nu_gravity, d11_betti_y).
attempted_by(d11_nu_gravity, claude).

claim(d11_discrete_z3, claim, proved, "Remark, section 8", "For t = +1/2 the element s_M of the M-grading gives a discrete Z_3 symmetry that allows the Yukawa couplings, the Majorana mass and the Weinberg operator and forbids the mu term and the dimension-five proton-decay operators. A selection rule of the single element s_M, a symmetry only if the breaking of E6 commutes with it; the family grading would forbid (nu^c)^2, L L H_u H_u and L H_u.").
source(d11_discrete_z3, 'lemmas/33_two_families_e8_placement.md', '8-remark-a-discrete-symmetry-from-the-m-grading').
depends(d11_discrete_z3, d11_e8_grading).
attempted_by(d11_discrete_z3, claude).
checked_by(d11_discrete_z3, claude, by_hand).
checked_by(d11_discrete_z3, terra_6_1, by_hand).
checked_by(d11_discrete_z3, sonnet_5_5, by_hand).

%% ---------------------------------------------------------------- 05: the colour-family exchange
claim(d11_no_isometry, no_go, proved, "Proposition 5.1", "As configurations of E8 roots in the specified aligned three-family embedding, the two families of 84 have equal pair counts but are not isometric, so no element of W(E8) maps F1 onto F2 and no isometry of H_F maps the top block onto the neutrino block. Scope: one root per state, Euclidean isometries. Escapes: maps not linear on the roots, realizations of H_F in a larger group, a fourth family (d11_transposition), states spread over several roots.").
source(d11_no_isometry, 'lemmas/34_colour_family_exchange.md', 'proposition-51-the-two-families-of-84-are-not-isometric').
depends(d11_no_isometry, d11_blocks).
depends(d11_no_isometry, l21_counts).
attempted_by(d11_no_isometry, claude).
checked_by(d11_no_isometry, claude, by_hand).
checked_by(d11_no_isometry, claude, python("exploratory search of isometries and neighbour counts, exact fractions; rerun on 4 Nov 2026, not kept")).
checked_by(d11_no_isometry, terra_6_1, by_hand).
checked_by(d11_no_isometry, sonnet_5_5, python("96 roots rebuilt, degrees, pair counts, 12 slot choices")).

claim(d11_transposition, proposition, proved, "Proposition 5.2", "With four families (the 128 roots of the SO(16) spinor), M = -P is an involution in W(E8) that transposes Pati-Salam colour with family and maps the up-type quark of family 0 onto the neutrinos of families 1, 2, 3.").
source(d11_transposition, 'lemmas/34_colour_family_exchange.md', 'proposition-52-four-families-the-transposition-of-colour-and-family').
attempted_by(d11_transposition, claude).
checked_by(d11_transposition, claude, by_hand).
checked_by(d11_transposition, terra_6_1, by_hand).
checked_by(d11_transposition, sonnet_5_5, python("M = -P on all 240 roots")).

claim(d11_flip, proposition, conditional, "Proposition 5.3", "In the specified four-family finite geometry, a unitary colour-family identification makes the flip unitary and involutive; it commutes with gamma and J and conjugates the top Dirac block into the Dirac blocks of the other three neutrinos. The displayed Pati-Salam and Standard Model algebras are not flip-invariant.").
source(d11_flip, 'lemmas/34_colour_family_exchange.md', 'proposition-53-the-flip-in-a-four-family-finite-geometry').
depends(d11_flip, d11_transposition).
attempted_by(d11_flip, claude).
checked_by(d11_flip, claude, by_hand).
checked_by(d11_flip, terra_6_1, by_hand).
checked_by(d11_flip, sonnet_5_5, python("unitarity, F^2, commutation, conjugation of the blocks; F against M")).

claim(d11_two_heavy, conjecture, conjectural, "Readings 1-4 (proposals)", "Three families are the obstruction to the exchange, M exchanges the two heavy directions of the algebra chain, and the 128 of four families is 44 + 84 under Spin(9).").
source(d11_two_heavy, 'lemmas/34_colour_family_exchange.md', 'readings-proposals').
depends(d11_two_heavy, d11_transposition).
depends(d11_two_heavy, d11_no_isometry).
attempted_by(d11_two_heavy, claude).

claim(d11_misaligned, no_go, proved, "Proposition 5.4", "For none of the 192 assignments of the four types to three of the four family slots, aligned or misaligned, is there an isometry of R^8 mapping S - T onto S - N: S - N has degrees in {13, 17, 19, 20}, and each neutrino root of S - T has 16 or 22. Scope: one root slot per species, whole colour multiplets, Euclidean isometries. Escapes: zero modes of a nonsplit SU(4) bundle, maps without an isometric action on the roots.").
source(d11_misaligned, 'lemmas/34_colour_family_exchange.md', 'proposition-54-no-three-slot-assignment-admits-the-exchange').
depends(d11_misaligned, d11_no_isometry).
attempted_by(d11_misaligned, claude).
checked_by(d11_misaligned, claude, python("exhaustive neighbour counts over 192 slot assignments, exact integers; rerun on 4 Nov 2026, not kept")).
checked_by(d11_misaligned, terra_6_1, by_hand).
checked_by(d11_misaligned, sonnet_5_5, python("all 192 configurations rerun")).

claim(d11_four_slots, conjecture, conjectural, "Proposal 5.5", "If the families are zero modes of an SU(4) bundle rather than single fibre roots, Propositions 5.1 and 5.4 do not apply as stated. The index gives net chirality; exact zero-mode counts and a compatible Weyl action remain to be established.").
source(d11_four_slots, 'lemmas/34_colour_family_exchange.md', 'proposal-55-four-slots-three-zero-modes').
depends(d11_four_slots, d11_transposition).
attempted_by(d11_four_slots, claude).
checked_by(d11_four_slots, terra_6_1, by_hand).

%% ---------------------------------------------------------------- 06: the main point and the heterotic route
claim(d11_wilson_top, proposition, proved, "Proposition 6.1", "The SO(32) Wilson-line charged sector has 30 copies of the lemma-22 channel progressions; the light mass is a/R on 0 <= a <= 1/2. The physical field identification remains a proposal.").
source(d11_wilson_top, 'historical/11D/06_main_point_heterotic_route.md', '4-proposition-61-the-top-channel-as-an-so32-wilson-line').
depends(d11_wilson_top, l22_window).
depends(d11_wilson_top, l21_so30).
attempted_by(d11_wilson_top, claude).
checked_by(d11_wilson_top, claude, by_hand).
checked_by(d11_wilson_top, terra_6_1, by_hand).
checked_by(d11_wilson_top, sonnet_5_5, by_hand).
prior_work(d11_wilson_top, known, "Hosotani 1983 (momenta (n + q a)/R with a Wilson line); SO(32) -> SO(30) x U(1) Wilson line T-dual to fifteen D8-branes plus one displaced (hep-th/9711098, hep-th/0108135); the interval-circle equality is the circle form of lemma 25. The assignment of the top to the displaced brane was not found.").

claim(d11_heterotic_route, conjecture, conjectural, "Sections 2, 3 and 5 (proposals)", "The heterotic web with its regimes 9, 10 and 11 realizes the target: D_F as a Wilson line, lemma 21's SO(30) x SO(2) as fifteen D8-branes and one displaced, and the composite scalars as open strings on the stack.").
source(d11_heterotic_route, 'historical/11D/06_main_point_heterotic_route.md', '3-dictionary-proposal').
depends(d11_heterotic_route, d11_wilson_top).
depends(d11_heterotic_route, d11_circle).
attempted_by(d11_heterotic_route, claude).
checked_by(d11_heterotic_route, terra_6_1, by_hand).

%% ---------------------------------------------------------------- 07: dualities between 9 and 11
claim(d11_angle_interval, proposition, proved, "Proposition 7.1", "The signed channel spectrum has fundamental domain [0, pi/2], with doubly degenerate periodic and antiperiodic endpoint spectra; the lemma-22 window includes the periodic endpoint at theta = 0 and requires theta < pi/2.").
source(d11_angle_interval, 'lemmas/40_dualities_9_11.md', '3-proposition-71-the-angle-of-a-channel-lives-on-an-interval').
depends(d11_angle_interval, l22_window).
depends(d11_angle_interval, l23_wz).
attempted_by(d11_angle_interval, claude).
checked_by(d11_angle_interval, claude, by_hand).
checked_by(d11_angle_interval, terra_6_1, by_hand).
checked_by(d11_angle_interval, sonnet_5_5, by_hand).

claim(d11_far_wall, proposition, proved, "Proposition 7.2", "The SO(32) endpoint Wilson line has full centralizer S(O(30) x O(2)); the lemma-24 one-loop minimum is a = 1/2 under its stated hypotheses. The D8 interpretation remains a proposal.").
source(d11_far_wall, 'lemmas/40_dualities_9_11.md', '4-proposition-72-the-far-end-is-the-displaced-d8-brane-on-the-other-wall').
depends(d11_far_wall, d11_angle_interval).
depends(d11_far_wall, d11_wilson_top).
depends(d11_far_wall, l24_no_minimum).
attempted_by(d11_far_wall, claude).
checked_by(d11_far_wall, claude, by_hand).
checked_by(d11_far_wall, terra_6_1, by_hand).
checked_by(d11_far_wall, sonnet_5_5, by_hand).

claim(d11_far_wall_d0, proposition, reported, "Lemma 37, the far-wall electroweak group", "In the classical chamber 15 + 1 with the top's brane on the far wall, D0-state W bosons obey M_W R_h = (R_h^2 - 7/4)/2 and grow heavier with l; a neutral Z cannot be of this kind. Escapes: other chambers, W as a Wilson-line string, top's brane in the bulk.").
source(d11_far_wall_d0, 'lemmas/37_dilaton_and_second_scale.md', '').
attempted_by(d11_far_wall_d0, claude_opus_5_5).

claim(d11_torus_flux, proposition, conditional, "Proposition 7.3", "A doubled flux torus has KO-6 signs, a 2p-dimensional kernel and a generated M_p(C) corner. The displayed action is nonunital on the doubled space; adding a scalar summand yields a unital order-zero finite datum.").
source(d11_torus_flux, 'lemmas/40_dualities_9_11.md', '5-proposition-73-a-torus-with-flux-doubled-has-the-colour-form').
attempted_by(d11_torus_flux, claude).
checked_by(d11_torus_flux, claude, by_hand).
checked_by(d11_torus_flux, terra_6_1, by_hand).
checked_by(d11_torus_flux, sonnet_5_5, by_hand).
prior_work(d11_torus_flux, partial, "Berezin-Toeplitz quantization of the torus (fuzzy torus) is known; the KO-6 doubling with restricted algebra follows lemma 16").

claim(d11_duality_readings, conjecture, conjectural, "Sections 2, 4 (reading), 5 (reading), 6 (proposals and a known remark)", "The dualities between 9 and 11 give the finite geometry two orientifold walls with D_F as D8 positions, Landau levels of a torus with flux as towers, and stacks of D0-branes as the algebra, as proposals.").
source(d11_duality_readings, 'lemmas/40_dualities_9_11.md', '2-what-each-one-offers-the-finite-geometry').
depends(d11_duality_readings, d11_far_wall).
depends(d11_duality_readings, d11_torus_flux).
attempted_by(d11_duality_readings, claude).
checked_by(d11_duality_readings, terra_6_1, by_hand).
checked_by(d11_duality_readings, sonnet_5_5, by_hand).

%% ---------------------------------------------------------------- 08: the orientifold sign
claim(d11_orientifold_sign, proposition, proved, "Proposition 8.1", "The descended antiunitary j with j^2 = s gives O(n) or USp(n) as its unitary commutant on each eigenspace of d^2. Preservation of d, the algebra and physical Chan-Paton data requires further conditions.").
source(d11_orientifold_sign, 'lemmas/35_orientifold_sign.md', '2-proposition-81-the-factorization-sign-fixes-orthogonal-or-symplectic-symmetry').
depends(d11_orientifold_sign, l06_factorization).
attempted_by(d11_orientifold_sign, claude).
checked_by(d11_orientifold_sign, claude, by_hand).
checked_by(d11_orientifold_sign, terra_6_1, by_hand).
checked_by(d11_orientifold_sign, sonnet_5_5, by_hand).

claim(d11_wall_multiplicity, proposition, proved, "Proposition 8.2", "For k channels, the signed eigenvalue theta/l has multiplicity k in the interior and 2k at the endpoints; the lowest absolute eigenvalue has multiplicities 2k, 2k and 4k at interior, zero and pi/2 respectively.").
source(d11_wall_multiplicity, 'lemmas/35_orientifold_sign.md', '3-proposition-82-wall-channels-come-with-doubled-multiplicity').
depends(d11_wall_multiplicity, d11_angle_interval).
attempted_by(d11_wall_multiplicity, claude).
checked_by(d11_wall_multiplicity, claude, by_hand).
checked_by(d11_wall_multiplicity, terra_6_1, by_hand).
checked_by(d11_wall_multiplicity, sonnet_5_5, by_hand).

claim(d11_e_walls, conjecture, conjectural, "Remark 8.3", "The wall slope arithmetic is conditional on the recalled type I' rule; enhancements require tuned coupling, and 7 + 7 needs two bulk positions summing to L. The E_2 physical electroweak identification remains open.").
source(d11_e_walls, 'lemmas/35_orientifold_sign.md', '4-remark-83-e8-walls-from-15--1-conditional').
depends(d11_e_walls, d11_heterotic_route).
depends(d11_e_walls, d11_far_wall).
attempted_by(d11_e_walls, claude).
checked_by(d11_e_walls, terra_6_1, by_hand).
checked_by(d11_e_walls, sonnet_5_5, by_hand).

claim(d11_orientifold_reading, conjecture, conjectural, "Readings of sections 2 and 3", "The odd factorizations of labels 11 and 9 have the symmetry types of O^- and O^+ orientifold planes, and wall channels carry the Chan-Paton counts of D8-branes on the planes.").
source(d11_orientifold_reading, 'lemmas/35_orientifold_sign.md', '2-proposition-81-the-factorization-sign-fixes-orthogonal-or-symplectic-symmetry').
depends(d11_orientifold_reading, d11_orientifold_sign).
depends(d11_orientifold_reading, d11_wall_multiplicity).
attempted_by(d11_orientifold_reading, claude).

%% ---------------------------------------------------------------- 09: the dilaton as a spectral function, SO(32) of the EPJC paper
claim(d11_dilaton_spectral, proposition, conditional, "Proposition 9.1", "Given the slope rule of Polchinski-Witten and sixteen selected channels, z(L) = z(0) - c (8L - sum x_k) exactly in the positions; the reading as a trace of a function of l |D_F| over that channel space holds for constant z, and in general through theta_k = (pi/2) W(x_k)/W(L) (lemma 37, Proposition 10.1). The full physical trace has additional multiplicities.").
source(d11_dilaton_spectral, 'lemmas/36_dilaton_spectral_and_so32.md', '2-proposition-91-the-type-i-coupling-function-is-a-trace-of-a-function-of-the-finite-dirac-operator').
depends(d11_dilaton_spectral, d11_angle_interval).
depends(d11_dilaton_spectral, d11_angle_map).
depends(d11_dilaton_spectral, d11_e_walls).
attempted_by(d11_dilaton_spectral, claude).
checked_by(d11_dilaton_spectral, claude, by_hand).
checked_by(d11_dilaton_spectral, terra_6_1, by_hand).
checked_by(d11_dilaton_spectral, sonnet_5_5, by_hand).

claim(d11_diquark_strings, proposition, conditional, "Proposition 9.2", "The antitriplet counts are (6, 6, 3) in the antisymmetric block and (3, 6, 1) in the symmetric block; the single-line antisymmetric component vanishes. The orientifold projections and physical string identification are conditional.").
source(d11_diquark_strings, 'lemmas/36_dilaton_spectral_and_so32.md', '3-proposition-92-diquarks-as-strings-between-the-stack-and-its-image').
depends(d11_diquark_strings, l21_so30).
depends(d11_diquark_strings, d11_wilson_top).
attempted_by(d11_diquark_strings, claude).
checked_by(d11_diquark_strings, claude, by_hand).
checked_by(d11_diquark_strings, terra_6_1, by_hand).
checked_by(d11_diquark_strings, sonnet_5_5, by_hand).

claim(d11_orientifold_scalars, conjecture, conjectural, "Reading of section 3 (proposal)", "The seesaw sign of Proposition 8.1 and the scalar counts of Proposition 9.2 select the same orientifold type, O8^-.").
source(d11_orientifold_scalars, 'lemmas/36_dilaton_spectral_and_so32.md', '3-proposition-92-diquarks-as-strings-between-the-stack-and-its-image').
depends(d11_orientifold_scalars, d11_diquark_strings).
depends(d11_orientifold_scalars, d11_orientifold_sign).
attempted_by(d11_orientifold_scalars, claude).

claim(d11_so32_comparison, claim, proved, "Section 1 (comparison with the full text)", "Comparison with A. Rivero, Eur. Phys. J. C 84 (2024) 1058 (arXiv:2407.05397), read from the LaTeX source on 4 Nov 2026. The diquark counts (6, 6, 3) and the meson counts (6, 6, 12 neutral, one singlet left over) agree with lemma 21 and Proposition 9.2. The paper has colour singlets only for mesons, no sextet counts, no SO(2) for the top and no D-branes; the top is favoured, not derived, and the postulates make the non-binding quark up-type. Its footnote has the 84 + 12 split and SU(9) for M2 and M5, and its abstract specifies a chiral +4/3 quark per generation.").
source(d11_so32_comparison, 'lemmas/36_dilaton_spectral_and_so32.md', '1-the-so32-of-a-rivero-eur-phys-j-c-84-2024-1058-arxiv240705397').
depends(d11_so32_comparison, l21_so30).
depends(d11_so32_comparison, d11_heterotic_route).
attempted_by(d11_so32_comparison, claude).
checked_by(d11_so32_comparison, claude, by_hand).
checked_by(d11_so32_comparison, sonnet_5_5, by_hand).
prior_work(d11_so32_comparison, known, "The chain SU(16) x U(1) to SU(5) x SU(3), the counts (6, 6, 3) and 24, the elephant rule and the 84 + 12 and SU(9) footnote are in the EPJC paper; the type I-prime realization (the top as a displaced D8-brane, the 30 as Chan-Paton labels on an O8^- wall) is not.").

claim(d11_so32_algebra, proposition, proved, "Section 1", "Under SU(16) x U(1), the complex SO(32) adjoint is 120 + 120bar + 255 + 1; under SU(5) x SU(3), the 105 contains (15, 3bar) + (10, 6). Matching these representations does not identify physical composites.").
source(d11_so32_algebra, 'lemmas/36_dilaton_spectral_and_so32.md', '1-the-so32-of-a-rivero-eur-phys-j-c-84-2024-1058-arxiv240705397').
depends(d11_so32_algebra, d11_diquark_strings).
attempted_by(d11_so32_algebra, claude).
checked_by(d11_so32_algebra, claude, by_hand).
checked_by(d11_so32_algebra, terra_6_1, by_hand).
checked_by(d11_so32_algebra, sonnet_5_5, by_hand).

claim(d11_real_structure_diquarks, no_go, proved, "Proposition 9.3", "For an antiunitary J exchanging V and Vbar and a Hermitian J-compatible X, the particle-antiparticle block obeys B = eps eps' B^T. For KO labels 9, 10, 11 the sign is +1, excluding nonzero antisymmetric blocks within one multiplet; the algebra, grading and order conditions select a subspace of S^2 V. Escapes: connection components along a circle or interval (lemma 38), blocks between two distinct multiplets, derivative couplings, other real structures or signs.").
source(d11_real_structure_diquarks, 'lemmas/36_dilaton_spectral_and_so32.md', '4-proposition-93-the-real-structure-decides-between-the-two-diquark-counts').
depends(d11_real_structure_diquarks, d11_diquark_strings).
depends(d11_real_structure_diquarks, l06_factorization).
depends(d11_real_structure_diquarks, l21_so30).
depends(d11_real_structure_diquarks, d11_wilson_top).
attempted_by(d11_real_structure_diquarks, claude).
checked_by(d11_real_structure_diquarks, claude, by_hand).
checked_by(d11_real_structure_diquarks, terra_6_1, by_hand).
checked_by(d11_real_structure_diquarks, sonnet_5_5, by_hand).

claim(d11_dp_walls, conjecture, conjectural, "Section 5, item 1", "The E-type wall and local del Pezzo correspondence is conditional on the recalled dualities. On dP_1 every class orthogonal to K has square -8a^2, so there is no root, while R_1 - R_2 on P^1 x P^1 has square -2; the empty E_1 wall is assigned to P^1 x P^1, and dP_1 gives tilde E_1. dP_2 has the expected A_1 root.").
source(d11_dp_walls, 'lemmas/36_dilaton_spectral_and_so32.md', '5-two-more-dualities-between-9-and-11-recalled-proposals').
depends(d11_dp_walls, d11_e_walls).
attempted_by(d11_dp_walls, claude).
checked_by(d11_dp_walls, terra_6_1, by_hand).
checked_by(d11_dp_walls, sonnet_5_5, by_hand).

claim(d11_transposition_tduality, conjecture, conjectural, "Section 5, item 2", "The colour-family Weyl transposition conjugates an E8 holonomy and is a Narain lattice automorphism. An exchange relative to fixed physical structures requires compatibility with the full background.").
source(d11_transposition_tduality, 'lemmas/36_dilaton_spectral_and_so32.md', '5-two-more-dualities-between-9-and-11-recalled-proposals').
depends(d11_transposition_tduality, d11_transposition).
attempted_by(d11_transposition_tduality, claude).
checked_by(d11_transposition_tduality, terra_6_1, by_hand).
checked_by(d11_transposition_tduality, sonnet_5_5, by_hand).

%% ---------------------------------------------------------------- strategy
%% The strategy fact of T14 is in ../ledger.pl; both lines address it.
addresses(t14, d11_circle).  addresses(t14, d11_m_circle).  addresses(t14, d11_casimir).  addresses(t14, d11_scale_free).
addresses(t14, a11_joint_limit).  addresses(t14, a11_localized).
addresses(t14, d11_quotient).  addresses(t14, d11_unique).  addresses(t14, d11_topology).  addresses(t14, d11_z6).
addresses(t14, d11_flux_nogo).  addresses(t14, d11_flux_fit).
addresses(t14, d11_betti_y).  addresses(t14, d11_fock).  addresses(t14, d11_fock_branes).  addresses(t14, d11_higgs_m2).
addresses(t14, d11_ads5).  addresses(t14, d11_two_completions).  addresses(t14, d11_colour84).  addresses(t14, d11_kk_triality).
addresses(t12, d11_colour84).  addresses(t12, d11_two_completions).  addresses(t11, d11_circle).
addresses(t14, d11_blocks).  addresses(t14, d11_colour_families).  addresses(t14, d11_e8_grading).  addresses(t14, d11_yukawa_brackets).  addresses(t14, d11_m2m5_is_j).  addresses(t14, d11_nu_gravity).  addresses(t14, d11_discrete_z3).
addresses(t12, d11_blocks).  addresses(t12, d11_m2m5_is_j).

%% ---------------------------------------------------------------- 05, reading 3b (4 Nov 2026, on master)
claim(d11_spin9_colour, no_go, proved, "Reading 3b (b)", "The regular colour SU(3) of the root table lies in no Spin(9) in SO(16) with 128 -> 44 + 84: the vector 16 is 3 + 3bar + 10 (1) under colour, and the Spin(9) spinor restricted to SU(3) in Spin(9) is 16 (1), 2 (3 + 3bar) + 4 (1) or 8 + 8. The stabilizer of the split in so(16) is spin(9), so the split 44 + 84 is not colour-covariant, and the fit 44 = 32 + 12 of the four-family count is numerical. Scope: this colour embedding and this class; escapes: other embeddings, non-equivariant identifications.").
source(d11_spin9_colour, 'lemmas/34_colour_family_exchange.md', 'readings-proposals').
depends(d11_spin9_colour, d11_colour84).
attempted_by(d11_spin9_colour, claude_opus_5_5).
checked_by(d11_spin9_colour, claude_opus_5_5, by_hand).
checked_by(d11_spin9_colour, sonnet_5_5, by_hand).
claim(d11_44_sets, proposition, proved, "Reading 3b (b), strengthening", "No isometry of R^8 maps the 44 roots of (fourth family + top block) onto those of (fourth family + neutrino block): up to family permutations the degree multisets are {10^16, 12^12, 13^16} and {10^24, 13^16, 16^4}. Scope: one root per state, four family slots, Euclidean isometries. Escapes: maps not linear on the roots, larger groups, states spread over several roots, as zero modes of an SU(4) bundle.").
source(d11_44_sets, 'lemmas/34_colour_family_exchange.md', 'readings-proposals').
depends(d11_44_sets, d11_no_isometry).
attempted_by(d11_44_sets, sonnet_5_5).
checked_by(d11_44_sets, sonnet_5_5, python("degree multisets over W(D8) and family permutations, exact integers, not kept")).
checked_by(d11_44_sets, codex_gpt6, by_hand).  % Counted from the live neighbour table, lemma 34, 18 Nov 2026.
outside_referee(d11_44_sets, "The earlier report on Proposition 5.6 did not cover the sets of 44. The independent count from the neighbour table is in lemma 34, 18 Nov 2026.").
claim(d11_spin9_conjugate, proposition, proved, "Proposition 5.6 and Reading 3b (c)", "The so(9) fixed by the Chevalley involution theta on sl(9) (lemma 33) is conjugate in E8 to the Spin(9) of reading 3, with k = so(9) + 84 and p = 44 + 84, the 44 = p cap sl(9) in the gravity sector and the two 84 the graphs x +- theta x of Lambda^3 C^9; involutions of e8 with a 120-dimensional fixed algebra form one class, and the spinor embeddings with 128 -> 44 + 84 one class under Spin(16)/Z_2; inside E8 both subgroups are SO(9), and the class with the irreducible 128 is Spin(9).").
source(d11_spin9_conjugate, 'lemmas/34_colour_family_exchange.md', 'readings-proposals').
attempted_by(d11_spin9_conjugate, sonnet_5_5).
checked_by(d11_spin9_conjugate, sonnet_5_5, by_hand).
checked_by(d11_spin9_conjugate, claude_opus_5_5, python("weight-multiset branchings of 248 under the three so(9) classes and their Dynkin indices, exact fractions")).  % the referee also wrote the proof, Proposition 5.6 of lemma 34
addresses(t14, d11_spin9_colour).  addresses(t14, d11_44_sets).  addresses(t14, d11_spin9_conjugate).
addresses(t14, d11_no_isometry).  addresses(t14, d11_transposition).  addresses(t14, d11_two_heavy).
addresses(t12, d11_no_isometry).  addresses(t14, d11_flip).  addresses(t12, d11_transposition).
addresses(t14, d11_misaligned).  addresses(t14, d11_four_slots).  addresses(t14, d11_wilson_top).  addresses(t14, d11_heterotic_route).
addresses(t12, d11_heterotic_route).
addresses(t14, d11_angle_interval).  addresses(t14, d11_far_wall).  addresses(t14, d11_torus_flux).  addresses(t14, d11_duality_readings).
addresses(t12, d11_far_wall).  addresses(t0, d11_torus_flux).
addresses(t14, d11_orientifold_sign).  addresses(t14, d11_wall_multiplicity).  addresses(t14, d11_e_walls).  addresses(t14, d11_orientifold_reading).
addresses(t2c, d11_orientifold_sign).
addresses(t14, d11_dilaton_spectral).  addresses(t14, d11_diquark_strings).  addresses(t14, d11_orientifold_scalars).  addresses(t14, d11_so32_comparison).  addresses(t14, d11_so32_algebra).  addresses(t14, d11_dp_walls).  addresses(t14, d11_transposition_tduality).
addresses(t2c, d11_orientifold_scalars).
addresses(t14, d11_real_structure_diquarks).

%% ---------------------------------------------------------------- 10, 11: dilaton test and SO(30) fluctuations (Claude Opus 5.5, unrefereed)
claim(d11_angle_map, proposition, proved, "Proposition 10.1", "The Wilson-line angle of a D8-brane is theta = (pi/2) W(x)/W(L), W = int z^(-1/3) dx; the linear dictionary of Proposition 9.1 holds as a function of every position only for constant z, and asymptotically for large R.").
source(d11_angle_map, 'lemmas/37_dilaton_and_second_scale.md', '').
attempted_by(d11_angle_map, claude_opus_5_5).
checked_by(d11_angle_map, claude_opus_5_5, by_hand).
checked_by(d11_angle_map, sonnet_5_5, by_hand).
checked_by(d11_angle_map, terra_6_1, by_hand).  % 5 Nov 2026: sources reread; the qualification of exactly-when added
addresses(t14, d11_angle_map).
claim(d11_romans, proposition, proved, "Proposition 10.4", "On a segment with N != 8, proper length is linear in the inverse coupling, so the classical 15 + 1 profile has no region both strongly coupled and resolved at the formal local scale g^(1/3) l_s; no eleven-dimensional lift is established for the massive background. Scope: the classical profile, uncontrolled where g is of order one. Escapes: other chambers (8 + 8 removes the Romans mass), a controlled description at strong coupling.").
source(d11_romans, 'lemmas/37_dilaton_and_second_scale.md', '').
attempted_by(d11_romans, claude_opus_5_5).
checked_by(d11_romans, claude_opus_5_5, by_hand).
checked_by(d11_romans, sonnet_5_5, by_hand).
checked_by(d11_romans, terra_6_1, by_hand).  % 5 Nov 2026: coefficient and bound confirmed; orientation, N = 8 and the formal eleven-dimensional scale amended
addresses(t14, d11_romans).
claim(d11_gradient, proposition, proved, "Propositions 10.5, 10.6", "In scope (a regular joint expansion in theta and alpha'/l^2 around the flat family): the relative profile variation is at most 16 pi/B = 6/R^2 + O(R^-4) at large R. A stationary joint branch requires a_0 = 0. If V(0,l) vanishes for every l, it also requires b = 0. With only a_0 = a_1 = 0, G_0 = -theta^2, G_1 = 0, G_2 = c > 0 gives a strict joint minimum at l^6 = 4c (alpha')^2/m^2; 8 pi^2 a_0 = (3 zeta(5)/16)(4 n_D' - 3 (n_i - (15/16) n_h) - n_s - 5 n_g), with n_i = 16, n_h = 9 for sp(2) + su(4). Escapes: a dilaton potential (string tree level, tadpoles, no supersymmetry), another relation between l and the four-dimensional Planck mass, wall-localized dynamics, chambers other than 15 + 1.").
source(d11_gradient, 'lemmas/37_dilaton_and_second_scale.md', '').
attempted_by(d11_gradient, claude_opus_5_5).
checked_by(d11_gradient, claude_opus_5_5, by_hand).
checked_by(d11_gradient, sonnet_5_5, by_hand).
checked_by(d11_gradient, terra_6_1, python("A_0 = 32.9184, the sample radius and the stationary angles in SciPy; the error in Proposition 10.6, item 3, found with the counterexample at b = 0")).  % 5 Nov 2026
addresses(t14, d11_gradient).
claim(d11_so30_block, proposition, proved, "Propositions 11.1, 11.2", "on the massless block for s = +1, O(30) is the full unitary commutant of j and SO(30) its identity component, with Lie algebra so(30) = u(15) + (Lambda^2 V)_R, and the fluctuation along the interval is an so(30) connection with antisymmetric block.").
source(d11_so30_block, 'lemmas/38_so30_fluctuations.md', '').
attempted_by(d11_so30_block, claude_opus_5_5).
checked_by(d11_so30_block, claude_opus_5_5, by_hand).
checked_by(d11_so30_block, sonnet_5_5, by_hand).
checked_by(d11_so30_block, terra_6_1, by_hand).  % 5 Nov 2026: blocks and counts confirmed; real-vector-space decomposition; nonunital representation noted
addresses(t14, d11_so30_block).
claim(d11_so30_zero, theorem, proved, "Theorem 11.3", "Under a five-dimensional Yang-Mills action at trivial background, with the gauge action from a unital completion of the corner representation, the tree-level interval scalars form (k_0 + k_l)^perp and vectors k_0 cap k_l. A full wall removes the scalars. Two U(15) walls give the underlying real space of Lambda^2 V (210 real) and u(15) vectors (225 real). Mixed-parity directions give neither zero mode.").
source(d11_so30_zero, 'lemmas/38_so30_fluctuations.md', '').
attempted_by(d11_so30_zero, claude_opus_5_5).
checked_by(d11_so30_zero, claude_opus_5_5, by_hand).
checked_by(d11_so30_zero, sonnet_5_5, by_hand).
checked_by(d11_so30_zero, terra_6_1, by_hand).  % 5 Nov 2026: zero-mode calculation confirmed once the gauge action and the boundary problem are specified; the corner representation alone supplies no gauge group; counts 210 and 225
addresses(t14, d11_so30_zero).
claim(d11_shadow, proposition, proved, "Proposition 11.4", "The compression of a constant interval connection to the window acts by B_ij -> -((1 - cos(l(m_i - m_j)))/(l(m_i - m_j))) B_ij, mapping (S^2 5, 3bar) onto (Lambda^2 5, 3bar) as vector spaces, counts (3, 6, 1); the unital completion realizes the perturbation as a real inner fluctuation even at nonzero mass, with explicit one-form coefficients.").
source(d11_shadow, 'lemmas/38_so30_fluctuations.md', '').
attempted_by(d11_shadow, claude_opus_5_5).
checked_by(d11_shadow, claude_opus_5_5, by_hand).
checked_by(d11_shadow, sonnet_5_5, by_hand).
checked_by(d11_shadow, terra_6_1, by_hand).  % 5 Nov 2026: compression identity confirmed; the perturbation is not an inner one-form of the nonunital corner algebra at nonzero mass
addresses(t14, d11_shadow).
