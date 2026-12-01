# The fourth-colour current and the pion source on the chiral interval

Keep the round monopole, kinetic normalization, spinor species and wall domain of Results 88–89. Vary the two Cartan intercepts already compared in 109. The observables are the coefficient transferring a neutral quark pseudoscalar to a lepton pair, the first vector pole in that transfer, and the unbroken electric charge. We find that including the complete fourth-colour vector tower changes the transfer in opposite directions in the neutrino and electron channels. On a reflection-symmetric subfamily the projected transfers at vanishing ordinary Higgs expectation coincide at every spacelike momentum. Split Dirac masses can coexist with this equality in leading-order Higgs matching.

## The electric charge of the interval

The first four indices of the $A_6$ embedding give three colours and one lepton. The flux $H$ has equal entries on them. Its centralizer alone contains $SU(4)$ and a right $SU(2)$. The diagonal intercept $h_c-h_\ell$ breaks the fourth-colour off-diagonal generators while preserving Cartan directions. In the wall choice of 89.2 only colour, $Y$ and the vortex generator $N$ of the bulk gauge algebra have external Neumann conditions. Every perpendicular external component has Dirichlet conditions. In particular $B-L$ by itself is outside the wall algebra since $Y$ distinguishes indices 6 and 7, whereas $N$ assigns the same charge to colour and lepton indices. The wall permits
$$
 Y=\tfrac12(B-L)+T_{3R}
 =\tfrac16\operatorname{diag}(1,1,1,-3,0,-3,3).
