# Quark mass phases and the magnetic period of the compact weak solution

At fixed positive quark masses, vary the constant pseudoscalar source of one ordinary mass eigenstate. Hold the weak geometry and short-distance matching fixed. Compare the topological response before and after the physical phases relax. We also compute the displacement of a gauge-invariant tensor period and the coupling carried by that displacement. The two finite weak solutions at $1/L=500$ GeV have magnetic phase radii within $0.2\%$ of one another, yet their electron vertices differ by a factor $4.98$. This changes which solution passes the reactor comparison of Result 85.

## Constant sources and the equilibrium period

Use renormalized QCD with a consistent common mass and density convention, positive clamped susceptibility $\chi$, and a smooth CP-conserving minimum. The source $p_i$ enters in quadrature with the local ordinary mass, giving the complex coefficient $m_i+i p_i$ in its real mass frame. It leaves the mirror determinant and other potentials fixed. The invariant external source is $s=\theta+\sum_i\arctan(p_i/m_i)$. A modulus $\sqrt{m_i^2+p_i^2}$ has zero first derivative at the origin. These are constant backgrounds. The source convention and its normalized inverse-mass spectrum are given in §2 of *Testing the Pion-Normalized Inverse Down-Quark Koide Relation* (November 2026). The anomalous phase rotation and screening by a dynamical axion are established QCD mechanisms. [Local source conventions](https://arxiv.org/abs/hep-ph/0007101) · [Axion screening](https://arxiv.org/abs/hep-th/0507215)

**Proposition 110.1.** With the root-independent mirror gap and colour descent of 85.1, the constant quadratic energy of the two physical angles $x=(u,v)^T$ is
$$
 \tfrac12\chi(s+q^T x)^2+\tfrac12 x^T Bx,\qquad q=(3,-t)^T.
$$
Here $B$ is a source-independent pinning Hessian at a simultaneous minimum. With both angles clamped, $R_i=\partial_\theta\partial_{p_i}E=\chi/m_i$. With both relaxed, $R_i=\chi_{\rm rel}/m_i$. If some $h\in\ker B$ has $q^Th\ne0$, then $\chi_{\rm rel}=0$. Otherwise
$$
 \chi_{\rm rel}=\left[\chi^{-1}+q^T B^+q\right]^{-1}.
$$
The formula on a clamped subspace uses the restrictions of $q$ and $B$ to the allowed motions. Clamping $v$ still leaves the charge-three direction available. Clamping $u$ leaves screening by $v$ exactly when $t\ne0$ in the absence of other potentials. The superscript $+$ denotes inversion on the range.

*Proof.* The QCD determinant and threshold calculation gives the first term. For the quadratic response one can keep $Bx=0$ and $s+q^Tx=0$ along a charged null direction of the Hessian. Higher-order pinning in that direction can leave a finite-source dependence. Exact screening along the finite circuit below uses a genuinely unbroken magnetic shift in the non-QCD potential. Otherwise minimizing over the range gives $Bx=-q\chi(s+q^Tx)$ and the displayed curvature. Uncharged zero modes drop out. Only $s$ contributes at mixed order in the aligned source. When $\chi_{\rm rel}>0$, normalizing any triple by its geometric mean gives $(m_1m_2m_3)^{1/3}/m_i$. Exact screening gives three zeros and the normalized triple is undefined. Normalizing along a specified positive-pinning limit still gives the inverse-mass shape. An exactly massless ordinary quark removes the strong angle and lies outside this positive-mass normalization. $\square$

For the unit electric surface of 86 the term $-\kappa_2\cos(u+\delta_2)$ fixes $u$. If $t\ne0$, each local branch of simultaneous minima obeys $\partial_s u=0$ and $\partial_s v=1/t$ for every $\kappa_2>0$. Continuing $s$ by $2\pi$ permutes the $|t|$ branches over the selected QCD minimum when $|t|>1$. For $t=0$ the two terms compete along $u$ and $\chi_{\rm rel}^{-1}=\chi^{-1}+9/\kappa_2$ at an aligned minimum. With both of 86's independent positive surface curvatures, $\kappa_2$ on $u$ and $\kappa_4$ on $w=2u-v$, we obtain
$$
 \chi_{\rm rel}^{-1}=\chi^{-1}+(3-2t)^2/\kappa_2+t^2/\kappa_4.
$$
This follows by writing $q^T x=(3-2t)u+t w$. The integers in this formula refer to the charge-four period of 85–86. [Phase lattice and thresholds](https://github.com/arivero/conneskk/blob/master/results/85_root_phase_and_the_qcd_axion.md) · [Two surface insertions](https://github.com/arivero/conneskk/blob/master/results/86_wrapped_string_and_the_two_weak_roots.md)

**Corollary 110.2.** In the minimal charge-fourteen tensor completion of 90.2 the invariant coordinates are $u=\alpha-\theta_e$ and $v_m=\theta_m-7\theta_e$. Its colour instanton fixes $\Theta=s+3u+v_m$, up to constants. Assume the nonzero unit electric harmonic and no other shift breaking. At each simultaneous minimum,
$$
 \frac{\partial u}{\partial p_i}=0,\qquad
 m_i\frac{\partial v_m}{\partial p_i}=-1,\qquad
 R_i^{\rm rel}=0 .
$$
Indeed $u$ stays at its surface minimum and $\Theta$ stays at its QCD minimum. The degree-one angle map makes $v_m$ wind once negatively around a $2\pi$ circuit in $\theta$. The local response can equivalently be measured by the change of the phase of $e^{iv_m}$. Its absolute values retain the inverse-mass triple with a coefficient fixed by the integral colour charge. The wrapped-surface prefactor cancels. Down-type selection, the pion normalization and the charged-lepton trace are independent inputs. The result uses matched four-dimensional QCD. Obtaining that vacuum energy directly on the closed compact backgrounds of 108.3 requires the appropriate magnetic source or boundary flux. [Integral tensor descent](https://github.com/arivero/conneskk/blob/master/results/90_a_tensor_completion_without_light_mirrors.md) · [Compact instanton domain](https://github.com/arivero/conneskk/blob/master/results/108_hopf_global_flux_and_anomaly_domain.md)

For a mirror mass supplied by the opposite-chirality conjugate of the same roots, integrating out the mirrors cancels $3\alpha$. With minimal paired descent and no independent gluonic angle, $q=0$, and relaxing the phases preserves the ordinary-source $R_i=\chi/m_i$ at matched thresholds. Applying the same source to the conjugate mirror Yukawa as well would change the determinant derivative. Changing the external operator also matters within a given completion. For example, in the ordinary local mass frame take $m_i+i p_i e^{i k_i^Tx}$ with an integral character $k_i$ at an origin with $k_i^Tx=0$. The linear source changes the modulus by $-p_i k_i^Tx$. If $x_\theta$ is the equilibrium phase derivative at zero source, the mixed response acquires $-(\partial E_{\rm QCD}/\partial m_i)k_i^T x_\theta$ in addition to $\chi_{\rm rel}/m_i$. This follows by differentiating the minimized energy first in $p_i$. It gives a concrete flavour-dependent correction for an independently dressed probe on an isolated branch. [Mirror and ordinary anomaly](https://github.com/arivero/conneskk/blob/master/results/80_axion_and_a_confining_mirror_sector.md)

## The kinetic cost of magnetic compensation

Take the equal-root near-round reduction of 85, now with tensor charges $2,14$. Put $a=v_F^2/4$, $e=f_e^2$, $b=f_m^2$ and $D=a+e+49b$. The kinetic form before minimizing the vortex connection is $a(du+y)^2+e y^2+b(dv_m+7y)^2$, with $y=d\theta_e-2A_v$. In the static branch of Corollary 110.2, $du=0$ and $dv_m=-ds$. Minimization gives the geometric gradient energy $F_m^2(\partial s)^2/2$ and a vortex connection $A_v=7b\,dv_m/(2D)$ in the gauge $\theta_e=0$. Hence
$$
 F_m^2=\frac{b(a+e)}{D},\qquad
 \frac{g_{mf}}{m_f}=-\frac{7b}{2D F_m}.
$$
The vertex uses the minimal chiral lifts with $N_R-N_L=-1$. Our signed coefficient multiplies $(\partial_\mu a_{\rm can}/2)\,(g_{mf}/m_f)\,\bar f\gamma^\mu\gamma_5 f$ for the canonically normalized field $a_{\rm can}$. Integrating by parts gives $-i g_{mf} a_{\rm can}\bar f\gamma_5 f$ in the mass term; the experimental comparison uses absolute couplings. Both material mass phases stay fixed in this gauge. These are the radius and signed axial vertex for the coordinate increasing with $v_m$. In the hierarchy where the electric surface mode is much heavier than the QCD pole, they also give the light mass eigenstate's coefficients with $m_a^2 F_m^2=\chi$ to leading order. Following the static minimum only requires positive surface curvature. For a finite surface mass the pole eigenvectors follow the generalized Hessian with both entries retained.

**Finite geometry calculation.** Use the two fitted polar solutions of 92 and keep every neutral profile in its Galerkin basis. In its notation the magnetic row is
$$
 R_m=P_m'+\gamma_m(\Phi_m-4R)U'-112\gamma_m A' Z .
$$
Keeping $u=0$ adds $h f^2\,dv_m$ to this row, where $h=f_m/\sqrt{CV}=8\gamma_m/D_b$, and the scalar product is $\langle r_1,r_2\rangle=\int r_1 r_2\,dt/(D_b f^2)$ for the metric profile $f^2$. Thus $\|f^2\|=1$. The endpoints of $P_m$ vanish and the photon row annihilates the source. Its pairing with a constant vortex field is $-14 f_m^2$ in physical units since $\int A' dt=1$. This checks the sign and normalization against the integral charge.

Denote the dimensionless neutral mass form on the photon quotient by $H$. Let $B_j=h\langle f^2,R_m(e_j)\rangle$ for its basis vectors $e_j$. For an imposed unit gradient the minimizing profile is $X=-H^{-1}B$, giving
$$
 F_m^2=f_m^2+CV B^TX,\qquad
 \frac{g_{mf}}{m_f}=\frac{(j_{f,R}-j_{f,L})X}{F_m}.
$$
The currents are the normalized chiral wavefunction integrals of 78 and 92. Left and right have equal electric charge, so the vertex descends to the photon quotient. This calculation includes the induced nonconstant weak and tensor profiles, with the original approximation of isolated chiral spinors. [Finite neutral pencil](https://github.com/arivero/conneskk/blob/master/results/92_finite_electric_and_magnetic_tensor_match.md) · [Reproduction script](https://github.com/arivero/conneskk/blob/master/paper/magnetic_period_response.py)

| Quantity at $1/L=500$ GeV | Lower $f_e/(7f_m)$ | Higher $f_e/(7f_m)$ |
|:--|--:|--:|
| $f_e/(7f_m)$ | 0.44525 | 2.22747 |
| $F_m$ in GeV | 165.6680 | 165.9560 |
| $g_{me}/m_e$ in $\mathrm{GeV}^{-1}$ | $-3.59262\,10^{-4}$ | $-7.20840\,10^{-5}$ |
| $g_{mu}/m_u$ in $\mathrm{GeV}^{-1}$ | $-3.59260\,10^{-4}$ | $-7.20836\,10^{-5}$ |
| $g_{md}/m_d$ in $\mathrm{GeV}^{-1}$ | $-3.59258\,10^{-4}$ | $-7.20832\,10^{-5}$ |
| Light mass in keV, strong electric pin | 34.35 | 34.29 |
| $\lvert g_{aNN}^{(1)} g_{ae}\rvert$, central matching | $2.34\,10^{-10}$ | $4.69\,10^{-11}$ |

The signed electron vertices and radii agree to the shown precision at Galerkin degrees 6, 8 and 12. At fixed $v_A^2=4e+196b$ with $a\ll e$, $F_m^2$ is proportional to $\lambda^2/(1+\lambda^2)^2$ for $\lambda=f_e/(7f_m)$. This is invariant under $\lambda\mapsto1/\lambda$. The connection in the fermion vertex carries an additional factor $1/(1+\lambda^2)$. The fitted branch ratios are nearly reciprocal, which explains how nearly equal masses can have very different couplings.

Use $\chi^{1/4}=75.44$ MeV as in 85, the ordinary isovector matching $C_p-C_n=-0.45+1.27(c_u^0-c_d^0)$ at central values and $g_{aNN}^{(1)}=m_N(C_p-C_n)/(2F_m)$. The direct up-down difference has magnitude below $4\,10^{-7}$ in dimensionless $c_q^0$ units on either branch. TEXONO gives $|g_{aNN}^{(1)}g_{ae}|<1.3\,10^{-10}$ at 90% confidence from the isovector capture line and Compton conversion. With standard nucleon matching and negligible attenuation or decay over 28 m, the central lower-ratio benchmark exceeds this limit by a factor 1.80. The higher-ratio benchmark is below it by a factor 2.77. This reuses the established reactor observable for two different parent solutions. For thermal contact the comparison below also tests the higher branch. Unknown extra isovector interactions, extra decays, and significant phase mixing require their own comparison. [QCD susceptibility](https://arxiv.org/pdf/1812.01008v2#page=10) · [Nucleon matching, Eqs. (50)–(51)](https://arxiv.org/pdf/1511.02867#page=19) · [TEXONO, Eqs. (30)–(31)](https://arxiv.org/pdf/hep-ex/0609001#page=8)

## Electromagnetic descent and thermal contact

**Proposition 110.3 (1 January 2027, [question 46](https://github.com/arivero/conneskk/issues/46)).** Keep the minimal couplings and the root-independent heavy thresholds of 90.2 and 110.2, with no additional invariant period coupling to photons. Vary $v_m$ at fixed $u$. The magnetic direction has $E/N=2/3$ on both branches.

**Proof.** Denote the electromagnetic first Chern class in unit-charge normalization by $f$. On the photon background $x=f/6$, $c_2(W)=-f^2/4$ from the two weights $\pm1/2$, and $v_4=0$. Omit the pure gravitational term. Then [90.2](90_a_tensor_completion_without_light_mirrors.md#the-same-descent-sees-the-geometric-weak-group) gives
$$
 X_4=C-f^2/6,\qquad Y_4=-10C+19f^2/6.
$$
The ordinary mass phases give $3\alpha C-2\alpha f^2$. Indeed a charged Dirac field of mass phase $\phi$ contributes $-N_c Q^2\phi f^2/2$ in this orientation and the phases are $\alpha/2$ in the equal-root gauge. Including both tensor terms gives
$$
 3\alpha C-2\alpha f^2+\theta_eY_4+\theta_mX_4
  =(3u+v_m)C-(2u+v_m/6)f^2 .
$$
The shifts of $\alpha,\theta_e,\theta_m$ in proportion $2,2,14$ cancel in each coefficient. The electromagnetic coefficient in the convention of 85 is $-4$ times the coefficient of $f^2$, recovering $8/3$ for $u$ and giving $2/3$ for $v_m$. $\square$

With the central inputs in the table, $\alpha_{\rm em}(0)=1/137.036$ and the low-energy QCD subtraction $1.92(4)$ of [85](85_root_phase_and_the_qcd_axion.md#qcd-scale-and-a-particle-test), the photon coupling is $\alpha_{\rm em}(2/3-1.92)/(2\pi F_m)$. In table order its values are $(-8.79,-8.77)\,10^{-6}$ GeV$^{-1}$. The partial lifetimes $64\pi\hbar/(g_{\gamma\gamma}^2 m_a^3)$ are approximately $42.3,42.7$ seconds (GNU bc, central inputs). The subtraction uncertainty alone gives about 6% uncertainty in each lifetime. The $18$ second estimate in the ticket assumed zero electromagnetic anomaly.

**Thermal comparison, conditional on equilibrium.** Assume standard radiation domination, three ordinary neutrinos, a thermal population sharing the electromagnetic bath through disappearance, and no competing entropy or invisible channel. This is the high-mass equilibrium calculation of [Cadamuro et al., §4, Fig. 4 and Eq. (4.1)](https://arxiv.org/pdf/1011.3694#page=9). Their reference photon coupling uses $E/N=0$. In the equilibrium calculation it is the mass that sets the disappearing entropy. Both masses here are well below the approximately 300 keV deuterium threshold and fall on the excluded side, including the branch that passes the reactor comparison.

The relevant check is whether there is thermal contact during electron annihilation. For the weaker electron vertex, $|g_{ae}|\simeq3.68\,10^{-8}$. At $T=60$ keV, using $g_*=5$, $n_{e^\pm}\simeq4(m_eT/2\pi)^{3/2}e^{-m_e/T}$ and $H=1.66\sqrt{g_*}T^2/M_{\rm Pl}$, the estimates $\alpha_{\rm em}(g_{ae}/m_e)^2n_{e^\pm}/H$ and $m_a/(3T\tau H)$ are about 9 and 2.7 in common units. The first increases by about 25 on the other branch. These rate estimates use [Eqs. (3.1)–(3.4)](https://arxiv.org/pdf/1011.3694#page=4), neglect the small plasma mass at this temperature and approximate thermal time dilation. They support an overlap of production and inverse decay. They do not give a new precision freeze-out curve.

For a relativistic axion at instantaneous neutrino decoupling with its entropy later transferred to photons, a separate check gives $N_{\rm eff}=3(11/13)^{4/3}=2.40$ by including one extra real boson in the electromagnetic entropy before annihilation. Compare [Eq. (5.4)](https://arxiv.org/pdf/1011.3694#page=12) and the [Planck 2018 plus BAO estimate](https://arxiv.org/abs/1807.06209) $2.99\pm0.17$. A nonthermal history, finite electric-mode mixing, extra light species or charged thresholds with period-dependent masses require new matching and evolution. The anomaly calculation and the lifetime estimates were independently checked by GPT-6.1 Terra. The thermal limit is imported under the stated assumptions.

## Momentum and the source prescription

For two free angles with positive metric $G$, the minimal quadratic source action contains $k^2 x^TGx/2$ at Euclidean momentum $k$. Eliminating $x$ gives the colour-angle kernel
$$
 K_{\theta\theta}(k)=\frac{\chi k^2}{k^2+\chi q^TG^{-1}q}.
$$
Here $q^TG^{-1}q=9/a_H+(3-2t)^2/b_2+t^2/b_4$ in 85. A fixed-$v$ one-phase reduction gives the same formula with $q^TG^{-1}q=1/F_a^2$ and $F_a^2=(1-d_v)v_F^2/36$. The term $\chi$ of the clamped source and the exchanged pole cancel exactly at zero momentum. For the one-phase action at fixed $\chi$, taking $F_a\to\infty$ at fixed nonzero $k$ first gives the clamped value. Taking $k\to0$ at finite $F_a$ first gives zero. The low-momentum coefficient $F_m^2$ computed above is the contribution from transport of the light geometry on the pinned-electric branch. The full local generating functional can also contain source-gradient terms.

A local axial rotation removing $p_i(x)$ sources the axial current through a term proportional to $\partial_\mu(p_i/m_i)$. The local anomalous Ward identity includes that current's divergence, and coincident insertions require a contact prescription. One may, for example, add a derivative contact proportional to $\partial_\mu\theta\,\partial^\mu p_i$ in fixed-source coordinates with a corresponding completion in axial background fields. It changes a finite-momentum mixed kernel and leaves the constant derivative unchanged. Thus using $K_{\theta\theta}(k)/m_i$ for the physical local $Q P_i$ response would require independent matching. The Wilson construction's separated off-diagonal axial identities also use their own operator normalization. The compact scalar transfer and numerical vertices here use the explicitly defined source or particle, respectively. [External axial sources and contact terms](https://arxiv.org/abs/hep-ph/0007101) · [Wilson operator prescription, Section 108](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=875)

**Provenance.** The constant aligned QCD source is imported from the November 2026 pion-normalized manuscript. The compact transfer, two-surface curvature and finite magnetic projection were derived and checked by GPT-6.2 Astra. GPT-6.2 Sol independently checked the static and dressed-source derivations and the experimental conventions, and recomputed the projection by direct quadrature at degrees 6, 8 and 12. The surface harmonic, compact QCD source sector and pole hierarchy remain hypotheses. The two finite weak fits, QCD and reactor inputs precede this calculation. The additional output for T13 is the magnetic fermion vertex at each fit.
