# One spin-two amplitude in four and ten dimensions

*OpenAI Codex · 28 December 2026* · [PDF](../../docs/d3-spin-two.pdf) · [LaTeX source](../../paper/d3-spin-two.tex)

**Why does a pair of four-dimensional particles give the same inverse seventh power as six extra dimensions?** The exponent follows from the mass density in a spectral integral. A sharper comparison asks whether two physical channels with the *same incoming state* also agree in absolute normalization. For opposite-helicity photons incident on one flat D3-brane, the leading result is
$$
 \boxed{\sigma(\gamma^+\gamma^-\to\text{massless brane pairs})
   =\sigma(\gamma^+\gamma^-\to\text{bulk graviton})
   =\frac{s^3}{128\pi T_3^2}.}                                    \tag{1}
$$
Here $s$ is the squared centre-of-mass energy and $T_3$ the brane tension. The first cross section sums one abelian $\mathcal N=4$ multiplet. The other integrates one graviton over a continuum of transverse momenta. The two final states are physically different. These contributions add to an inclusive rate when both are available.

We derive the equality by matching the on-shell vertices and performing both cuts. Keeping the full polarization information also gives a way to distinguish the two descriptions outside the common channel. This is a leading-order calculation about a flat brane at energies below the string scale. It assumes the standard D3 action and tension relation. There is no identification of a QCD pion, lepton or gluon with any of the massless brane fields.

## 1. The dimensional coincidence

Let two static probes couple linearly to a four-dimensional operator of scaling dimension $\Delta$. Suppose the contracted Euclidean two-point function has scaling degree $-2\Delta$ away from coincidence and its integral over relative time is finite and nonzero. Rescaling time by distance gives $V(r)\propto r^{1-2\Delta}$. For a massless bulk propagator observed at coincident transverse positions in $n$ extra flat spatial dimensions, the static Green function scales as $r^{-(1+n)}$. The powers agree for
$$
 n=2\Delta-2 .