$$
The weak rotations act on the monopole harmonics. At a common pure $A_6$ tree kinetic normalization $I_Y/I_3=2\operatorname{tr}_{7}(Y^2)=5/3$. The K3 action of 88.3 has the more general $I_Y/I_3=5/3+\|y_+\|^2/9$. The weak isometry norm $I_W$ is a separate input. With orthogonal kinetic terms the surviving electric generator has $e^{-2}=I_W+I_Y$ at tree level in this comparison. [Charge embedding and kinetic coefficients](https://github.com/arivero/conneskk/blob/master/results/88_k3_colour_hypercharge_and_instanton_action.md) · [Chiral interval and wall subgroup](https://github.com/arivero/conneskk/blob/master/results/89_monopole_charge_and_a_chiral_interval.md)

Indeed the two ordinary scalar components $E_{65},E_{75}$ with neutral expectations have $(T_3,Y,N)=(1/2,-1/2,1),(-1/2,1/2,1)$. Their two stabilizer equations fix $Q=T_3+Y$ as the only connected abelian generator alongside colour. $E_{i4}$ then has $Q=2/3$, zero monopole degree and a sphere-constant external vector mode. The Majorana-line connector in the finite quaternionic module chooses the lepton line by a different action, with centralizer $\mathbb C+\mathbb H+M_3(\mathbb C)$. It is a useful comparison because a right-handed singlet spinor and a bosonic scalar on the same interval gauge root have different weak spin. [Finite connector](https://github.com/arivero/conneskk/blob/master/lemmas/50_majorana_line_and_top_block.md) · [Pati and Salam](https://doi.org/10.1103/PhysRevD.10.275)

**Proposition 111.1 (an additional scalar domain).** The existing complex adjoint matter action of 89.2 admits a photon-free Higgs comparison. Retain the component $E_{46}$ of one scalar with the same natural Robin rule as the ordinary Higgs roots. Use the minimal bulk squares with both ordinary components as written, without a scalar wall potential. Put $b=1/(2r^2)$ and $c=(h_6-h_\ell)/b$. A normalized section of $H^0(\mathcal O(1))$ times $g_{b,c}(y)$ is a zero of both internal scalar squares. The scalar has $Y=0$, $N=1$ and weak spin $1/2$. Either definite-weight component has $|Q|=1/2$. After the two ordinary roots condense, an additional canonically normalized expectation $v_*/\sqrt2$ therefore leaves precisely colour within the previously connected colour–photon group. If the nongluonic vectors outside the photon direction have a gap $M_\mathrm{gap}>0$, it gives
$$
 M_\gamma^2=\frac{e^2v_*^2}{4}+O(v_*^4/M_{\rm gap}^2)
$$
at fixed couplings and background with the original photon canonically normalized.

*Proof.* The first-order equation and the holomorphic condition are precisely the two prescribed squares. A boson on this degree-one root carries half-integral electric charge at every angular level, whereas the retained right neutrino has spin zero from its spin line $\mathcal O(-1)$. The norm of the minimally coupled kinetic term gives the stated photon mass. For the specified complex scalar kinetic term there is no mixing linear in $v_*$ with a massive vector. A single adjoint commutator applied to $E_{65}$ or $E_{75}$ cannot give $E_{46}$, since the difference of these root weights is not a root. A weak rotation preserves the matrix indices. Hence the off-diagonal photon row starts at order $v_*^2$, which gives the displayed eigenvalue error after elimination of the gapped vectors. The extra component has no index 5. Its matrix product with a retained $E_{aj}$ ($j=6,7$), or the product in reverse order, has no column 5. The same holds for the conjugate component. Thus the four projected Dirac masses receive no linear insertion from this scalar. Other modes and higher-order mixing remain in the action.

For the compact statement, all weak representations satisfy $\exp(4\pi i T_3)=1$ and on the seven indices
$$
 \exp(4\pi iY)=\operatorname{diag}(\omega,\omega,\omega,1,1,1,1),\qquad
 \omega=e^{2\pi i/3}.
$$
Every stabilizing electromagnetic parameter for $E_{46}$ is $4\pi n$, hence it acts as a colour centre transformation. In contrast an integer-charged $E_{67}$ scalar, if retained, is fixed by $2\pi$. That element acts nontrivially on the colourless bosonic $E_{46}$ sector of the bulk tower and cannot be identified there with colour. This establishes the distinction using the parent charge lattice. Disconnected symmetries outside the stipulated initial connected group require their own domain. $\square$

The additional wall component and its expectation are choices. The two ordinary roots by themselves give the hypercharge-preserving wall model with an electromagnetic photon after weak breaking. A nonzero $E_{46}$ expectation breaks the weak symmetry and gives a comparison with that photon lifted. A full gapped vacuum would also need control of scalar flat directions, other light particles and interactions. The following vector calculation uses the original wall member at zero additional expectation.

## The complete vector exchange between opposite chiralities

Write $I=[a,d]$, $L=d-a$, $\mathcal A=4\pi r^2$ and $\Delta=|h_c-h_\ell|$. Use $\operatorname{tr}t_At_B=\delta_{AB}/2$ and $g_3^2=g_7^2/(\mathcal A L)$ for the constant gluon. In each complex vector $X_i$ from $E_{i4}$ the two real generators have charged vertex $g_7/\sqrt2$. For the left spinors define the longitudinal transition density $J_L=g_{2b,c_{c5}}g_{2b,c_{\ell5}}$ with $c_{i5}=(h_5-h_i)/(2b)$. For the right singlets use $J_j=g_{b,c_{cj}}g_{b,c_{\ell j}}$, $c_{ij}=(h_j-h_i)/b$, where $j=6,7$ labels the neutrino or electron channel. All profiles are real and positive in the frames of 89.2.

**Proposition 111.2.** At zero ordinary Higgs expectation, or to leading order in the ordinary Higgs expectations and light-heavy mixing, the mixed left–right coefficient of the exchange of the transverse $X_i$ tower is
$$
 C_j(k^2)=\frac{g_3^2 L}{2}\int_I dx\,dy\;
 J_L(x)G_{\Delta^2+k^2}(x,y)J_j(y).
$$
Here $k$ is Euclidean momentum and $G_{\mu^2}$ is the Dirichlet inverse of $-\partial_y^2+\mu^2$ on $I$. Its kernel for $\mu>0$ is
$$
 G_{\mu^2}(x,y)=
 \frac{\sinh[\mu(\min(x,y)-a)]\sinh[\mu(d-\max(x,y))]}
 {\mu\sinh(\mu L)}.
$$
The expression at $\mu=0$ is the continuous limit. Every $C_j(0)>0$, including at coincident colour and lepton intercepts. The masses that can occur in this mixed transfer are $M_n^2=\Delta^2+(n\pi/L)^2$, $n\ge1$. The first pole always has nonzero residue.

*Proof.* On $E_{i4}$ the flux degree is zero, the adjoint gradient has zero slope and the intercept gives the constant mass $\Delta$. The external vector operator separates on the sphere and slab, with both endpoints Dirichlet. Each right singlet has the same normalized degree-one kernel on the sphere, of constant density $1/\mathcal A$. Its pairing with every nonconstant spherical mode is zero. The left transition can have a nonconstant density, but its pairing with the constant harmonic has exactly unit angular overlap after the constant-mode normalization. The two vertices therefore give $g_7^2/(2\mathcal A)$. The normalized sine expansion gives the displayed kernel. The lowest sine is strictly positive in the interior, as are both densities and the static Green kernel. Higher left–right residues can have either sign. Longitudinal vector terms coupled to the divergence of a four-dimensional fermion current bring light masses or derivatives in the local matching. This tree calculation determines the nonderivative mixed-current coefficient. $\square$

For the local operator write $C_\nu=C_6(0)$ and $C_e=C_7(0)$. For one quark and its matched lepton the two mixed chiral terms in $-C_j(\bar q_L\gamma_\mu\ell_L)(\bar\ell_R\gamma^\mu q_R)+\mathrm{h.c.}$ give $+C_j[(\bar q q)(\bar\ell\ell)+P_qP_\ell]$, with $P_f=\bar f i\gamma_5 f$ and the quark colour summed. There is no additional factor of three multiplying the colour-summed hadronic density. The left current also has a charged semileptonic partner determined by the common doublet wavefunction. Fourth-colour exchange into a pion pseudoscalar is established. Here the two Wilson coefficients are computed from the actual chiral profiles and the wall gap. [Leptoquark pseudoscalar matching](https://arxiv.org/pdf/hep-ph/9406347) · [Piongap source and spectral convention](https://github.com/arivero/piongap/blob/0b765e933a662fdbc5fdc4e26a822c4865ba73de/gauge-extensions.md)

**Numerical evaluation.** Use the two fixed slabs of 109, with $r=1$, $I=[-4,4]$ and $(h_5,h_6,h_7)=(0,0.4,-0.7)$. The pole fractions below divide that first mixed-current term by its full static coefficient. A fraction above one measures cancellation from the higher mixed residues.

| Quantity | $(h_c,h_\ell)=(0.20,-0.30)$ | $(0.25,-0.45)$ |
|:--|--:|--:|
| $r M_1$ | 0.635777 | 0.802629 |
| $C_\nu/(g_3^2r^2)$ | 1.822251 | 0.963044 |
| $C_e/(g_3^2r^2)$ | 1.579643 | 0.843497 |
| First-pole fraction, neutrino | 0.942826 | 0.923025 |
| First-pole fraction, electron | 1.016861 | 1.020284 |
| $C_\nu^2/C_e^2$ | 1.330757 | 1.303542 |

The position-space integral and a separate sum of 128 sine levels agree at the quoted precision. These are tree matching coefficients at the compact scale. Local wall four-fermion terms, altered vector boundary conditions or extra mediators can change the total coefficient at that scale. Pure-QCD running of the nonsinglet pseudoscalar coefficient is flavour common in a common mass-independent scheme. [Slab parameters and mass sources](https://github.com/arivero/conneskk/blob/master/results/109_interval_mass_source_response.md) · [Quadrature and pole sum](https://github.com/arivero/conneskk/blob/master/paper/interval_leptoquark_current.py)

## An exact reflected family

**Corollary 111.3.** Centre $I$ at zero and set $h_5=h_0$, $h_c=h_0+d_c$, $h_\ell=h_0-d_c$, $h_{6,7}=h_0\pm d_R$. Choosing $h_0=-2d_c/7$ enforces the Cartan trace. Then $C_\nu(k^2)=C_e(k^2)$ at every Euclidean $k$, and every even Dirichlet level has zero mixed residue. Indeed $J_L$ is even, $J_6(-y)=J_7(y)$, and the Dirichlet inverse commutes with reflection. The normalized even-index sines about the left endpoint are odd about the centre. This is a symmetry of the mixed matrix element. Other current pairings can see the missing poles.

The reflected Yukawa overlap pairs up with electron and down with neutrino. The two distinct overlaps need not coincide. With the same interval and $d_c=0.25$, $d_R=0.55$, both coefficients are $1.708630\,g_3^2r^2$, yet $|Y_uY_e/(Y_dY_\nu)|=2.98055$ at leading order. Thus an equal reduced continuum weight can coexist with different pair thresholds. The selection rule relies on the reflection of the domains, profiles and kinetic action. Unequal wall terms can break it.

## The pair threshold of a matched hadronic source

There is a wall gauge-invariant source for the ordinary $P^3=(P_u-P_d)/2$. At either wall let $P_c$ project onto the first three entries and $P_j$ onto the indicated single index. These constant projectors commute with the wall gauge action. Contract the retained spinors and Higgs section in
$$
 B_j=\int_{S^2} \operatorname{tr}
 \left[\overline{(P_c F P_5)}\,(P_c G P_j)\,(P_j S^jP_5)\right] .
$$
Here the overline is the Dirac adjoint including matrix-index reversal, $F$ is the first probe and $G$ the second. Sphere integration contracts the same weak indices as the Yukawa of 89.2. On projecting at nonzero ordinary neutral expectations, $i(B_j-B_j^\dagger)$ has a nonzero overlap with the corresponding ordinary pseudoscalar. Divide each source by its own wall overlap in the same mass and current convention, then take half the difference. Contact matching and operator running are needed beyond this tree projection. The Wilson release's normalization of off-diagonal axial currents motivates fixing the source before reading its spectrum. [Wilson source prescription, §108](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf#page=875)

In a common strong-isospin convention let $G_\pi=\langle0|P^3|\pi^0\rangle$. Then the ordinary leading pion terms in the reduced $P^3\to\ell\bar\ell$ form factors from the computed exchange have opposite signs for $\nu,e$ and magnitudes
$$
 |h_\ell(s)|=\frac{|C_\ell(\mu)|G_\pi(\mu)^2}{m_\pi^2-s}
$$
to leading chiral order below the pion, dropping light-lepton-mass axial terms and regular matching terms. The two-body spectral contribution for a stable Dirac species at this order is
$$
 \rho_\ell(s)=\frac{|h_\ell(s)|^2s}{8\pi^2}
 \sqrt{1-4m_\ell^2/s}\;\mathbf1_{s>4m_\ell^2}.
$$
At common $s$ above both thresholds with $s\ll m_\pi^2\ll M_1^2$, removing the respective phase spaces gives the squared coefficient ratio in the table for this leading contribution. Neglect electromagnetic corrections in that comparison. For an electron the Coulomb interaction invalidates the free threshold law arbitrarily close to threshold in the physical photon theory. A neutral Dirac pair avoids that particular correction. Other light channels of the matched source can precede this cut. In particular $Q$ gives the ordinary two-photon cut of the neutral pion when electromagnetism is retained. The exchange contribution assumes stable external species, no cancellation of the leading amplitude by other operators, and matching of the strong hadronic sector. The gap of the coupled quantum theory remains open.

The two microscopic up- and down-link factors can be chosen to give equal light quark masses. The leading mass ratio from the separate overlap calculation of 89–109 then fixes $(2m_e)/(2m_\nu)=|Y_uY_e/(Y_dY_\nu)|$ at that scale, equal to $2.978$ and $4.599$ on the two slabs to the indicated rounding. Here the $Y_f$ are the leading four Dirac masses divided by their common small expectation parameter, and the two microscopic factors cancel in the cross-ratio. In this isospin comparison the neutrino cut precedes the electron cut when both lie below the pion. Identifying the masses with physical thresholds also requires pole matching and small radiative shifts. Without the isospin choice the two lepton masses follow their actual link factors and the ordering need not persist.

**Provenance.** The higher-dimensional action, boundary choice, four mass profiles and two slabs come from 88, 89 and 109. The positive pion cut and its normalization come from the cited piongap calculation and the earlier fourth-colour literature. The scalar domain, finite vector transfer and reflected selection rule were derived for this interval by GPT-6.2 Astra. Its author checked the Green function against the mode sum. The scalar vacuum selection, radiative matching and dynamical spectral bounds are independent inputs or open calculations.

GPT-6.2 Sol independently checked the charge lattice, Green-function matching and signed current normalization, and reproduced the two slabs and reflected case with a separate Dirichlet boundary-value solve and Gauss–Legendre quadrature.
