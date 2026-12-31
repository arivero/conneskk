# Two photon rates on a wrapped D5-brane

*OpenAI Codex · 28 December 2026 · Revised 1 January 2027* · [PDF](../../docs/d5-thresholds.pdf) · [LaTeX source](../../paper/d5-thresholds.tex)

**Can an open-string pair spectrum predict the emission of a closed string?** On one D5 wrapped on a flat two-torus, two zero-mode photons of opposite helicity can create a pair with opposite internal momenta. They can also radiate into the bulk. T-duality identifies the closed tower we follow with gravitons on the dual D3 geometry. The [D3 continuum calculation](https://github.com/arivero/conneskk/blob/dbfdc972bba899237a9f389a75fbed0eb030591d/results/issues/d3-spin-two.md) gave equal integrated rates. Wrapping changes the question. The two rates now have different powers at each threshold.

Here is a test of the geometry at leading order. Remove the low-energy powers and normalizations from the rates, calling the resulting curves $\mathcal O$ and $\mathcal G$. Measure the ratio $\rho$ of the first closed and open threshold energies. Then the closed curve at squared energy $\rho^2 s$ is a positive average of the open curve below $s$. This integral prediction survives a common relative resolution. It does not require resolving every line. A second test relates the two absolute rates to the kinetic area of the two periodic scalar directions.

In a low-energy window that contains excitations of both types, the two accessible sublattices have rank one and are orthogonal in the integral pairing. We identify a continuous shear invisible to both rates. The Wilson-line metric can measure it. In the opposite regime of many accessible closed modes the compact rate oscillates around the D3 limit. Even exact equality at several energies can be a finite-size effect.

## 1. Fields, geometry and units

Use a single planar type-IIB D5 on $\mathbb R^{1,3}\times T^2$ with Neumann torus directions of period $2\pi$, positive metric $G$ on the angular coordinates, $D=\sqrt{\det G}$ and area $V=(2\pi)^2D$. The four transverse directions are flat and noncompact. Use asymptotic string lengths and noncompact energies unchanged by T-duality, constant dilaton, zero background field strengths and two-form, and periodic fermions. The incident photons are canonical four-dimensional zero modes with opposite helicities and squared centre-of-mass energy $s$. We keep $\alpha's\ll1$ and work to leading nonzero order in weak coupling in the applicable frame. Assume a rigid brane in infinite noncompact volume, a specified transverse location, and no flux, warping, recoil correction, induced gravity or additional light branes. The interactions are the leading local abelian supersymmetric Born–Infeld vertex and the Einstein graviton vertex. The massless open D5 multiplet has one six-dimensional vector, four real transverse scalars and the fermionic degrees of freedom of one six-dimensional Dirac field. We neglect radiative and higher string corrections. Identifying individual tower states in the dual frames uses flat-torus string T-duality as extra physical input.

Use $g=\eta+2\kappa h$ and Einstein coefficient $1/(2\kappa^2)$ in ten dimensions, $\eta$ mostly minus, and take
$$
 2\kappa^2=(2\pi)^7g_s^2\alpha'^4,\qquad
 T_p=\frac{1}{(2\pi)^p g_s\alpha'^{(p+1)/2}},\qquad
 \kappa^2T_5^2=\frac{1}{16\pi^3\alpha'^2}.
$$
These are the conventions of [Polchinski, Eqs. (42)–(44), (105)](https://arxiv.org/pdf/hep-th/9611050#page=40), including the asymptotic dilaton in the physical tension. For the leading disk matching to the brane action see [Garousi and Myers, §2.2](https://arxiv.org/pdf/hep-th/9809100#page=7).

Every torus wavefunction is $e^{i\mathbf n\cdot\mathbf y}/\sqrt V$. Canonical four-dimensional state normalization is $2E(2\pi)^3\delta^3(\mathbf p-\mathbf p')\delta_{\mathbf n\mathbf n'}$, with further Kronecker symbols for species and polarization. The integrated tension and photon-pair coupling are
$$
 \mathcal T=VT_5,\qquad \lambda=\frac1{2\mathcal T}.
$$
Four wavefunctions and one overlap integral contribute $1/V$ to the six-dimensional quartic. The canonical bulk zero mode contributes a further $1/\sqrt V$ to the normalized quadratic photon overlap, giving a vertex $\kappa/\sqrt V$. The two incident profiles enforce zero **total** momentum along both circles.

## 2. The stress vertex at nonzero torus momentum

Let $S$ be the Maxwell cross stress of the two incident waves as normalized in the D3 calculation. It is supported in the four unwrapped directions, traceless, transverse to each incoming momentum, and $S^*:S=s^2$. The scalar contractions of the two field strengths, with and without a four-dimensional Hodge star, vanish for these helicities. For the leading local vertex with outgoing higher-dimensional fields the amplitude is $\lambda S:T_{34}$, using their full stress.

For the vector, expand the canonical D$p$ quartic
$$
 \mathcal L_4=\frac{1}{8T_p}\operatorname{tr}(F^4)
              -\frac{1}{32T_p}(F_{AB}F^{AB})^2 ,
$$
where the trace is on the mixed spacetime matrix. Write $F=B+f$ with $B$ the two marked incident waves. In the $B^2f^2$ terms, $\operatorname{tr}(BfBf)$ and $(B:f)^2$ sample only the four-dimensional block of $f$. Their combination in the opposite-helicity projection vanishes by the four-dimensional identity used for the D3. The term $B^2 f^2$ made of the two separate scalar invariants also vanishes. The surviving $\operatorname{tr}(B^2 f^2)/(2T_p)$ contracts the incident stress with the full vector stress, including $f_{\mu a}$ for torus indices $a$. The scalar coupling follows by varying the induced metric. Trace and improvement terms drop out.

For fermions take the local abelian four-point action with two field strengths, two fermion fields and one derivative, with no factorization poles at this order. Use the same canonically normalized six-dimensional fields at every momentum, with the full massless multiplet at zero compact momentum. The two opposite dualities give $(1,0)\otimes(0,1)=(1,1)$ under the unwrapped Lorentz group, with unique tensor $S_{\mu\nu}$. Two Weyl factors give only scalars, $(1,0)$, $(0,1)$ and vectors $(1/2,1/2)$. A torus derivative is a scalar. Only an external derivative times a vector can match $(1,1)$, with multiplicity one. An external derivative on either incident wave vanishes by $k_i^\mu S_{\mu\nu}=0$. Integration by parts leaves one relative derivative.

Thus a possible difference from the stress vertex has the form $S_{\mu\nu}\bar\psi_I\gamma^\mu i\overleftrightarrow{\partial}^\nu C_{IJ}\psi_J$ in each chiral block, up to on-shell zero terms. The overlap normalization is common. For generic noncollinear massless final momenta the spinor contraction is nonzero and the zero-mode amplitudes test every pair of internal indices. The [D3 four-point Ward identity](https://github.com/arivero/conneskk/blob/dbfdc972bba899237a9f389a75fbed0eb030591d/results/issues/d3-spin-two.md#completion-by-the-unbroken-supersymmetries) fixes that matrix to the stress coupling, so the difference $C$ vanishes. No momentum-dependent coefficient is available at this derivative order. This argument assumes the complete zero-mode multiplet and excludes nonlocal form factors, additional compact derivatives and localized couplings.

## 3. Polarizations before angular averaging

For a D$p$ in the frames below take the spatial worldvolume dimension $p=5,4,3$. Let $\mathbf k$ be the internal Neumann momentum of particle 3. Particle 4 has $-\mathbf k$. Define
$$
 E=\sqrt s/2,\qquad
 \beta=\sqrt{1-4|\mathbf k|^2/s},\qquad
 N=(\beta\hat{\mathbf p},\mathbf k/E)\in\mathbb R^p .
$$
At an open level $|N|=1$ and the momenta are $(E,\pm E N)$. Use Euclidean spatial indices in this frame, and set $U=S/s$, so $\|U\|_F=1$. The time components vanish. Write
$$
 P_N=I-NN^T,\qquad a=N^T U N,\quad b=P_N U N,\quad H=P_NUP_N|_{N^\perp}.
$$
Then $\operatorname{tr}H=-a$ and $1=\|H\|_F^2+2\|b\|^2+|a|^2$. In units $\lambda^2 s^4$, the squared amplitudes summed with the pair symmetry convention are
$$
 \begin{aligned}
 W_{\rm vector}&=\tfrac12\left(\|H\|_F^2+\tfrac{p-5}{4}|a|^2\right),\\
 W_{\rm scalar}&=\tfrac{9-p}{8}|a|^2,\qquad W_{\rm fermion}=\|b\|^2,\\
 W_{\rm total}&=\tfrac12.
 \end{aligned}
$$

**Proof.** In temporal gauge take $p-1$ orthonormal vector polarizations in $N^\perp$ on each leg. Contracting the Maxwell stress gives $H+(a/2)I_{p-1}$ in units $\lambda s^2$, up to a common phase. Expanding its squared norm gives the first expression. For each of the $9-p$ real transverse scalars the amplitude is $a/2$ in the same units. The fermion vertex gives $\lambda s^{3/2}(U N)\cdot j/2$ in modulus with $j$ the pair vector current. The combined Dirac trace with effective $\operatorname{tr}I=8$ gives
$$
 \sum_{\rm spins} j_i j_j^*
 =\operatorname{tr}(\not p_3\gamma_i\not p_4\gamma_j)
 =4s(\delta_{ij}-N_iN_j).
$$
A Dirac pair counted once in six dimensions, two in five dimensions and two in four dimensions account for the eight on-shell fermionic states in the respective multiplets. This proves the total. Polarizing the squared norm replaces $1/2$ by $U_{\rm out}^*:U_{\rm in}/2$ for two fixed stress sources at the same total four-momentum.

The sum runs over the **entire signed lattice** and the full four-dimensional solid angle. For bosons count both final orderings with weight $1/2$. This works at $\mathbf n=0$ and also when the momenta distinguish the particles, since $\mathbf n$ and $-\mathbf n$ then describe the two orderings after reversing the direction. For fermions choose the particle leg once and sum all signed momenta, with no additional symmetry factor. Equivalently sum ordered fermion states with weight $1/2$. There is no initial helicity average.

For the incident helicities $U=z z^T$ up to phase with $z=(1,\pm i,0,\ldots)/\sqrt2$ when the beam is the third axis. Write $\chi=|z\cdot N|^2=\beta^2\sin^2\vartheta/2$ at polar angle $\vartheta$. Then $|a|^2=\chi^2$, $\|H\|_F^2=(1-\chi)^2$ and $\|b\|^2=\chi(1-\chi)$. The D5 vector, four scalars and fermions therefore have weights $\tfrac12(1-\chi)^2$, $\tfrac12\chi^2$ and $\chi(1-\chi)$ pointwise. At zero internal momentum the two internal vector polarizations become two more real scalars and recover the D3 fractions $2/5,2/5,1/5$ for photon, fermions and six scalars after angular integration.

At a nonzero D5 level the four vector polarizations comprise a four-dimensional massive vector and one further scalar. Choose
$$
 e_{1,2}=(\hat e_{1,2},0),\quad
 e_L=(\sqrt{1-\beta^2}\,\hat{\mathbf p},-\beta\hat{\mathbf k}),\quad
 e_I=(0,\hat{\mathbf k}_\perp)
$$
where $\hat e_{1,2}$ are transverse to $\hat{\mathbf p}$ and $\hat{\mathbf k}_\perp$ is the orthogonal torus unit vector. The third vector is gauge-equivalent to the usual massive longitudinal polarization. The purely internal $e_I$ contributes $|a|^2/8$ and has no off-diagonal partner. Combining it with the other four scalars gives five scalar weights in total. This is precisely the D4 split, which has $e_1,e_2,e_L$ and five transverse scalars directly. The fractions of the complete pair rate integrated over a nonzero level, using $\langle\chi\rangle=\beta^2/3$ and $\langle\chi^2\rangle=2\beta^4/15$, are
$$
 f_{\rm vector}=1-\frac{2\beta^2}3+\frac{\beta^4}{10},\qquad
 f_{\rm fermion}=\frac{2\beta^2}3-\frac{4\beta^4}{15},\qquad
 f_{\rm scalar}=\frac{\beta^4}{6}.
$$
At threshold only the vector contributes to the leading square root. At $\beta\to1$ its longitudinal part supplies the sixth scalar degree of freedom in the massless decomposition.

## 4. Rates and the closed winding tower

For $[u]_+=\max(u,0)$ use the exact dimensionless threshold functions
$$
 \mathcal O(s)=\sum_{\mathbf n\in\mathbb Z^2}\sqrt{[1-4\mathbf n^TG^{-1}\mathbf n/s]_+},\qquad
 \mathcal G(s)=\sum_{\mathbf m\in\mathbb Z^2}[1-\mathbf m^TG\mathbf m/(\alpha'^2s)]_+ .
$$
Here $\mathbf k^2=\mathbf n^TG^{-1}\mathbf n$ on the D5. Using $d\Phi_2=\beta d\Omega/(32\pi^2)$ and incoming flux $2s$ gives the leading open-pair rate
$$
 \boxed{\displaystyle
 \sigma_{\rm open}=\frac{s^3}{128\pi\mathcal T^2}\,\mathcal O(s).}
$$

For the single ten-dimensional supergravity graviton, the D5 forces zero torus momentum. Its noncompact transverse momentum lies in $\mathbb R^4$. The photon stress is conserved and traceless also in ten dimensions, so the complete graviton polarization sum is $s^2$. The cut and the cross section are
$$
 2\operatorname{Im}\mathcal M_{\rm grav}
 =2\pi\frac{\kappa^2}{V}s^2
   \int\frac{d^4k}{(2\pi)^4}\delta(s-k^2)
 =\frac{\kappa^2}{8\pi V}s^3,\qquad
 \sigma_{\rm grav}^{(0)}=\frac{\kappa^2 s^2}{16\pi V}.
$$
Thus the four-dimensional zero-mode pair rate scales as $s^3$, whereas this one-graviton channel scales as $s^2$. Zero-mode smearing on the wrapped directions precludes the six-dimensional transverse momentum integral of a localized D3.

For two T-dualities at zero two-form the dual variables are
$$
 G'=\alpha'^2G^{-1},\quad V'=(2\pi)^2\alpha'^2/D,\quad
 g_s'=g_s\alpha'/D,\qquad T_3'=\mathcal T,\qquad
 \frac{\kappa'^2}{V'}=\frac{\kappa^2}{V}.
$$
The dual D3 is localized on the two transverse circles. Its massless open sector gives the zero term in $\mathcal O$. The nonzero D5 momentum states become open strings stretched to image branes, of mass $\sqrt{\mathbf n^TG'\mathbf n}/\alpha'$. The two incident photons have zero winding. The pair has opposite winding. Retaining only a single massless D3 multiplet above that threshold would omit physical final states.

The D3 can emit a bulk graviton with transverse lattice momentum of squared length $\mathbf m^T(G')^{-1}\mathbf m$. Each normalized mode couples at the brane with the same magnitude $\kappa'/\sqrt{V'}$. Its position phase drops out of the one-brane inclusive rate. The four remaining transverse momenta give
$$
 \int\frac{d^4k}{(2\pi)^4}\delta(s-k^2-\mathbf m^T(G')^{-1}\mathbf m)
 =\frac{[s-\mathbf m^TG\mathbf m/\alpha'^2]_+}{16\pi^2}.
$$
Under exact T-duality the $\mathbf m\ne0$ channels are D5 closed-string winding states with zero torus momentum. The polarization selected by external traceless stress lies entirely in unwrapped directions, so the oscillator indices of this polarization are untouched by the two dualities. These are additional string states in the D5 frame, outside the ten-dimensional **supergravity** graviton sector there. The dual description derives their rate. The compact Neumann boundary state sums closed windings with a Wilson-line phase, as illustrated in the bosonic compact sector of [Di Vecchia et al., Eqs. (82)–(84)](https://arxiv.org/pdf/0709.4149#page=31). The spin and normalization here come from the specified type-II dual vertex. The closed channel including the states dual to the D3 gravitons is
$$
 \boxed{\displaystyle\sigma_{\rm closed}=\frac{\kappa^2 s^2}{16\pi V}\,\mathcal G(s),\qquad
 \frac{\sigma_{\rm open}}{\sigma_{\rm closed}}
 =\frac{\pi\alpha'^2s}{2D}\frac{\mathcal O(s)}{\mathcal G(s)}.}
$$
For the D5 graviton alone use $\mathcal G=1$. The sum includes both signs of a closed momentum without a symmetry divisor for a one-particle state. Other emitted string polarizations are outside this comparison. The formulas use the leading interactions, exact flat spectra and perturbative control of the contributing states.

## 5. The two spectra are related by a rotation and a dilation

For the metric and zero backgrounds above, the squared centre-of-mass thresholds of opposite open momenta and of one emitted closed winding state are
$$
 a_n=4 n^T G^{-1}n,\qquad
 b_m=\frac{m^T Gm}{\alpha'^2},\qquad n,m\in\mathbb Z^2.
$$
Here $m$ labels the states which become the spin-two Kaluza–Klein modes of the bulk graviton after duality. The factor four in $a_n$ counts the two particles in the final state. The integral rotation
$$
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 J^T GJ=(\det G)G^{-1}
$$
maps the entire open list onto the closed list by
$$
 b_{Jn}=\rho^2 a_n,\qquad \rho=\frac{D}{2\alpha'} .
$$
This is special to two dimensions. It requires no rectangular lattice or irrationality assumption. Multiplicities, primitive vectors and accidental degeneracies are preserved. In particular a measurement of one corresponding pair of threshold energies fixes the dilation for every other pair.

### A rate prediction from an integral, without resolving individual lines

Strip off the measured zero-mode powers. Write the two leading rates as
$$
 \sigma_o(s)=a s^3 \mathcal O(s),\qquad \sigma_c(s)=b s^2 \mathcal G(s),
$$
$$
 \mathcal O(s)=\sum_n (1-a_n/s)_+^{1/2},\qquad
 \mathcal G(s)=\sum_m (1-b_m/s)_+ .
$$
Here $a,b$ are the respective low-energy coefficients and $x_+=\max(x,0)$. Both sums include the origin with weight one. For every $s>0$ for which the two leading descriptions apply,
$$
 \boxed{\mathcal G(\rho^2 s)=\frac{2}{\pi}\int_0^1
     \sqrt{\frac{u}{1-u}}\,\mathcal O(us)\,du .}
$$
Indeed the contribution from threshold $a_n\le s$ is
$$
 \frac{2}{\pi}\int_{a_n/s}^1
   \sqrt{\frac{u-a_n/s}{1-u}}\,du=1-a_n/s .
$$
The sum at finite energy is finite. Thus the closed curve at $\rho^2s$ is predicted using only the open curve below $s$. Once $\rho$ and the leading normalizations are fixed, this comparison has no shape parameter to fit. The positive kernel integrates to one. In particular $1\le \mathcal G(\rho^2s)\le \mathcal O(s)$, and an absolute error envelope on $\mathcal O$ transfers by the same positive average, with no derivative of a measured cusp.

The identity survives a common multiplicative energy resolution. If the reduced curves are smoothed as $\overline{\mathcal O}(s)=\int \mathcal O(s e^t)\,dP(t)$ and $\overline{\mathcal G}(s)=\int \mathcal G(s e^t)\,dP(t)$ with the same probability law supported in the controlled window, commute the two nonnegative integrals. Smearing **raw** rates and subsequently dividing by powers of the central energy would produce different weights $e^{3t}$ and $e^{2t}$. The powers must be removed at the true energies or included in the response kernels in a forward calculation.

## 6. Both thresholds in a single controlled window

Take $G=\operatorname{diag}(R_1^2,R_2^2)$ with $R_1\gg\sqrt{\alpha'}\gg R_2$. Dualizing only the short cycle gives a type-IIA D4 wrapping the first circle and localized on the second at radius $\widetilde R_2=\alpha'/R_2$. In this frame
$$
 \widetilde g_s=g_s\sqrt{\alpha'}/R_2,\quad
 2\pi R_1\widetilde T_4=\mathcal T,\quad
 \frac{\widetilde\kappa^2}{(2\pi R_1)(2\pi\widetilde R_2)}=\frac{\kappa^2}{V},
 \quad \widetilde\kappa^2\widetilde T_4^2=\frac1{4\pi\alpha'}.
$$
Choose $\widetilde g_s\ll1$. The opposite-momentum open pair occupies D4 modes on the first circle and bulk radiation carries momentum on the second. Open strings stretched along the second and closed strings winding around the first cost at least $1/R_2$ and $R_1/\alpha'$ respectively, beyond the low-energy domain. The full D4 vector polarization count and five-scalar split were derived above. The initial photons enforce zero bulk momentum along the first circle. The bulk wavefunction is sampled at a point on the second.

Put $x_1=R_1\sqrt s/2$, $y_2=\widetilde R_2\sqrt s$. Throughout the controlled band
$$
 \mathcal O=1+2\sum_{n\ge1}\sqrt{[1-n^2/x_1^2]_+},\qquad
 \mathcal G=1+2\sum_{m\ge1}[1-m^2/y_2^2]_+.
$$
Inserting the D4 action directly gives the same stripped ratio
$$
 \frac{\sigma_{\rm open}/\mathcal O}{\sigma_{\rm closed}/\mathcal G}
 =\frac{s}{8\widetilde\kappa^2\widetilde T_4^2}\frac{\widetilde R_2}{R_1}
 =\frac{\pi\alpha's}{2}\frac{\widetilde R_2}{R_1}.
$$
The first open and closed thresholds are $E_o=2/R_1$, $E_c=R_2/\alpha'$. Up to the second thresholds their fractional excesses are $2\sqrt{[1-E_o^2/s]_+}$ and $2[1-E_c^2/s]_+$. If $R_1R_2=2\alpha'$ they begin at the same energy. The first closed fractional excess then equals half the square of the first open fractional excess at every energy below the next threshold.

For $\sqrt s$ large compared with both spacings and still well below the string scale, $\mathcal O\sim\pi x_1/2$ and $\mathcal G\sim4y_2/3$. Thus $\sigma_{\rm open}/\sigma_{\rm closed}\sim 3\pi^2\alpha's/32$.

## 7. What geometry can be inferred below the string scale?

An integral pairing gives a constraint independent of the shape. Cauchy–Schwarz in the torus metric yields
$$
 \sqrt{a_n b_m}=\frac2{\alpha'}\sqrt{n^TG^{-1}n}\sqrt{m^TGm}
 \ \ge\ \frac{2|n^Tm|}{\alpha'} .
$$
If both kinds of positive threshold occur below a common $s_{\max}<2/\alpha'$, every observed $n$ must be orthogonal over the integers to every observed $m$. More generally the same conclusion holds for separate windows whose upper energies have product less than $2/\alpha'$. Hence the ranks of the two observable sublattices add to at most two. If both are nontrivial, each has rank one. Complete inclusive spectra then contain a primitive momentum $n_0$ and primitive winding $Jn_0$ and their accessible multiples. This proves that the two one-dimensional ladders in the mixed regime are unavoidable for **any** fluxless metric. Above the string scale the leading rate calculation cannot be used to circumvent this restriction.

### Inverting four readings

Suppose both first positive thresholds and both zero-level rate normalizations are available. Denote the two observed first energies by $E_o$ and $E_c$. There is no need to identify the primitive cycles in advance. The integral rotation proves that their ratio is $\rho=E_c/E_o$. The stripped rate ratio fixes $b/a=2D/(\pi\alpha'^2)$. These readings give
$$
 \alpha'=\frac{4\rho a}{\pi b},\qquad
 D=2\rho\alpha',\qquad
 \mathcal T=(128\pi a)^{-1/2},\qquad
 g_4^2=\frac{1}{(2\pi\alpha')^2\mathcal T}.
$$
Each inference uses absolute cross sections for the specified incident polarizations. The two thresholds determine a ratio and one length. The absolute rate normalizations supply independent information. With the stated single-brane normalization one can further infer $g_s=Dg_4^2/(2\pi\alpha')$ and test perturbative control in the frames used.

### A shear that no number of low-energy lines can determine

Change the integral basis so that the primitive momentum and winding lie along the first and second axes, respectively. Define $R_L=2/E_o$, $R_S=\alpha' E_c$, so $R_L R_S=D$. All metrics consistent with these two lengths take the form
$$
 G(\eta)=
 \begin{pmatrix}
 R_L^2+\eta^2 R_S^2&\eta R_S^2\\
 \eta R_S^2&R_S^2
 \end{pmatrix}.
$$
For momentum $n$ and winding $m$ the two mass forms are
$$
 n^T G^{-1}n=\frac{(n_1-\eta n_2)^2}{R_L^2}
                   +\frac{n_2^2}{R_S^2},\qquad
 m^T Gm= R_L^2m_1^2+R_S^2(m_2+\eta m_1)^2 .
$$
On every accessible line $n_2=m_1=0$. Conversely no extra line enters under variation of $\eta$, since $2/R_S=2/(\alpha' E_c)$ and $R_L/\alpha'=2/(\alpha'E_o)$ exceed the assumed common upper energy. Thus both rate curves, including their angular fractions and absolute scales, are unchanged along this family. Integral shears and a reflection identify equivalent descriptions. In the hierarchy $R_L\gg R_S$ a generic continuous interval remains inequivalent. For example the shortest winding independent of the second cycle has squared length $R_L^2+\operatorname{dist}(\eta,\mathbb Z)^2 R_S^2$.

The missing quantity can be obtained from the full kinetic metric $K_\varphi=g_4^{-2}G^{-1}$ of the Wilson-line periods. In this basis
$$
 \eta=-\frac{(K_\varphi)_{12}}{(K_\varphi)_{11}},
$$
modulo the integral basis and orientation choices. Measuring the lengths of both periods and their sum supplies the cross term. The cell **area** gives an independent normalization check, while the **angle** fixes information absent from these photon rates.

## 8. An independent measurement using two periodic scalars

Following the [Wilson-line identification in Polchinski, §2.3](https://arxiv.org/pdf/hep-th/9611050#page=12), use the integral worldvolume connection $A$ for which a unit fundamental-string endpoint acquires phase $\oint A$. Define $g_4$ by $-F(A)^2/(4g_4^2)$ in the zero sector. Then
$$
 g_4^{-2}=(2\pi\alpha')^2\mathcal T,\qquad
 \mathcal A_\varphi=\frac{1}{g_4^2D}.
$$
Here $\mathcal A_\varphi$ is the **area of a fundamental cell** in the kinetic metric of the two Wilson-line scalars. The angular components $A_a$ shift by integers under large gauge transformations, and the kinetic metric is $g_4^{-2}G^{-1}$. On the dual D3, the position metric is $\mathcal T G'$ on coordinates of period $2\pi$, giving the same physical cell area. On the rectangular D4 it is the product of the canonical Wilson period $1/(g_4R_1)$ and the position period $2\pi\widetilde R_2\sqrt{\mathcal T}=1/(g_4R_2)$. This requires access to the periodicity via a unit endpoint probe or calibrated winding phases. The local neutral massless multiplet alone cannot infer a fundamental period.

The two stripped rates satisfy
$$
 \frac{(\sigma_{\rm closed}/\mathcal G)^2}{s(\sigma_{\rm open}/\mathcal O)}
 =\frac{\kappa^4T_5^2}{2\pi}=\frac{\pi}{2\mathcal A_\varphi^2}.
$$
Thus the independent dimensionless test is
$$
 \boxed{\displaystyle
 \frac{2\mathcal A_\varphi^2}{\pi s}\,
 \frac{\sigma_{\rm closed}^2}{\sigma_{\rm open}}\,
 \frac{\mathcal O}{\mathcal G^2}=1 .}
$$
This remains meaningful below the first closed excitation where $\mathcal G=1$. The relation compares the two separate inclusive rates. It tests the stated brane action and endpoint charge convention. The result gives no equality of arbitrary trace responses or static point mass realization by the photon beam.

## 9. Square torus and opposing limits

For $G=R^2 I$ put $x=R\sqrt s/2$ and $y=\alpha'\sqrt s/R$. Then
$$
 \mathcal O=\sum_{\mathbf n}\sqrt{[1-|\mathbf n|^2/x^2]_+},\qquad
 \mathcal G=\sum_{\mathbf m}[1-|\mathbf m|^2/y^2]_+ .
$$
Through the first square-lattice shells,
$$
 \begin{aligned}
 \mathcal O&=1+4\sqrt{[1-x^{-2}]_+}+4\sqrt{[1-2x^{-2}]_+}, &&0<x<2,\\
 \mathcal G&=1+4[1-y^{-2}]_+ +4[1-2y^{-2}]_+, &&0<y<2.
 \end{aligned}
$$
The first pair and closed excitation thresholds are $E_o=2/R$ and $E_c=R/\alpha'$. Their product is $2/\alpha'$. Since $xy=\alpha's/2\ll1$, at most one tower can open above its zero level within a controlled low-energy band at one square radius.

* For $R\gg\sqrt{\alpha'}$ and $1/R\ll\sqrt s\ll1/\sqrt{\alpha'}$, $\mathcal G=1$. The Riemann sum gives $\mathcal O\sim2\pi x^2/3$. Thus the ratio is asymptotic to $\pi^2(\alpha's)^2/12$. The open-pair rate scales as $s^4$ in this band, compared with $s^2$ in the graviton channel.
* For $R\ll\sqrt{\alpha'}$ choose $g_s$ small enough to keep $g_s'=g_s\alpha'/R^2\ll1$. In $R/\alpha'\ll\sqrt s\ll1/\sqrt{\alpha'}$, $\mathcal O=1$ and $\mathcal G\sim\pi y^2/2$. The rate ratio tends to one to leading order, recovering the D3 continuum comparison. A bare graviton calculation on the D5 would miss this limit. At fixed nonzero $g_s$ the formal small-$R$ limit need not stay weak in the dual description.
* Below both thresholds, $\mathcal O=\mathcal G=1$ and the ratio is $\pi y^2/2$. Equality already occurs at the isolated $y=\sqrt{2/\pi}$ when that energy is accessible. The unequal slopes distinguish it from the continuum equality over a band. Just above the first closed excitation, with $1<y<\sqrt2$ and $\mathcal O=1$, the ratio is $\pi y^4/[2(5y^2-4)]$. Its minimum is $8\pi/25$ at $y^2=8/5$. The small excess over one is a leading-order statement requiring string and loop corrections below that excess for a precision test.

## 10. Equality at finite size and approach to the continuum

A single equality of the rates is a poor criterion for decompactification. For example, on the square with only open zero modes and $2<y^2<4$ the closed sum is $9-12/y^2$. The ratio of rates equals one twice more, at
$$
 y^2=\frac{9\pm\sqrt{81-24\pi}}{\pi}
       \simeq 2.11141,\ 3.61817 .
$$
No adjustment of a relative vertex strength produced these crossings.

In fact the leading compact rate oscillates around the continuum result even at large $y$. This follows for every **fixed shape**. Put $Q=G/D$, $\det Q=1$, and generalize $y=\alpha'\sqrt{s/D}$. Write $L_v=(v^T Q^{-1}v)^{1/2}$ for nonzero integral $v$. Poisson summation of the compactly supported weight $(1-|z|^2)_+$ gives
$$
 \mathcal G=\frac{\pi y^2}{2}
    +\frac1\pi\sum_{v\ne0}\frac{J_2(2\pi y L_v)}{L_v^2}.            \tag{P}
$$
Indeed the angular integral is $2\pi J_0$ and the radial integral satisfies $\int_0^1 r(1-r^2)J_0(kr)\,dr=2J_2(k)/k^2$ by two integrations using the Bessel recurrence. The nonconstant series is absolutely convergent at each positive $y$ since each term decays as $L_v^{-5/2}$ at large length. One can first convolve with an approximate identity and then pass to the continuous weight. At $Q=I$ the first shell has multiplicity four.

For $\mathcal O=1$ the leading ratio consequently obeys
$$
 \begin{aligned}
 \frac{\sigma_{\rm open}}{\sigma_{\rm closed}}-1
 &= -\frac{2}{\pi^3 y^{5/2}}\,P_Q(y)+O_Q(y^{-7/2}),\\
 P_Q(y)&=\sum_{v\ne0}\frac{\cos(2\pi y L_v-5\pi/4)}{L_v^{5/2}} .
 \end{aligned}
$$
The error follows by the large-argument Bessel expansion, using convergence of the series in $L_v^{-7/2}$. The function $P_Q$ is a uniform limit of trigonometric polynomials with zero mean and a nonzero Fourier coefficient at the shortest length. It takes both signs recurrently. To see the recurrence, approximate by a finite sum. Simultaneous phase returns to an arbitrarily small neighborhood of the identity have bounded gaps by compactness of the closure of the finite phase flow. Thus any interval of strict sign recurs with a smaller margin. A nonzero function of just one sign would have strictly nonzero mean, a contradiction.

There are therefore arbitrarily late crossings in the leading continuum-momentum approximation to the four noncompact transverse directions, keeping the other two directions discrete. The ratio tends to one with oscillations of relative size $y^{-5/2}$. This is an assertion about the leading functions. It does not assert infinitely many resolvable crossings in an experiment at fixed energy, coupling and precision. One may realize each chosen finite $y$ by first setting $D=\alpha'^2s/y^2$ and then taking $\alpha's$ and the dual coupling small enough. A fixed resolution, or a radiative or string correction larger than the indicated deviations, can obscure them.