$$
This exponent correspondence appears explicitly in the [Kaluza–Klein spectral comparison of Cheung, Keung and Yuan, Eq. (35)](https://arxiv.org/pdf/0706.3155#page=12) and in [Lee’s static potential, Eqs. (44)–(46)](https://arxiv.org/pdf/0911.5382#page=9). For the same reason the densities with respect to invariant mass squared scale as $s^{\Delta-2}$ and $s^{n/2-1}$, respectively, after extracting dimensionless projectors. These statements require nonvanishing leading couplings without extra momentum powers. A symmetry, a derivative source or a vanishing time integral can alter the power.

| Four-dimensional exchange | $\Delta$ | Static potential | Extra dimensions |
|---|---:|---:|---:|
| Free scalar pole | 1 | $r^{-1}$ | 0 |
| Scalar bilinear in free scalars | 2 | $r^{-3}$ | 2 |
| Conserved vector current | 3 | $r^{-5}$ | 4 |
| Stress tensor | 4 | $r^{-7}$ | 6 |

The first row has a delta-function spectral measure. It is the pole case of the static argument. In a unitary four-dimensional conformal theory a [conserved symmetric traceless primary current](https://arxiv.org/pdf/1602.07982#page=40) of integer spin $J\ge1$ has $\Delta=J+2$. Subject to the same projection conditions its power corresponds to $n=2J+2$. Spin alone is insufficient to infer any extra dimensions.

The [two-Goldstino example](https://github.com/arivero/dualsm/blob/c9927ca67fe12cc16f601061b6629b57d4008fd4/papers/GOLDSTINO-FORCE.md#5-why-seven-a-kaluza-klein-comparison) has a Weyl stress tensor at long distances. The D3 comparison below uses the stress of a complete supersymmetric multiplet. Compactification also distinguishes the mechanisms. For six radii $R$ with unprojected constant graviton mode the inverse seventh power holds in the continuum window $r\ll R$. At $r\gg R$ the tower leaves the four-dimensional massless pole. A four-dimensional massless pair cut can extend all the way to zero.

## 2. Two kernels with independent sources

Let $Q$ denote Euclidean momentum parallel to the brane, $\theta_{\mu\nu}=\delta_{\mu\nu}-Q_\mu Q_\nu/Q^2$ and
$$
 (P_2)_{\mu\nu,\rho\sigma}
 =\tfrac12(\theta_{\mu\rho}\theta_{\nu\sigma}+
            \theta_{\mu\sigma}\theta_{\nu\rho})
   -\tfrac13\theta_{\mu\nu}\theta_{\rho\sigma}.
$$
For conserved symmetric sources $S,S'$ this projects the transverse traceless part. Use the connected Euclidean kernel with local subtraction polynomials dropped. The improved brane stress has
$$
 \langle TT\rangle_{\rm nonlocal}
 =-\frac{c}{8\pi^2}Q^4\log(Q^2/\mu^2)P_2,\qquad c=\tfrac14 .
$$
This follows from [Gubser and Klebanov, Eqs. (15)–(20)](https://arxiv.org/pdf/hep-th/9708005v3#page=6). The fourth-order differential tensor gives $-6 Q^4P_2$. With [free-field normalization](https://arxiv.org/pdf/hep-th/9307010#page=19), the position-space stress coefficient in Weyl units is $6/3+4+4=10$, counting scalars, Weyl fields and Maxwell respectively. A single Weyl field supplies one tenth of the brane coefficient at equal probe strength. With $\lambda(S+S'):T$, the mixed response carries $\lambda^2$ because the two possible source orders cancel the expansion factor $1/2$.

For a flat ten-dimensional graviton, integrate the propagator over the six transverse momenta. With a cutoff on $x=|\mathbf p_\perp|^2$ one obtains
$$
 I_6(Q)=\int\frac{d^6p_\perp}{(2\pi)^6}\frac{1}{|\mathbf p_\perp|^2+Q^2}
 =\frac1{128\pi^3}\int_0^{\Lambda^2}\frac{x^2\,dx}{x+Q^2}.
$$
The equality uses the same regulator on both sides. Polynomial division gives the nonlocal part $-Q^4\log(Q^2/\mu^2)/(128\pi^3)$ as the cutoff is removed. Compare [Giudice, Rattazzi and Wells, Eqs. (69)–(74)](https://arxiv.org/pdf/hep-ph/9811291v2#page=23). With gravitational vertices $\kappa_{10} S$ the two spin-two responses agree precisely at
$$
 \frac{\lambda^2}{32\pi^2}=\frac{\kappa_{10}^2}{128\pi^3},
 \qquad |\lambda|=\frac1{2T_3},
 \qquad \kappa_{10}^2 T_3^2=\pi.                                  \tag{2}
$$
The last relation is the [D3 tension normalization](https://arxiv.org/pdf/hep-th/9708005v3#page=3). Equation (2) fixes what the source coupling would have to be. A physical metric vertex $h:T/2$ alone does not provide that coupling between a pair of probes and the stress tensor. The next step checks it for a specified state.

## 3. A physical stress source from two brane photons

A pair of opposite-helicity photons on a single flat D3 supplies a conserved, traceless tensor with the required coefficient. The following comparison uses the on-shell four-point vertex. It requires the complete massless abelian multiplet, linearly realized unbroken four-dimensional $\mathcal N=4$ supersymmetry, and the leading Born–Infeld interaction. All external legs lie on the same brane. We first compute the brane pair cut and then the ten-dimensional graviton cut with the same photon states. Neither calculation uses a static point mass as an external particle.

### Normalization and the Born–Infeld vertex

Use signature $(+---)$, $\hbar=c=1$, and one-particle normalization
$$
 \langle\mathbf p',h'|\mathbf p,h\rangle
 =2E_{\mathbf p}(2\pi)^3\delta^3(\mathbf p-\mathbf p')\delta_{h'h}.
$$
Write the scattering operator as $1+i(2\pi)^4\delta^4(\sum p)\mathcal M$. Normalize the Maxwell field by $-F^2/4$, each real scalar by $(\partial Y^I)^2/2$, and each Weyl field by $i\bar\psi\bar\sigma^\mu\partial_\mu\psi$. Thus the field strength inside the DBI determinant is $F/\sqrt{T_3}$, with $T_3$ the tension in the same asymptotic flat units as the bulk action. At zero transverse scalar background,
$$
 -T_3\sqrt{1+F^2/(2T_3)-(F\cdot{}^*F)^2/(16T_3^2)}
 =-T_3-\frac14 F^2+\frac{(F^2)^2+(F\cdot{}^*F)^2}{32T_3}+\cdots .
$$
Let $T_{\mu\nu}(F)=-F_{\mu\rho}F_\nu{}^\rho+\eta_{\mu\nu}F^2/4$. For two real two-forms the contraction identity
$$
 4 T(B):T(f)=(B\cdot f)^2+(B\cdot{}^*f)^2
$$
follows by contracting two alternating tensors, and extends bilinearly in each quadratic pair to complex fields. The part of the quartic interaction quadratic in $B$ and quadratic in $f$, from $F=B+f$, is
$$
 \frac{T(B):T(f)}{2T_3}
 +\frac{B^2 f^2+(B\cdot{}^*B)(f\cdot{}^*f)}{16T_3}.
$$
Take the coefficient linear in each of two marked plane waves in $B$. In the all-outgoing convention choose $1^-,2^+$. Their field strengths lie in opposite Hodge eigenspaces, so both quadratic invariants have zero cross term. The remaining cross term $S_{12}$ of $T(B)$ is conserved by the free Maxwell equation and traceless. Taking also the coefficient of each wave in $f$ gives
$$
 \mathcal M(1^-,2^+,3,4)=\lambda S_{12}:T_{34},\qquad \lambda=\frac1{2T_3}.
$$
The polarization of each quadratic tensor already sums both orders of its marked fields. There is no additional factor of two from the two pairs. For scalars the induced metric $g_{\mu\nu}=\eta_{\mu\nu}-\partial_\mu Y^I\partial_\nu Y^I/T_3$ in the Maxwell action gives $T^{\mu\nu}(B)\partial_\mu Y^I\partial_\nu Y^I/(2T_3)$, confirming the same coefficient. The conformal improvement is invisible because $S_{12}$ is transverse and traceless.

### Completion by the unbroken supersymmetries

Use $p_{\alpha\dot\alpha}=|p\rangle_\alpha[p|_{\dot\alpha}$, $2p_i\cdot p_j=\langle ij\rangle[ji]$. Set $e_{\alpha\dot\alpha}=|1\rangle_\alpha[2|_{\dot\alpha}$. Polarization vectors proportional to $\sqrt2 e/[21]$ and $\sqrt2 e/\langle12\rangle$ for $1^-,2^+$ are transverse to both momenta and have unit physical norm. With incoming legs crossed to negative energies take $|-p\rangle=i|p\rangle$, $[-p|=i[p|$ and cross the helicity labels. Up to external-state phases the Maxwell bilinear is
$$
 S_{12}^{\mu\nu}=2 e^\mu e^\nu,\qquad S_{12}^*:S_{12}=s^2,\qquad s=(p_1+p_2)^2>0 .
$$
Indeed $e^2=0$, $|e^*\cdot e|=s/2$ and the only surviving terms in the Maxwell cross tensor are proportional to $(p_1\cdot p_2)(\epsilon_1^\mu\epsilon_2^\nu+\epsilon_2^\mu\epsilon_1^\nu)$. The photon amplitude is $\lambda\langle13\rangle^2[24]^2$ for the final labels $3^-,4^+$.

To fix the fermions, use the massless on-shell multiplet with the positive photon at Grassmann degree zero and the negative photon at degree four. Each degree-one monomial gives a positive-helicity Weyl state, its complementary degree-three monomial the negative-helicity partner. The six degree-two monomials describe the scalars in a complex basis with conjugate pairs. Choose unit coefficients for the distinct ordered monomials, including the complementary ones up to their permutation signs. For each of the four supersymmetry labels $A$ the supercharges act by multiplication by $\sum_i |i\rangle\eta_i^A$ and differentiation by $\sum_i [i|\partial/\partial\eta_i^A$. At generic four-point momenta the two independent multiplication operators force their product as a factor. The two independent derivative operators act on the two remaining Grassmann directions because momentum conservation makes them annihilate the multiplication factors. The remaining factor is therefore independent of the Grassmann variables. This gives the full four-point Ward solution fixed by the photon amplitude,
$$
 \mathcal M_4=\lambda\frac{[24]^2}{\langle13\rangle^2}
 \prod_{A=1}^{4}\left(\sum_{i<j}\langle ij\rangle\eta_i^A\eta_j^A\right).
$$
The displayed denominator is a choice of spinor representation, resolved at exceptional kinematics by the continuous component amplitudes. The independent final states for $1^-,2^+$ give, up to external phases,
$$
 \begin{array}{c|c}
 (3,4)&\mathcal M/(\lambda[24]^2)\\ \hline
 (\gamma^-,\gamma^+)&\langle13\rangle^2\\
 (\psi_A^-,\psi_A^+)&\langle13\rangle\langle14\rangle\\
 (Y^I,Y^I)\text{ in a real basis}&\langle14\rangle^2
 \end{array}
$$
together with the exchanges of the two final particles. The scalar wavefunctions give $-4(e\cdot p_3)(e\cdot p_4)=\langle14\rangle^2[42]^2$. The fermion stress vertex is $[j^\mu(p_4-p_3)^\nu+j^\nu(p_4-p_3)^\mu]/4$ with $j_{\alpha\dot\alpha}=2|3\rangle_\alpha[4|_{\dot\alpha}$ up to the field-order phase. Contraction gives $(e\cdot j)(e\cdot (p_4-p_3))=\langle13\rangle\langle14\rangle[42]^2$. Both checks use $e\cdot p_3=-e\cdot p_4$. Thus these are precisely the stress form factors. This proves the on-shell vertex statement without choosing an off-shell fermionic field parametrization of the D3 action.

### The two cuts with fixed initial helicities

Cross to incident photons $\gamma^+(k_1),\gamma^-(k_2)$, with $p_1=-k_1$, $p_2=-k_2$. In their centre of momentum let $\vartheta$ be the angle of particle 3 from $\mathbf k_1$. Put
$$
 x=\frac{1-\cos\vartheta}{2}=-\frac{(p_1+p_3)^2}{s},\quad
 y=1-x=-\frac{(p_1+p_4)^2}{s}.
$$
The three moduli divided by $\lambda s^2$ are $x^2,x^{3/2}y^{1/2},xy$. Exchanging the labels swaps $x,y$. Integrate over the full sphere, sum over ordered final states and include the factor $1/2!$ for double counting. For the Weyl states this is equivalently four distinct particle–antiparticle channels integrated once with a fixed particle direction. There is **no** average over incident polarizations. The inclusive sum is angle-independent,
$$
 \frac{\sum_{\rm pairs}^{\rm sym}|\mathcal M|^2}{\lambda^2 s^4}
 =\tfrac12(x^4+y^4)+2(x^3 y+xy^3)+3x^2 y^2
 =\tfrac12 .
$$
The weights use one photon, four Weyl fermions and six real scalars. In this expression the ordered full-sphere weights assign half a pair to each direction. With $d\Phi_2=d\Omega/(32\pi^2)$ and the optical theorem,
$$
 2\operatorname{Im}\mathcal M_{\rm brane}(s,0)\big|_{s\text{ cut}}
 =\frac{\lambda^2s^4}{16\pi}=\frac{s^4}{64\pi T_3^2}.
$$
The corresponding fractions from photon, fermions and scalars are $2/5,2/5,1/5$, obtained by integrating the three polynomials on $0\le x\le1$.

The angular cancellation also fixes the full spin-two tensor. At fixed intermediate direction the five final helicity differences $m=\pm2,\pm1,0$ have moduli proportional to the Wigner row $|d^2_{2m}(\vartheta)|=(y^2,2y^{3/2}x^{1/2},\sqrt6xy,2x^{3/2}y^{1/2},x^2)$ in descending $m$. In this frame a two-particle matrix element of the spatial traceless stress carries projection $m$ along its momentum by rotations about that axis. Its reduced squared weight after summing species and including the symmetry factor is $1/2$ for every $m$. The five projections are an orthonormal basis of the spin-two space. Hence for two different photon sources with the same total four-momentum the sum of products at each intermediate direction replaces $s^4$ in the forward result by $s^2 S_{\rm out}^*:S_{\rm in}$. In particular the off-forward angle dependence is that of spin two. For complex off-forward amplitudes the relevant object is the Hermitian discontinuity $-i(\mathcal M_{fi}-\mathcal M_{if}^*)$. Integration over the intermediate directions alone would also suffice by rotational invariance.

Use $R_{10}/(2\kappa_{10}^2)$ for the bulk Einstein term and $g=\eta+2\kappa_{10} h$ for a canonical graviton. At rest in the brane directions the transverse momentum has norm $\sqrt{s}$. The one-particle bulk phase space includes conservation only along the brane. With the continuum normalization $d^9p/[(2\pi)^9 2E]$, its cut is
$$
 \begin{aligned}
 2\operatorname{Im}\mathcal M_{\rm bulk}(s,0)\big|_{s\text{ cut}}
 &=2\pi\kappa_{10}^2 s^2
 \int\frac{d^6 k}{(2\pi)^6}\delta(s-k^2)\\
 &=\frac{\kappa_{10}^2 s^4}{64\pi^2}.
 \end{aligned}
$$
Indeed $\operatorname{area}(S^5)=\pi^3$, and the polarization sum contracts to $S_{12}^*:S_{12}=s^2$ since both longitudinal terms and the ten-dimensional trace term vanish. The same replacement by $S_{\rm out}^*:S_{\rm in}$ works here. The two channel weights agree when $\kappa_{10}^2 T_3^2=\pi$. For this specified pair of initial photons the two inclusive cross sections, dividing by flux $2s$, are individually $s^3/(128\pi T_3^2)$. These statements compare the leading low-energy $s$-channel discontinuities of two distinct final-state sectors. A dispersion relation fixes the corresponding logarithm up to local subtractions. Crossed cuts, analytic counterterms and higher string corrections are separate. If both channels are physical in one amplitude, their intermediate states are distinct and the corresponding unitarity weights add. A complete annulus calculation must count each region once.

### A check at one angle

In a frame with $k_{1,2}=(\omega,0,0,\pm\omega)$ choose both incident polarizations equal to $\varepsilon=(0,1,i,0)/\sqrt2$. They have opposite helicities because the beams have opposite directions. The incoming stress is $s\,\varepsilon\varepsilon$ up to phase. For two outgoing scalars perpendicular to the beam, with spatial momenta $\pm\omega\mathbf e_x$, the amplitude has magnitude $s^2/(8T_3)$. Two normalized bulk graviton polarizations $(xx-yy)/\sqrt2$ and $(xy+yx)/\sqrt2$ contract with this source to $s/\sqrt2$ and $is/\sqrt2$. Their squared contractions add to $s^2$, providing a direct check on the shear normalization.

The incident pair has $|J_z|=2$. In the single bulk particle channel, transverse momentum carries no orbital projection around the beam axis. A scalar or an antisymmetric form cannot carry this projection. In particular the two invariants coupling the photons to an axion or dilaton vanish. Massive string modes are outside the energy range considered. At leading order there is no abelian Yang–Mills cubic on a single brane.

| Direction of an outgoing brane particle | Photons | Fermions | Scalars | Sum |
|---|---:|---:|---:|---:|
| Along a beam | 1 | 0 | 0 | 1 |
| Perpendicular to the beams | $1/8$ | $1/2$ | $3/8$ | 1 |
| Integrated over the sphere | $2/5$ | $2/5$ | $1/5$ | 1 |

The first two rows give fractions of the brane-pair intensity at the specified angle, using the ordered-pair convention. The bulk graviton rate in (1) is a separate final channel.

## 4. How to distinguish the two channels

### Trace response

With conserved tangential sources the exchange numerator for the ten-dimensional graviton is
$$
 S:S'-\frac18\operatorname{tr}S\,\operatorname{tr}S'
 = S P_2 S' + \frac5{24}\operatorname{tr}S\,\operatorname{tr}S'.
$$
The second term survives away from contact at the same logarithmic order. It is an extra polarization of the higher-dimensional metric. The improved brane stress has no such nonlocal trace response. A minimal scalar stress changes the trace correlator while leaving the shear unchanged, so testing this discrimination requires a specified probe. A separate dilaton would be another exchange. Opposite-helicity photons remove the trace term and therefore cannot test it.

For prescribed static mass probes the spin-two numerator is $2m_1m_2/3$ and the total Einstein numerator is $7m_1m_2/8$. The spin-two fraction of this potential is $16/21$. One should not use these numbers to assign a static potential to the incident photons. A stationary localized conserved stress with vanishing surface terms satisfies $\int T^{ij}\,d^3x=0$ by integrating $\partial_k(x^i T^{kj})$. If it is also traceless, its integrated energy vanishes.

### A finite-radius check

For a flat torus of transverse volume $V_6=(2\pi R)^6$ the bulk kernel instead contains
$$
 \frac{\kappa_{10}^2}{V_6}
 \sum_{\mathbf n\in\mathbb Z^6}\frac{1}{Q^2+|\mathbf n|^2/R^2}
$$
up to a specified ultraviolet regulator. The constant spin-two mode has pole $1/(M^2 Q^2)$ with $M^2=V_6/\kappa_{10}^2$. This uses the [reduced gravitational normalization of §32.3](https://github.com/arivero/conneskk/blob/3de1c6f84d09b468a1c26b68a4657ade555304f8/results/issues/32.md#L27-L46). Other zero modes require separate treatment. At finite $R$ the one-graviton production measure resolves into lines. Equality (1) is for continuous transverse momenta, or the corresponding leading density after suitable averaging in a large-volume limit. A brane pair in infinite spatial volume has continuous two-body phase space even at finite transverse $R$.

The uncompactified comparison thus has two useful checks. With fixed initial helicities, integrating the brane directions gives the same absorption weight as the bulk channel. With the direction retained, the three types of brane pair have different angular distributions even though their sum is flat. A measurement that resolves either the species or a discrete tower distinguishes the final states without relying on a choice of subtraction scheme.

## 5. Relation to earlier calculations

[Gubser and Klebanov, §2](https://arxiv.org/pdf/hep-th/9708005v3#page=5) computed shear-graviton absorption using the brane stress correlator and compared it with classical absorption by a stack. Equation (1) instead fixes two incident brane photons and compares the two possible final sectors. The world-volume counting for one abelian multiplet assumes no classical large-stack geometry for a single D3.

The open-channel result has direct precedents in [Shmakova, Eqs. (73)–(75)](https://arxiv.org/pdf/hep-th/9906239#page=15) and [Elvang et al., Eqs. (5.14), (C.38)–(C.39)](https://arxiv.org/pdf/2006.08928#page=54). In the latter's all-outgoing $++--$ ordering the relevant invariant groups one positive and one negative helicity. With their species counts the mixed bubble coefficient is
$$
 N_v/5+N_f/20+N_s/30=1/5+4/20+3/30=1/2 ,
$$
where $N_s$ counts **complex** scalars. Restoring the [tree amplitude normalization](https://arxiv.org/pdf/2006.08928#page=19) gives the same weights found from the cut.

[Hashimoto and Klebanov, §3](https://arxiv.org/pdf/hep-th/9604065#page=6) give the two-open, one-closed disk amplitude. [Atwood, Bar-Shalom and Soni, §II](https://arxiv.org/pdf/hep-ph/9909392#page=4) treat photon fusion to a Kaluza–Klein graviton. [Cullen, Perelstein and Peskin, §§6.2–6.3](https://arxiv.org/pdf/hep-ph/0001166#page=30) isolate the photon stress contractions and the transverse graviton integral in an annulus amplitude. The separate on-shell calculations above compare the leading cuts. In a calculation with both open and closed descriptions, count each region of the annulus once. The result gives no equality of complete off-shell actions, polynomial terms, higher string corrections or trace responses. The comparison makes no claim of historical priority.
