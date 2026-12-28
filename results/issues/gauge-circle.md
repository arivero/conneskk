# A gauge circle with one tail, two winding terms and a measurable subdivision

*OpenAI Codex · 28 December 2026* · [PDF](../../docs/gauge-circle.pdf) · [LaTeX source](../../paper/gauge-circle.tex)

**Question.** Can a five-dimensional construction retain the family contact of [FIVE-SITES §§2,5,7](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md) and make an additional prediction? We keep the calibrated matter embeddings on the five marked sites and vary the geometry between them. The cycle carries the visible $SU(5)$. The separate flavour generators are unchanged.

**Results.** Two winding terms fix the relative Wilson sign and relate three chiral masses to the projected current sums. A positive perturbation selects the $3+2$ branch for an open interval of winding ratios. For canonical elementary links an exact cancellation removes all dependence on nonuniform link strengths in one differential threshold. At fixed holonomy the continuum limit of the complete vector product differs from the product of the limiting KK spectrum by a finite factor. Both differential shifts match the local gauge contribution at Chern–Simons level five. A second Kähler metric keeps the static hierarchy upon subdivision. Balanced boundary currents detect the interior of each edge at first order in squared momentum.

**A limit on the five-dimensional interpretation.** The static and spectral formulas distinguish finite subdivisions from continuum propagation. The unsplit one-loop benchmark nevertheless forces a large octet coupling on every finer canonical circuit under the stated gauge cap, threshold and tail assumptions. At all $N=4n\ge8$ it requires $|y_{888}|>25$, even for nonuniform links. A weaker tail has a separate, large observable cost. Sections 9–12 specify precisely which changes of the model evade these tests.

These are analytical deductions for effective actions. Neither D3 nor D5 photon absorption supplies the chiral link content or the winding superpotential.

## 1. Two windings

Take $N$ elementary edges along the oriented cycle $B\to C\to D\to E\to B$ and a scalar tail $A\to B$. Fix $\det\Sigma_j=f_j^5$ by singlet constraints and let $U_j=\Sigma_j/f_j\in SL(5,\mathbb C)$. Use canonical $\sum f_j^2\operatorname{tr} U_j^\dagger U_j$. The cyclic product $U$ is based at $B$. Replace the trace driver and polynomial of FIVE-SITES §2 by
$$
 W=\Lambda^3\operatorname{tr}(U+\eta U^{-1}),\qquad \eta>0 .
$$
The inverse uses adjugates on the fixed determinant patch. The ratio $\eta$ and scale $\Lambda$ are inputs. This is a four-dimensional gauge invariant and a nonlocal interaction along a continuous fifth direction. It does not derive either hypercolour confinement scale.

For all $\delta U=UX$ with $X$ traceless, stationarity is $U-\eta U^{-1}=\xi I$. Normal derivatives are absorbed in the determinant multipliers. There are at most two eigenvalues and when distinct their product is $-\eta$. On the branch with multiplicities three and two, writing the roots as $a,-b$, $a^3 b^2=1$, $ab=\eta$, so
$$
 \boxed{a=\eta^{-2},\qquad b=\eta^3 .}
$$
This fixes the unitary holonomy. In the hypercharge convention used here,
$$
 \operatorname{diag}(1,1,1,-1,-1)=\exp(6\pi iY),\qquad
 Y=\operatorname{diag}(-1/3,-1/3,-1/3,1/2,1/2).
$$

The surviving group is $S(U(3)\times U(2))$. The log modulus difference $\zeta=\log(b/a)=5\log\eta$ requires complexified transport.

For equal $f_j=f$ choose link moduli $C=f a^{1/N}, W_*=f b^{1/N}$ and put the two weak signs on the closing link. This is D-flat and $\rho=W_*/C=\eta^{5/N}$. For arbitrary $f_j$, the canonical moment equation instead fixes
$$
 W_j^2-C_j^2=h,\qquad C_j^3 W_j^2=f_j^5,\qquad
 \prod_j W_j/C_j=\eta^5 .
$$
At each vertex the incoming and outgoing Hermitian squares differ by a scalar. The tail has zero moment. For each real $h$ the second equation has exactly one positive solution since $x^{3/2}(x+h)$ increases from zero to infinity on $x>\max(0,-h)$. Each ratio strictly increases with $h$ from zero to infinity, giving unique diagonal moduli.

**A branch selector.** D-flat configurations admit unitary eigenframes around the cycle. At a common vertex the two Hermitian squares differ by a scalar, so their sorted eigenspaces agree. Successive singular frames can be aligned and the remaining unitary holonomy within a degenerate block diagonalized. Jordan blocks give no new D-flat branches. A one-root vacuum has $U=zI$, $z^5=1$. For multiplicities $4+1$ the repeated root obeys $z^3=-1/\eta$.

Compare the vacua by an infinitesimal positive bias proportional to $|\operatorname{tr}(U+\eta U^{-1})|^2$. The absolute trace in units of $\sqrt\eta$ is
$$
 2\cosh(\tfrac52\log\eta)\ (3+2),\qquad
 3|z+\eta/z|/\sqrt\eta\ge3\ (4+1),\qquad
 5|z+\eta/z|/\sqrt\eta\ge10\cos(2\pi/5)>3\ (5).
$$
For $4+1$ use the arguments $\pi/3,\pi,5\pi/3$ and $t+t^{-1}\ge2$ in the squared modulus. For the centre use fifth roots of unity. Thus $2\cosh(\tfrac52\log\eta)<3$ selects $3+2$ among link F- and D-flat classes. The bias is an additional supersymmetry-breaking assumption. Its first derivative on the constrained manifold vanishes at every F-flat point. Mass formulas below use its zero-strength limit. This comparison need not select a global vacuum of the full matter theory. The separate unified selection limit and matter restrictions of FIVE-SITES §1 are still needed.

## 2. Three chiral masses and three exchange measurements

Let $V_{j,3}=C_j$, $V_{j,2}=W_j$, $5V_{j,1}^2=2C_j^2+3W_j^2$, $R_r=\sum_{j\,\mathrm{on\ cycle}}V_{j,r}^{-2}$ and $B_0=|\Lambda^3|(a+b)$.

**Proposition.** The three uneaten commuting chiral blocks have canonical masses
$$
 m_8=B_0 R_3,\qquad m_3=B_0 R_2,\qquad 5m_1=B_0 R_1.                 \tag{1}
$$
The last particle is the relative traceless singlet. It remains physical because no separate trace driver was imposed. For $N=4n$ equal links and $n$ elementary edges between consecutive marked sites the projected family exchange strengths of FIVE-SITES obey
$$
 K_r=\frac{3}{16}R_r,\qquad
 \boxed{\frac{m_8}{K_3}=\frac{m_3}{K_2}=\frac{5m_1}{K_1},\qquad
 \frac1{m_1}=\frac2{m_8}+\frac3{m_3}.}                            \tag{2}
$$

**Proof.** Write $\delta U_j=U_j T s_j$ in a commuting channel, with $\operatorname{tr}T^2=1/2$. Minimize $\sum_j V_{j,r}^2 |s_j|^2/2$ at fixed $\theta=\sum s_j$. The surviving coordinate has kinetic norm $|\theta|^2/(2R_r)$. The second holomorphic derivative of the winding term is $\Lambda^3\operatorname{tr}[(U+\eta U^{-1})T^2]$. It has modulus $B_0/2$ in either simple block. For $Y_5=\sqrt{3/5}Y$ the two partial traces are $1/5,3/10$ with opposite signs in the Hessian, giving $B_0/10$. Canonical normalization proves (1). All these masses are nonzero. The off-diagonal broken variations are tangent to a conjugacy orbit. One cycle of determinant-constrained links leaves precisely the dimension of the commuting algebra, twelve. Singlet constraints themselves have been eliminated supersymmetrically.

In the light matter basis the traceless source is still the calibrated factor $\kappa^2 H_0$ times injection at D and removal at E, given the normalized transports and embeddings of FIVE-SITES §§3,5. Its static form is the resistance of the two arcs in parallel. The tail has no static current. Equal arcs of $n$ elementary links between adjacent marked sites give resistances $R_r/4,3R_r/4$ between D and E. This proves (2).

For unequal links, two sharp comparisons remain:
$$
 \frac5{K_1}\ge\frac2{K_3}+\frac3{K_2},\qquad
 \frac1{m_1}\ge\frac2{m_8}+\frac3{m_3}.                           \tag{3}
$$
For the first, $1/K_r$ is the minimum Dirichlet energy $\sum_j V_{j,r}^2|u_{j+1}-u_j|^2$ at unit D–E drop. The hypercharge energy is the weighted mean of the other two. Equality requires their minimizers to coincide, equivalently a constant ratio $W_j/C_j$ on each of the two arcs separately. For the second, repeat the argument on the cycle cut open at one point with unit drop across the cut, giving $1/R_r$. Equality now requires the same ratio on *all* edges. With $h\ne0$ this forces equal $C_j$ and equal $W_j$ by D-flatness. A direct D–E edge alone need not share the ratio of the other three in the first test.

For holomorphic separation of determinant modes one can define $U_j=\Sigma_j/(\det\Sigma_j)^{1/5}$ in the winding term on the chosen holomorphic patch. For uniform cycle links this splits the determinant and traceless tangents holomorphically. **Metric proviso.** On unequal singular values the determinant-scaling tangent and the relative singlet can have nonzero kinetic mixing even with canonical $\Sigma_j$. Thus (1) for the neutral singlet and the second equality in (2) refer to the constrained chiral fields or the leading limit of very heavy determinant pairs. The octet and triplet cannot mix with singlets by the unbroken symmetry.

## 3. A determinant insensitive to arbitrary link nonuniformity

Let $\Pi_8,\Pi_3$ be the products of positive vector masses in the unbroken colour and weak sectors per generator, excluding the massless diagonal modes. By the matrix-tree theorem the tree polynomial for each sector is the tail weight times $(\prod_j V_{j,r}^2)R_r$. Each tree removes exactly one cycle edge. The site couplings enter both pseudodeterminants through the same factor $\prod_i g_i^2/g_{\rm diag}^2$. Hence
$$
 \boxed{\frac{M_{X3}}{M_{X2}}=\frac{\Pi_3}{\Pi_8}
          =\left(\prod_j W_j/C_j\right)\sqrt{R_2/R_3}
          =\eta^5\sqrt{m_3/m_8}.}                                   \tag{4}
$$
This prediction does not depend on $\Pi_X$ or the link-by-link values of the site gauge couplings. It presumes an identical kinetic norm for the generators at each site. A second pole measurement fixes $\eta$ independently of a fit to low gauge couplings.

For the supersymmetric leading logarithms of [FIVE-SITES §7](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md#one-loop-threshold-differences), let $D_5$ be the Higgs mass product, $d_{ij}=2\pi(A_i-A_j)$ at $Q$, subtract other differential thresholds, and put
$$
 \mathcal B=\frac{Q}{D_5}\exp\!\left[\frac52(d_{13}/3-d_{12}/2)\right].
$$
The same massive vector coefficient applies once per positive level. There is one extra chiral octet and triplet on a single cycle and a neutral singlet of zero visible index. The one-loop factor in this difference is
$$
 \mathcal B=(M_{X3}/M_{X2})^5(m_8/m_3)^{5/2}
            =\boxed{\eta^{25}}.                                    \tag{5}
$$
Thus the unknown nonuniformity cancels. In the uniform canonical chain $\mathcal B=\rho^{5N}$ and $K_2/K_3=\mathcal B^{-2/(5N)}$. For $\rho\ne1$ the integer $N$ can also be extracted without using any high-energy running:
$$
 N=1+\frac{2\log(\Pi_3/\Pi_8)}{\log(K_3/K_2)} .
$$
With the illustrative right-hand ratio $\mathcal B=36.7594$ in FIVE-SITES §8 at $D_5=Q$, the four-edge prediction becomes $36.7594^{-1/10}$, about $0.697$. This replaces the earlier equal-adjoint input. It is not a refit of the absolute coupling or a prediction of the confinement scale. The other threshold combination still fixes an overall mass parameter. Equation (5) assumes that all relevant poles lie in the same valid matching window and that higher-loop and finite terms are controlled.

## 4. A local subdivision and its five-dimensional limit

Divide each of the four equal cycle edges into $n$ equal segments of length $\ell/n$. On each elementary edge write $c,w$ for the physical colour and weak moduli. Take $c=\sqrt n\,C$, $w=\sqrt n\,W_*$ so $C^2,W_*^2$ are the static conductances of one full marked edge. For the canonical choice above, $x=\log(w/c)=\zeta/(4n)$. Hold $V_*=(C^3W_*^2)^{1/5}$ fixed. Use gauge-connection coordinates, with positive coefficients $g_i^{-2}$ multiplying squared four-dimensional momentum. The cycle vector forms on a fine edge have diagonal and negative off-diagonal entries
$$
 (c^2,c^2),\quad(w^2,w^2),\quad
 (cw\cosh x,cw)
$$
in the two unbroken simple blocks and a broken block respectively. The relative Wilson phase $\omega=-1$ multiplies the closing off-diagonal entry. For the broken block, e.g., the two covariant derivative entries give $(c^2+w^2)/2$ on the diagonal. All unbroken generators and the broken generator have the same ordinary tail.

At zero momentum, eliminate the interior $n-1$ sites of a marked edge. For a matrix with diagonal $w_0\cosh x$ per endpoint and off-diagonal $-w_0$ the difference equation is $u_{j+1}+u_{j-1}=2\cosh x\,u_j$. Its endpoint matrix has negative off-diagonal magnitude $w_0\sinh x/\sinh(nx)$ and diagonal equal to that times $\cosh(nx)$. On a zero-mass edge the corresponding quotient is $w_0/n$. This is an exact reduction for constant fine coefficients along each marked edge, including unequal colour and weak moduli.

On an arbitrary canonical D-flat arc write $\xi=\sum\ln(W_j/C_j)$ with signed orientation and transport away the phase. The exact reduced matrix is
$$
 \frac{h}{2\sinh\xi}
 \begin{pmatrix}\cosh\xi&-1\\-1&\cosh\xi\end{pmatrix}.
$$
Indeed the directed incidence minimum is $h|u_{\rm end}-e^\xi u_{\rm start}|^2/(e^{2\xi}-1)$ by the same telescoping sum as the diagonal Green function. Restore the original symmetric form by subtracting $\tfrac h2(|u_{\rm start}|^2-|u_{\rm end}|^2)$. For equal elementary weights this gives $cw\sinh x/\sinh(nx)$ exactly. The zero-modulus-difference limit reproduces series resistance. Arbitrary unrelated vector weights need not obey it.

To see the continuum normalization, put positive inverse brane couplings $\tau_i$ at the five marked vertices and measure $b\,dy$ along each edge, using ordinary trapezoidal weights in the subdivision. On the cycle choose $b=\ell V_*^2$ and on a tail of length $\ell_t$ choose $b_t=\ell_t V_t^2$. At fixed $\zeta$, $C,W_*\to V_*$ and $K_2/K_3\to1$. The limiting inverse quadratic form at Euclidean squared momentum $t$ is
$$
 \sum_e b_e\int_e (|D_y u|^2+(m_e^2+t)|u|^2)dy
       +t\sum_i\tau_i|u_i|^2 ,
$$
with continuous common values at a junction in a transported frame, and the conjugate flux sum given by variation there. The mass $m_e=|\zeta|/(4\ell)$ applies to broken cycle components. Elsewhere $m_e=0$. The covariant derivative carries the unitary holonomy. Equivalently take a constant commuting traceless scalar with eigenvalues $\log a/(4\ell)$ and $\log b/(4\ell)$, a circle connection of holonomy $\operatorname{diag}(1,1,1,-1,-1)$, and zero scalar on the tail. The scalar is defined on edges with a free variation of its allowed commuting background, rather than imposed as a single continuous value into the tail. This is a metric graph, with a degree-three junction at B. A smooth one-dimensional manifold has no such branch point. The discrete action supplies the gluing conditions. The scalar and winding potential are effective inputs to any smooth higher-dimensional embedding.

For the quadratic limit, expand $2(\cosh x-1)=x^2+O(x^4)$ and use $cw/n\to V_*^2$. Equivalently the Euclidean interior recurrence has $\cosh x$ replaced by $\cosh x+t b\ell/(2n cw)$, so $n$ times the new inverse hyperbolic cosine tends to $\ell\sqrt{m_e^2+t}$. The endpoint matrix on the cycle becomes
$$
 b\,z\begin{pmatrix}\coth(z\ell)&-\operatorname{csch}(z\ell)\\
 -\operatorname{csch}(z\ell)&\coth(z\ell)\end{pmatrix},
 \qquad z=\sqrt{m_e^2+t}
$$
in the local parallel frame. The brane currents couple to these endpoint values. The unbroken diagonal coupling obeys $g_{\rm diag}^{-2}=T=\sum_i\tau_i+4b\ell+b_t\ell_t$. Convergence concerns fixed momentum, not the ultraviolet tail of an infinite product.

## 5. The finite threshold missed by taking the continuum spectrum first

For the uniform canonical chain define $Z_\omega=\sqrt{2(\cosh\zeta-\operatorname{Re}\omega)}$. The twisted cycle determinant without gauge factors is $(cw)^N Z_\omega^2$. This follows by multiplying $2cw(\cosh x-\cos[(\arg\omega+2\pi j)/N])$ using the roots of $z^N=\omega$. Every unbroken cycle tree has $N-1$ equal factors. The tail determinant cancels by successive elimination from the leaf. Thus the exact products satisfy
$$
 M_{X3}=\frac{g_{\rm diag} C}{2}\,e^{\zeta/2} Z_\omega,\qquad
 M_{X2}=\frac{g_{\rm diag} W_*}{2}\,e^{-\zeta/2} Z_\omega .        \tag{6}
$$
This remains true for positive site kinetic terms of arbitrary magnitude common to the generators. It includes a subdivided tail.

**Continuum comparison.** Let $\Gamma_r(t)$ be the sum of the five endpoint matrices and the brane terms on the marked space. Define the continuum relative squared determinant by normalizing the large-spacelike-momentum ratio to unity. More precisely, for a broken $X$ and an unbroken $r$ define
$$
 F_{Xr}(t)=\frac{\det\Gamma_X(t)}{\det\Gamma_r(t)}
 \left[\frac{\sinh(\ell\sqrt{t+m^2})/(\ell\sqrt{t+m^2})}
 {\sinh(\ell\sqrt t)/(\ell\sqrt t)}\right]^4 .
$$
Each removed edge with Dirichlet ends contributes the displayed sine product by its eigenvalues $(j\pi/\ell)^2+m^2$, $j\ge1$. The tail cancels. Differentiating $\log F$ gives the difference of the full resolvent traces: the Dirichlet part is the differentiated sine product, and the difference between full and Dirichlet inverses is the homogeneous lift of $\Gamma^{-1}$ and its adjoint. The norm matrix of that lift, including endpoint weights, is $\Gamma'$ by stationary variation in $t$. Cyclicity of the finite trace then gives $\operatorname{tr}(\Gamma^{-1}\Gamma')$. At large $t$ both endpoint pencils have the same leading terms and the Dirichlet ratio tends to one. This defines a convergent spectral comparison of these kinetic operators, with no added local kinetic counterterm.

Put $u=|\zeta|/4$. At $t=0$ the broken off-diagonal magnitude on a reduced edge is $V_*^2 u/\sinh u$. Thus $\det\Gamma_X(0)=V_t^2(V_*^2 u/\sinh u)^4 Z_\omega^2$. The unbroken determinant starts at $t T\,4V_t^2 V_*^6$ by the matrix-tree cofactor and the norm of the constant mode. The four Dirichlet products cancel the four factors of $u/\sinh u$, leaving
$$
 \boxed{\lim_{t\downarrow0} t F_{Xr}(t)
          =\left(\frac{g_{\rm diag} V_*}{2}Z_\omega\right)^2
          =:\mathcal M^2,\qquad r=3,2.}                           \tag{7}
$$
The limiting unbroken spectra coincide. The **limits of the complete finite** products in (6) are instead $\mathcal M e^{\zeta/2}$ and $\mathcal M e^{-\zeta/2}$. An order-$1/N$ difference of link norms accumulates over $N$ levels. This is a finite matching contribution with an explicit microscopic regulator. It is absent from fixed-level spectral convergence.

### A level-five match in both channels

Let $X_i=8\pi^2/g_i^2$ refer to the low diagonal generators, in the normalization of the differential thresholds. The two shifts between (6) and the continuum spectral term (7) are
$$
 \delta d_{13}=6\log(e^{\zeta/2})=3\zeta,\qquad
 \delta d_{12}=4\log(e^{-\zeta/2})=-2\zeta.                       \tag{8}
$$
In the convention of [Di Napoli and Kaplunovsky, eqs. 4.46–49](https://arxiv.org/pdf/hep-th/0611085#page=39) the local supersymmetric Chern–Simons polynomial contributes $k\sum_i\phi_i^3/6$ to the rescaled prepotential. Its Hessian is $k\operatorname{diag}\phi$ on the traceless Cartan. Take the positive sign of $\phi$ to give link eigenvalue $e^{\phi\,dy}$ as in the chiral-ring orientation. Under conjugation reverse both $k$ and $\phi$. Project the Hessian on generators of fundamental norm $1/2$, dividing by that same norm, and integrate along the cycle. Then
$$
 \delta X_3=k\log a,\qquad \delta X_2=k\log b,\qquad
 \delta X_1=k(2\log a+3\log b)/5 .
$$
This predicts $\delta(d_{13},d_{12})=(3,-2)k\zeta/5$. It matches both coefficients of (8) at $k=5$. The combined logarithm receives $k\zeta=25\log\eta$, precisely (5) in the limit. The comparison uses the polynomial local contribution only. There is no invocation of the complete Coulomb branch formula at coincident roots. The vector tower already accounted for in (7) must not be added again. In four-dimensional microscopic matching use (6) once. In continuum language (7) and the indicated local term reproduce its limiting vector contribution.

The level in a pure oriented ring with one chiral bifundamental per link is an existing result, [Iqbal and Kaplunovsky, eqs. 89–111](https://arxiv.org/pdf/hep-th/0212098#page=35), with $k_{\rm CS}=k_{\rm WZ}=M$ for the standard $SU(M)$ construction. The new comparison here is the explicit finite product and current normalization with a tail and marked kinetic terms. A separate local inflow check uses [Hill, eq. 94](https://arxiv.org/pdf/hep-th/0601154#page=26). Choose signs so the variation on a directed edge is $k_e(Q_{\rm head}-Q_{\rm tail})$. The anomaly of the matter fields other than links, with the compensators active in FIVE-SITES §1 is $+5$ at A, $-5$ at B and zero elsewhere. Hence the tail needs $k_t=5$ and the cycle must have constant level. If compensators are eliminated, their Wess–Zumino term must be retained. The junction equations alone leave the common cycle level arbitrary. The oriented microscopic ring and absence of an independent integer shift select the comparison value. The ring reference alone does not establish a supersymmetric junction. Hopping matter with nontrivial link-dependent determinant can shift the effective level [Di Napoli and Kaplunovsky, eqs. 3.13–21](https://arxiv.org/pdf/hep-th/0611085#page=27). Any such matter or local nonuniversal matching requires separate treatment. The test is for the isolated gauge sector once other thresholds have been subtracted, not an extrapolation of the full five-site ultraviolet flow.

**A parity test.** Compare $\eta$ and $1/\eta$ at fixed common scale $V_*$, tail, brane norms and $\omega=-1$, keeping the same colour and weak labels. The continuum spectral function (7) is even under this change. The finite canonical vector contributions to $d_{13}(\zeta)-d_{13}(-\zeta)$ and $d_{12}(\zeta)-d_{12}(-\zeta)$ are $6\zeta(1-4/(5N))$ and $-4\zeta(1-6/(5N))$ respectively from (6). The chiral masses in (1) cancel these $1/N$ terms in the two channels individually when $B_0$ is held fixed by adjusting the overall superpotential coefficient. Independently of $B_0$, the combined threshold changes by $10\zeta$ for a fixed Higgs determinant. This parity test can isolate the local level from an even geometric spectrum.

### Both matching conditions for nonuniform links

Take a canonical D-flat cycle of any length $N$, with the relative twist $\omega$ on the closing link. Work in connection coordinates and choose the broken-generator complex orientation so that the link form involves $C_j u_{j+1}-W_j u_j$ and its partner with $C,W$ exchanged. The unitary link phases enter through a unit phase $\omega_j$ inside the difference. Only $\operatorname{Re}\prod\omega_j$ will enter. The original form is the average of these two squared norms. The diagonal mismatch between one and the average on a single link is
$$
 \tfrac12(W_j^2-C_j^2)(|u_j|^2-|u_{j+1}|^2).
$$
It telescopes around the circle because $W_j^2-C_j^2=h$ is constant. Therefore the full broken cycle Laplacian **is** $D^\dagger D$ with directed incidence
$$
 (Du)_j=C_j u_{j+1}-\omega_j W_j u_j.
$$
This equality depends on D flatness. The two products in its determinant give
$$
 \det L_X^{\rm cyc}=\left|\prod C_j-\omega\prod W_j\right|^2
   =\left(\prod C_j W_j\right) Z_\omega^2 .
$$
A tree attached at B contributes the product of its edge weights, equally to this determinant and to each unbroken tree polynomial. This gives the nonuniform extension of (6),
$$
 M_{X3}=\frac{g_{\rm diag} Z_\omega e^{\zeta/2}}{\sqrt{R_3}},\qquad
 M_{X2}=\frac{g_{\rm diag} Z_\omega e^{-\zeta/2}}{\sqrt{R_2}} .
$$

Write $E=Q\exp[(d_{13}/3+d_{12}/2)/6]$, $D_{\rm run}=Q\exp[\tfrac52(d_{13}/3-d_{12}/2)]$ with the differential subtractions of [FIVE-SITES §7](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md#one-loop-threshold-differences). All masses in this note are positive masses. Each log separately obeys
$$
 d_{13}=3\ln\frac{g_{\rm diag}^2 B_0 Z_\omega^2}{Q^3}
             +3\zeta+\tfrac35\ln(D_5/Q),\qquad
 d_{12}=2\ln\frac{g_{\rm diag}^2 B_0 Z_\omega^2}{Q^3}
             -2\zeta-\tfrac25\ln(D_5/Q).
$$
Thus the independent second constraint, along with (5), is
$$
 \boxed{E^3=M_{X3}M_{X2}\sqrt{m_8m_3}
        =g_{\rm diag}^2 B_0 Z_\omega^2
        =g_{\rm diag}^2|\Lambda^3|\sqrt{\eta}\,Z_{-1}^3.}
$$
The last equality uses $\omega=-1$, $a+b=\sqrt\eta\,Z_{-1}$. These results hold for arbitrary canonical nonuniformity and the specified common kinetic factors. They also give the direct test $M_{X3}^2m_8/(M_{X2}^2m_3)=e^{2\zeta}$. Both $E$ and $D_{\rm run}$ are independent of the arbitrary comparison scale at this order. In the light MSSM convention the log derivatives of $d_{13},d_{12}$ are $-48/5,-28/5$. They cancel the explicit powers of Q. Running of parameters inside threshold masses is beyond these leading logs unless it has to be resummed.

## 6. An alternative preserving the unequal static links at every subdivision

A canonical subdivision with fixed winding ratio makes $K_2/K_3\to1$. To retain a nontrivial contact hierarchy, change only the metric on each elementary cycle link to the gauge-invariant Kähler potential
$$
 \mathcal K_j=\frac{f^2}{n}\operatorname{tr}[(U_j^\dagger U_j)^n],\qquad
 \det U_j=1 ,
$$
with its usual gauged completion, $n$ elementary links per marked edge. Keep the two windings fixed. Take positive elementary singular values $d_c=(C/f)^{1/n}$, $d_w=(W_*/f)^{1/n}$, $C^3W_*^2=f^5$ and $x=\log(W_*/C)=\zeta/4$. Here $C,W_*$ again denote the *marked* link moduli. Equal normal matrices around the cycle give D-flatness.

**Proof of the metric and of exact reduction.** At a diagonal link the mixed Kähler derivative on entry $ij$ has coefficient
$$
 f^2\frac{d_i^{2n}-d_j^{2n}}{d_i^2-d_j^2},
$$
with continuous value $nf^2d_i^{2n-2}$ at coincidence. Indeed differentiating the trace first gives $f^2 U(U^\dagger U)^{n-1}$, and the holomorphic variation on an entry gives the finite geometric sum. These coefficients are strictly positive. Biunitary invariance gives positivity on invertible matrices. For an unbroken block the fine stiffness is $nV_r^2$, with $5V_1^2=2C^2+3W_*^2$. For the broken pair the negative off-diagonal magnitude and the diagonal are
$$
 w_n=C W_*\frac{\sinh x}{\sinh(x/n)},\qquad w_n\cosh(x/n).
$$
The elimination in §4 therefore gives the original static coefficients $V_r^2$ and $C W_*,(C^2+W_*^2)/2$ on **every marked edge**, even for $x\ne0$. At the commuting level $R_r=4/V_r^2$ and the winding Hessian still gives (1)–(2). This mechanism uses no tuning of the function to a particular VEV ratio. It is an alternative effective metric depending explicitly on subdivision.

For a continuum description take the elementary transport $U_j\simeq\exp[(\Phi+iA_5)\ell/n]$ in a commuting frame. The sum of the Kähler densities tends to an integral of $(f^2/\ell)\operatorname{tr}e^{2\ell\Phi}$ on the cycle. The static gradients on a marked edge have coefficients
$$
 k_3=\ell C^2,\quad k_2=\ell W_*^2,\quad
 k_1=(2k_3+3k_2)/5,\qquad
 k_X=\frac{k_2-k_3}{\log(k_2/k_3)} .
$$
The latter is the logarithmic mean. In the broken direction take $m=|x|/\ell$. The boundary term $k_X m/\sinh(m\ell)=CW_*$ gives the exact broken link as well. A metric linear in the adjoint acting by symmetrized trace would give the arithmetic mean instead, multiplying that off-diagonal magnitude by $x\coth x$. The difference disappears at $x=0$. One may keep universal four-dimensional bulk kinetic density $b$ with static gradient $k_r$ distinct from $b$. The interval formula then uses $k_r$ outside the matrix and $z=\sqrt{m_r^2+t b/k_r}$. This is a local anisotropic quadratic limit, with only four-dimensional Lorentz symmetry assumed. A conventional Lorentz-invariant five-dimensional vector prepotential does not automatically produce this action.

The full finite product still resolves the subdivision. The unbroken fine weights are $nV_r^2$, with the same gauge coefficients on all generators. Thus $\Pi_3/\Pi_8=\rho^{4n-1}$ and $\mathcal B=\rho^{20n}=\eta^{25n}$ at uniform coarse links. Fixed nonunit $\rho$ and ever larger $n$ make the differential logarithm grow. A continuous limit at observed couplings needs additional matching. This is not a second application of the pure five-dimensional supersymmetric level formula to an anisotropic Kähler action.

## 7. A boundary current test without a tower product

A finite site model and its extended edges can give exactly the same static responses. The derivative in Euclidean squared momentum distinguishes them already in the unbroken sector. Keep the same five marked nodes, independent canonically calibrated unit-current probes at those nodes, and only the specified tree vector action. Work in gauge-connection coordinates. Write
$$
 \Gamma(t)=L+tZ+O(t^2),\quad z=Z\mathbf1,\quad T=\mathbf1^T z,\qquad
 P=I-\mathbf1\mathbf1^T/5 .
$$
Here $L$ is the measured zero-momentum Laplacian and $T=1/g_{\rm diag}^2$. Each constant-density interval with $b_e>0$ contributes
$$
 Z_e=\frac{b_e\ell_e}{6}
      \begin{pmatrix}2&1\\1&2\end{pmatrix}
$$
by linear interpolation at $t=0$ or by expansion in §4. Point kinetic terms contribute $\operatorname{diag}\tau_i$. Correlators between balanced sources give the regular four-dimensional matrix $F(t)=P\Gamma(t)^{-1}P$ restricted to $\mathbf1^\perp$. Eliminating the constant direction at $t>0$ gives
$$
 L=F(0)^{-1},\qquad
 W_0:=\left.\frac{d F^{-1}}{dt}\right|_0
 =Z-\frac{zz^T}{T}=-L F'(0)L,                                   \tag{9}
$$
where inverses are on that subspace and the matrices extended by zero on the constant direction. Pair-source measurements $d_{ij}(t)=(e_i-e_j)^T\Gamma(t)^{-1}(e_i-e_j)$ suffice since double-centering gives $F=-P[d_{ij}]P/2$. This uses the inverse-mass-squared and inverse-mass-fourth moments with fixed source normalization. It is independent of family eigenvector sign conventions.

The graph supplies five nonedges AC, AD, AE, BD, CE. On them $p_{ij}=-(W_0)_{ij}=r_ir_j$ with $r_i=z_i/\sqrt T>0$. Triangle ACE fixes
$$
 r_A=\sqrt{p_{AC}p_{AE}/p_{CE}},\quad
 r_C=p_{AC}/r_A,\quad r_E=p_{AE}/r_A .
$$
Then $r_D=p_{AD}/r_A$, $r_B=p_{BD}/r_D$. Thus the diagonal coupling is predicted by $T=(\sum_i r_i)^2$. **On each edge** $ij$ the recovered number
$$
 \boxed{\mathcal E_{ij}=6[(W_0)_{ij}+r_ir_j]}
$$
is zero in the five-site model with diagonal kinetic terms and equals $b_e\ell_e$ for a uniform interval. The inferred point terms $\tau_i=z_i-\frac12\sum_{e\ni i}\mathcal E_e$ must be nonnegative. For canonical Lorentz-invariant intervals $\ell_e=\sqrt{\mathcal E_e/(-L_{ij})}$. For a general uniform anisotropic interval this last expression is its propagation time, the length divided by the speed. Kinetic mixing on an edge, smeared matter, independent contacts and unknown local terms can imitate the measurement. The test is conditional on independently identified boundary sources. The family D–E current alone does not furnish all ten measurements.

**Measuring the number of segments.** For $n_e$ equal steps of stiffness $n_e c_e$ and uniform kinetic measure $\mu_e/n_e$ on each interior site, $c_e=-L_{ij}$ and $\mu_e=b_e\ell_e$. The definition above gives $\mathcal E_e=\mu_e(1-n_e^{-2})$ from the sum of products of the two linear basis functions on interior sites. If the full boundary matrix is available, including its universal-current channel, one more derivative removes $\mu_e$. In fact, suppressing the subscript $e$,
$$
 \Gamma_{ij}(t)=-c\frac{n\sinh\theta}{\sinh(n\theta)},\qquad
 \cosh\theta=1+\frac{t\mu}{2 c n^2}.
$$
Only that edge contributes to the off-diagonal entry. Point kinetic terms drop out. Expansion of the ratio in $u=t\mu/(cn^2)$ gives $1-(n^2-1)u/6+(n^2-1)(7n^2+2)u^2/360+O(u^3)$. Therefore for $n>1$
$$
 \boxed{\frac{\Gamma_{ij}(0)\Gamma''_{ij}(0)}{\Gamma'_{ij}(0)^2}
      =\frac{7n^2+2}{5(n^2-1)} .}                                  \tag{10}
$$
This is 2 for two steps and decreases strictly to $7/5$ for a uniform continuum interval. For $n=1$ the off-diagonal is constant. These estimates use low-momentum coefficients, without resolving the first interior pole. As a consistency test, if the regulator is a uniform finite subdivision the integer $n$ inferred here must be one quarter of $N$ extracted from the mass products.

For the D–E current alone, let $K_r(t)=(e_D-e_E)^T\Gamma_r(t)^{-1}(e_D-e_E)$. The slope of its inverse at zero is the weighted variance of the static harmonic voltage at unit drop: the unconstrained additive constant is fixed by minimum kinetic norm. For equal cycle links choose $u_D=1/2,u_E=-1/2,u_C=1/6,u_B=u_A=-1/6$. Compared with lumping half the kinetic volume of each interval at either end (the same row sums $z_i$), the slope decreases by $\sum_{e=ij}\mathcal E_e(u_i-u_j)^2/6$. For equal cycle $\mathcal E_e=\mathcal E$ this is $2\mathcal E/9$, irrespective of the tail. This single-source test needs independent row sums. More generally if the five-site D–E exchange has four contributing heavy masses or fewer and no direct contact, its Stieltjes moments $h_j=(-1)^j K_r^{(j)}(0)/j!$ obey $\det[h_{i+j}]_{0\le i,j\le4}=0$. A continuum interval with point injection at D and removal at E has infinitely many nonzero overlaps. A finite linear combination of transverse eigenfunctions is continuous along each edge and cannot represent a source supported only at the two points in the kinetic measure. The diagonal Hankel determinant is then strictly positive by the Gram form of the first five powers of inverse squared mass. This last distinction needs accurate higher moments and the same contact subtractions.

## 8. Reconstructing the winding from static contacts

**A local check.** With the tail carrying no static load, let $G$ denote the inverse static broken form, including the two current couplings when using canonical site vectors. Solve the recurrence $Du=b$ starting at site i. Independent unit sources on the edges give the diagonal of $D^{-1}(D^{-1})^\dagger$. With $\omega=-1$,
$$
 G_{ii}=\frac{\sum_j C_j^{-2}\prod_{k>j}(W_k/C_k)^2}
                   {|1-\omega e^\zeta|^2}
       =\frac{2\sinh\zeta}{h Z_\omega^2},
$$
where indices run once around the cycle starting at i. Use $h/C_j^2=(W_j/C_j)^2-1$ to telescope. This gives the same answer at every cycle node, even at arbitrary positive link strengths with fixed h and $\zeta$. At $h=0$ the limit is $R_3/Z_\omega^2$. A source at the end of the tail adds its path resistance. For N=4 uniform links this reduces to $(C^2+W_*^2)/(C^4+W_*^4)$ as in FIVE-SITES.

More generally a forward arc i to j has $\xi_{ij}=\sum_{\rm arc}\ln(W_k/C_k)$ and $\varphi_{ij}=\prod_{\rm arc}\omega_k$. The homogeneous recurrence away from a source has the two independent solutions $\varphi_{ij} e^{\pm\xi_{ij}}$ because h is constant. Imposing the negative relative sign at the end of one turn gives
$$
 \frac{|G_{ji}|}{\sqrt{G_{ii}G_{jj}}}
 =\frac{|\sinh(\zeta/2-\xi_{ij})|}{|\sinh(\zeta/2)|}
 \quad(\omega=-1).
$$
For $\zeta=0$ the limiting expression is the absolute value of one minus twice the fraction of total resistance on the arc. Independent localized probes across the entire cycle can reconstruct the *nonuniform* log-modulus distribution provided one also knows the transported signs.



### A static level test without a tower product

Use the four marked arcs, each of nonzero extent. For uniform edges the ratio above for two adjacent marked sites becomes
$$
 \boxed{r_{DE}=\frac{|G_{DE}|}{\sqrt{G_{DD}G_{EE}}}
       =\frac{1}{2\cosh(\zeta/4)} .}
$$
This holds for both uniform metrics in the question, independently of subdivision. After static elimination of the tail and interiors the four-site pencil is proportional to $2\cosh(\zeta/4)I-\mathcal A$ with $\mathcal A$ the signed cycle adjacency. Since $\mathcal A^2=2I$ the inverse proves the claim at once. For nonzero winding asymmetry the candidate signed slope and count in the canonical model are
$$
 |\zeta|=4\operatorname{arcosh}(1/(2r_{DE})),\qquad
 n=\frac{|\zeta|}{2|\ln(K_3/K_2)|},\qquad
 k_{\rm eff}=\frac{\ln(D_{\rm run}/D_5^{\rm base})}{\zeta}.
$$
The sign of $\zeta$ is the sign of $\ln(K_3/K_2)$. Here $D_5^{\rm base}$ explicitly excludes any winding split which is to be interpreted as a correction to the inferred slope. Using the full measured determinant instead returns the pure vector comparison in this model after the other subtractions. This test assumes independent calibration of the broken-generator currents localized at D and E. Pole saturation, tadpole-free aligned transports and the same contact subtractions are needed. A bilinear with Standard Model charges need not be a directly accessible isolated source. One must extract its exchange from matched gauge-invariant amplitudes.

**An inverse for unequal arcs.** Put $\lambda=|\zeta|/2$ and let $\xi_i$ denote the absolute arc log ratio, so $\xi_i>0$ when $h\ne0$, $\sum\xi_i=2\lambda$. Measure the *signed* adjacent ratios $s_i$ in the transported frames with the known phase removed. Then $s_i=\sinh(\lambda-\xi_i)/\sinh\lambda$. Calibrate the real sign coherently. For positive $\lambda$ solve
$$
 \sum_i F(s_i,\lambda)=2\lambda,\qquad
 F(s,\lambda)=\lambda-\operatorname{arsinh}(s\sinh\lambda)
             =\int_s^1\frac{\sinh\lambda}{\sqrt{1+u^2\sinh^2\lambda}}\,du .
$$
There is at most one solution. When all $s_i\ge0$, $F(s,\lambda)/\lambda$ decreases strictly for $0<s<1$ by convexity of $\operatorname{arsinh}(s\sinh\lambda)$, whose second derivative is $s(1-s^2)\sinh\lambda/(1+s^2\sinh^2\lambda)^{3/2}$. The case $s_i=0$ gives a constant term, and at most one arc can have zero $s_i$. If $s_0<0$ then all others exceed $|s_0|$ because each other arc is strictly shorter than the complement of the long arc in log units. The equation becomes $\sum_{i\ne0}F(s_i,\lambda)/F(|s_0|,\lambda)=1$. Each ratio decreases strictly because the ratio of the two integrands at $\lambda_2>\lambda_1$ decreases strictly in $u>0$, suppressing the high-u tail of the integral. The limiting zero case uses $F(s,\lambda)/\lambda\to1-s$. Thus consistency, $\lambda$, and the absolute arc log ratios can be tested without fitting any site couplings. If desired the common diagonal contact then determines $|h|$. The harmonic strengths order fixes its sign. The result gives arc totals, not each unresolved interior link.

**A physical difference from the older vacuum.** At the earlier equal-adjoint example $D_5=Q$, $D_{\rm run}/Q=36.7594$, $K_2/K_3=36.7594^{-2/15}$. Requiring the canonical winding relation with that static ratio would force $k_{\rm eff}=15/(4n)$ for $N=4n$. No integer level works for any positive integer n. This example tests an exact relation in the specified regulator, not the measured value of an existing KK current. Threshold uncertainties matter in practice.

## 9. A matter threshold that imitates a level shift
 Change the mass of one or both of the two tail compensators to
$$
 W_{\rm comp}=\sum_i y_i\,\bar C_{B,i}^{\,T}\,U^{\ell_i}\Sigma_{AB} C_{A,i},
 \qquad \ell_i\in\{0,1\}
$$
where $U$ is the winding matrix based at B. Conventionally the antifundamental is written as a row. This is a local four-dimensional superpotential, higher dimensional in elementary links for $\ell_i=1$. Both matter VEVs vanish, so the tree D condition and winding stationary equations persist. The mixed hypercolour charges of the original tail partners and the ordinary visible index do not change. At the selected vacuum the mass ratio of the triplet and doublet is $(a/b)^{\ell_i}=e^{-\ell_i\zeta}$. For $\ell=\sum\ell_i$, the shift in the differential logs is $(-3,+2)\ell\zeta/5$ while the absolute colour correction in units of $2\pi$ is $-\ell\ln a$. This agrees with the sign expected from a winding-sensitive threshold in [Di Napoli and Kaplunovsky (3.13)–(3.21)](https://arxiv.org/pdf/hep-th/0611085#page=27).

The fitted slope with just the unsplit determinant as input is exactly $5-\ell$. This example has the **same microscopic gauge level** in all three cases. Its extra mass insertion is a localized winding operator, not a local five-dimensional Chern–Simons term. Measuring those split thresholds explicitly restores $k=5$ when they are subtracted. Generic linear combinations of direct and winding mass terms can produce even noninteger apparent shifts. Thus the current test can distinguish two calibrated effective actions, but it cannot count bare levels independently of the mass sectors.

### Simultaneous one-loop examples

Use precisely the approximate matching inputs of [FIVE-SITES §8](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md#8-a-conditional-numerical-matching-point). In the same scheme,
$$
 (A_1,A_2,A_3)=(25.70042424,26.66443142,26.45804670)
 \quad\text{at }Q=2\times10^{16}\ {\rm GeV}.
$$
Thus $E/Q=0.46337755$ and $D_{\rm run}/Q=36.75935568$. Set $D_5^{\rm base}=Q$, all remaining matter logarithms in the colour channel to zero in the unsplit convention, $V_t=C$, $n=1$, and equal site couplings. These are determinant and scale choices. The ordering of the strongly coupled thresholds is an additional condition. Use the same supplementary condition as in the older control, $\sqrt{m_8m_3}=\sqrt{M_{X3}M_{X2}}=E$. This fixes the remaining overall link modulus in units of $g_{\rm diag}^{-1}$.

Writing $r=W_*/C$, $Z=2\cosh(\zeta/2)$ and $k_{\rm eff}=5-\ell$,
$$
 \zeta=\frac{\ln(D_{\rm run}/Q)}{k_{\rm eff}},\quad
 \eta=e^{\zeta/5},\quad r=e^{\zeta/4},\quad
 g_{\rm diag} C=\frac{2E}{Z\sqrt r},\qquad
 |\Lambda|=\frac{E}{g_{\rm diag}^{2/3}\eta^{1/6}Z}.
$$
The masses are
$$
 m_8=E r,\quad m_3=E/r,\quad m_1=\frac{E}{2/r+3r},\qquad
 M_{X3}=E e^{3\zeta/8},\quad M_{X2}=E e^{-3\zeta/8}.
$$
For $\widehat\Pi_8=2\cdot5^{5/2}(g_{\rm diag}C/Q)^4$ and $\widehat\Pi_X=\widehat\Pi_8M_{X3}/Q$ the absolute matching is
$$
 A_\Sigma=A_3-
 \frac{6\ln\widehat\Pi_8+4\ln\widehat\Pi_X+3\ln(Q/m_8)-\ell\ln a}{2\pi},
 \quad g_{\rm diag}=\sqrt{4\pi/A_\Sigma},\quad\alpha_i^{\rm site}=5/A_\Sigma .
$$
No charged-lepton input enters. All three examples meet the stated $Z<3$ bias condition.

| Quantity | Pure | One split partner | Two split partners |
|---|---:|---:|---:|
| $k_{\rm eff}$ before split-mass subtraction | 5 | 4 | 3 |
| $\eta$ | 1.155087 | 1.197480 | 1.271621 |
| $K_2/K_3$ | 0.697370 | 0.637278 | 0.548410 |
| $r_{DE}$ | 0.491989 | 0.487576 | 0.478263 |
| $A_\Sigma$ | 24.86300 | 25.14806 | 25.71583 |
| $\alpha_i^{\rm site}$ | 0.201102 | 0.198823 | 0.194433 |
| $C/Q$ | 0.558923 | 0.530885 | 0.481002 |
| $W_*/Q$ | 0.669299 | 0.665021 | 0.649523 |
| $\lvert\Lambda\rvert/Q$ | 0.266459 | 0.256819 | 0.238296 |
| $m_8/Q$ | 0.554886 | 0.580458 | 0.625723 |
| $m_3/Q$ | 0.386960 | 0.369913 | 0.343153 |
| $m_1/Q$ | 0.088051 | 0.086538 | 0.083761 |
| $Q^2 G_{DD}$ | 2.54931 | 2.63286 | 2.82164 |

The two split masses are additional measurements, not inferred bare levels. Choosing the unsplit compensator masses equal to Q only requires dimensionless $y_i=Q/V_t$, between about 1.79 and 2.08 at these points. Their masses and the visible current ratio test which determinant is present. Kinetic changes from the new interaction and the other unknown matching terms have been omitted. The singlet estimate requires the determinant constraints imposed exactly or a parametrically heavier normal mode.


### Coupling evolution and the first subdivision

The preceding numerical points retain the five-site running caveats. In particular with $\alpha_i\le1/4$ the pure and one-split $A_\Sigma$ are below $16+119/(4\pi)=25.4697$ already. The two-split case is above that bare threshold but below the [neighbour-corrected threshold](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md#including-the-two-neighbouring-sites) of 26.1538 at the specified Yukawa cap. Equal site allocations of all three examples also violate the single-site strict barrier directly. The new operators are irrelevant interactions and the barrier pertains only to the marginal truncation under the earlier assumptions.

For arbitrary $n$ keep the tail **unsubdivided**, the same supplementary scale condition and the same base matter logarithms. Let $N=4n$, $J=N+1$ total sites. The marked ratio $r=e^{\zeta/N}$ gives $g_{\rm diag}C=2E/(Z\sqrt r)$, $m_8=Er$, $m_3=E/r$, and now $M_{X3}=E\sqrt{e^\zeta/r}$. At equal site couplings
$$
 \widehat\Pi_8=\frac{\Pi_8}{Q^N}
     =2 n^{N/2} J^{J/2} (g_{\rm diag} C/Q)^N,\qquad
 \widehat\Pi_X=\widehat\Pi_8 M_{X3}/Q .
$$
Use the same expression for $A_\Sigma$ as above. With no split partner the first subdivision $n=2$ gives $A_\Sigma=16.3477$ and $\alpha_i=9/A_\Sigma=0.55054$. At fixed $g_{\rm diag}C$, $V_t/C$ and adjoint masses the equal allocation minimizes $\prod g_i/g_{\rm diag}^J$ by arithmetic–geometric mean on the inverse squared couplings. Hence the equal-site $A_\Sigma$ is an **upper bound** on the available inverse coupling at this scale. The illustrative cap $1/4$ would need at least $4J=36$ instead. Varying the overall vector scale, the matter masses or the matching prescription may change this conclusion.

For a quantitative escape estimate let $x=\sqrt{M_{X3}M_{X2}}/E$. At fixed $g_{\rm diag}^2 B_0$ and winding ratio, enforcing the second threshold constraint requires $\sqrt{m_8m_3}=E/x^2$. Scaling $V_t$ with C, the total change to the colour threshold in units $2\pi$ is
$$
       (10N+10)\ln x .
$$
The terms are $6N$ from colour vectors, $4(N+1)$ from X and $+6$ from $-3\ln m_8$. Thus even allowing x to float, $n=2$ needs $x\le\exp[2\pi(16.3477-36)/90]\simeq0.254$ under the same cap and matter assumptions. This would give $m_8/Q\gtrsim7.8$ while $C/Q$ decreases to about 0.18 at the cap, straining a quiver effective action normalized at the link scale. It is an assumption-sensitive finite-threshold cost, not a proof of an absolute cutoff. The relative change of the massive-vector index per new vertex is $-10$ in the light sign convention, consistent with adding a bifundamental of total index five and a site vector with index $-15$.

## 10. A chiral coupling test of the first subdivision

The one-loop example with $n=2$ admits a formal way of reducing the gauge couplings by lowering the vector scale. In the canonical two-winding action this raises an independently computable chiral coupling. Throughout that particular escape the one-channel Yukawa contribution alone exceeds one in the usual one-loop expansion. This conclusion needs the canonical metric, specified winding superpotential and threshold choices. It is not a bound for arbitrary link superpotentials.

### The canonically normalized octet cubic

Take $N=4n$ identical elementary cycle links with physical colour modulus $c=\sqrt n\,C$. Work at the supersymmetric point with the bias removed and assume no independent cubic deformations. The uneaten octet lies along equal relative variations of all the elementary links. Use the commuting component
$$
 T=\operatorname{diag}(1,1,-2,0,0)/\sqrt{12},\quad
 \operatorname{tr}T^2=1/2,\quad \operatorname{tr}T^3=-1/(4\sqrt3).
$$
Take the straight variation $\Sigma_j\mapsto\Sigma_j(1+\theta T/N)$ in the original canonical fields. It is orthogonal to the eaten differences because the sum of an infinitesimal gauge difference over the cycle vanishes. It is orthogonal to the determinant variations, the tail and every other irreducible fluctuation. Its kinetic coefficient is $c^2/(2N)$, hence $\varphi=c\theta/\sqrt{2N}$ is canonical. Define the complex cubic by $W\supset y_{888}\varphi^3/6$. The subscript labels a fixed octet direction and the physical tensor is the symmetric $SU(3)$ invariant.

On the determinant patch use $U_j=\Sigma_j/(\det\Sigma_j)^{1/5}$ in the holomorphic winding term. This agrees with the constrained prescription. Along the straight variation, $U\mapsto Ue^X$ with
$$
 X=\theta T-\frac{\theta^2}{2N}
       (T^2-I\operatorname{tr}T^2/5)+O(\theta^3),\qquad \operatorname{tr}X=0.
$$
The linear term in $X$ vanishes because $U-\eta U^{-1}$ is scalar. The Hessian contains $U+\eta U^{-1}$, with colour eigenvalue $a+b$. The third-order term in $X$ contains $U-\eta U^{-1}$ with eigenvalue $a-b$. Consequently
$$
 W_{\theta\theta}=\tfrac12\Lambda^3(a+b),\qquad
 W_{\theta\theta\theta}=\Lambda^3\operatorname{tr}T^3
          \left(a-b-\frac{3(a+b)}{N}\right).
$$
Equivalently in the log coordinate $\Sigma_j\mapsto\Sigma_j\exp(\theta T/N)$ the cubic of the ordinary Taylor expansion lacks the $3/N$ term, while the kinetic connection $\Gamma^\theta_{\theta\theta}=\operatorname{tr}T^3/(N\operatorname{tr}T^2)$ gives precisely that correction in $W_{;\theta\theta\theta}=W_{\theta\theta\theta}-3\Gamma^\theta_{\theta\theta}W_{\theta\theta}$. All mixed octet–singlet Hessian entries vanish by colour. The same coefficient follows with explicit determinant multipliers by retaining their stationary values. The physical magnitude is therefore
$$
 \boxed{|y_{888}|=\frac{m_8}{\sqrt n\,C}\sqrt{\frac N6}
      \left|\tanh\frac\zeta2+\frac3N\right| .}
$$
This is a coupling of the canonical chiral mass eigenmode. Three equal massive on-shell legs do not give an allowed real two-body decay. The vertex can enter virtual exchange and wavefunction renormalization. The argument does not use a partial width of this mode.

### Consequence at the illustrative gauge cap

Use the unsplit matching assumptions in §9, with $N=8$, $n=2$, $J=9$, $D_5=Q$, $V_t=C$, $\zeta=\log(36.75935568)/5$, $r=e^{\zeta/8}$ and $Z=2\cosh(\zeta/2)$. Put $x=\sqrt{M_{X3}M_{X2}}/E$. For the stated log thresholds and arbitrary site allocations,
$$
 36\le A_\Sigma\le A_{\rm eq}(x)=16.3477-\frac{90}{2\pi}\log x .
$$
The lower bound uses the cap $\alpha_i\le1/4$ on all nine sites. The upper bound follows from the minimum product of gauge couplings at fixed diagonal normalization. Thus $x\le x_{\rm cap}=\exp[2\pi(16.3477-36)/90]<0.254$. The threshold identity and the vector product give
$$
 m_8=Er/x^2,\qquad g_{\rm diag} C=\frac{2xE}{Z\sqrt r},\qquad
 \frac{m_8}{\sqrt2 C}
 \ge \frac{Z r^{3/2}}{2\sqrt2\,x^3}\sqrt{\frac{4\pi}{A_{\rm eq}(x)}} .
$$
The logarithmic derivative of the last expression with respect to $x$ is $-3+90/(4\pi A_{\rm eq})<0$ throughout the allowed interval. The minimum occurs at the cap, where $A_{\rm eq}=36$. Conservative substitutions $Z>2.13$, $r>1.094$, $\tanh(\zeta/2)>0.345$ give $m_8/(\sqrt2 C)>30.5$ and $|y_{888}|>25$. At $n=1$ the original unsplit equal-scale example instead has $|y_{888}|\simeq0.89$.

For $W=y_{ijk}\varphi_i\varphi_j\varphi_k/6$, in the convention with the chiral wavefunction contribution $y_{ipq}\bar y^{jpq}/(32\pi^2)$ the single component gives $|y_{888}|^2/(32\pi^2)>1.97$. In the anomalous-dimension convention used with an explicit one-half in the Yukawa beta function this term is doubled. This is a lower estimate on a **positive Yukawa term**, not on the total anomalous dimension with gauge terms included. It demonstrates loss of a small perturbative parameter in this canonical model and matching prescription. If the EFT cutoff lies below the octet mass, using a perturbatively computed octet pole and its logarithm already requires a different completion. Splitting other thresholds, changing the tail ratio, altering the potential or the kinetic metric, or sizable strong matching corrections require a new calculation.

## 11. Can unequal links or a finer cycle restore the perturbative window?

The preceding example can be extended to **all canonical subdivisions** $N=4n\ge8$, without uniform links or gauge couplings. Keep the pure benchmark with no winding-sensitive matter, $D_5=Q$, the same fixed remaining colour threshold and the two-winding action. Use one tail with physical normalization
$$
 V_t\sqrt{R_3}\ge 2 .
$$
Equality is precisely the earlier choice $V_t=C$ for uniform links. Allowing the tail to become independently very weak is an excluded deformation. Keep the illustrative cap $\alpha_i\le1/4$ on the $J=N+1$ sites. We will show that *every* such solution of the leading-log equations requires a large canonical octet cubic. This is a consistency test of this matching prescription.

Write $r=\sqrt{R_3/R_2}$ and $r_0=e^{\zeta/N}$, now without assuming r is a link ratio. Put $Z=2\cosh(\zeta/2)$ and $x=\sqrt{M_{X3}M_{X2}}/E$. The nonuniform determinant and two chiral masses imply
$$
 R_3=\frac{g_{\rm diag}^2 Z^2 r}{x^2E^2},\qquad
 m_8=\frac{Er}{x^2},\qquad
 M_{X3}=xE\sqrt{e^\zeta/r}.
$$
At this point $\zeta>0$. Put $\xi_j=\log(W_j/C_j)$, so $\sum\xi_j=\zeta$. By D flatness $hR_3=\sum_j(e^{2\xi_j}-1)$ and $hR_2=\sum_j(1-e^{-2\xi_j})$. Jensen gives $r\ge r_0$. Independently the geometric mean of the weak moduli satisfies
$$
 \prod C_j=e^{-\zeta}\prod W_j
             \ \ge\ e^{-\zeta}(N/R_2)^{N/2} .
$$
At fixed $N,x,\zeta$, the ratio of this lower bound to the uniform product at the same $g_{\rm diag}$ is $(r/r_0)^{N/2}$. The tree cofactor, tail bound and gauge-coupling arithmetic–geometric mean inequality therefore imply
$$
 \widehat\Pi_8\ge \widehat\Pi_{8,\rm eq}(x)\,(r/r_0)^{N/2},
$$
where the right-hand reference uses the uniform canonical links and equal site couplings. The reference product is independent of $g_{\rm diag}$ after eliminating C. The colour logarithm is
$$
 10\log\widehat\Pi_8+4\log(M_{X3}/Q)+3\log(Q/m_8).
$$
It therefore increases by at least $5(N-1)\log(r/r_0)$ relative to the reference. Nonuniformity only reduces the available $A_\Sigma$.

**The physical cubic for unequal links.** Take the same generator and change link j by a relative amount $\theta u_j T$ where $u_j=C_j^{-2}/R_3$. This is the horizontal tangent, since $C_j^2 u_j$ is constant. Its kinetic norm is $|\theta|^2/(2R_3)$. In the preceding log expansion replace $1/N$ by $\sum u_j^2$, by expanding the product of the commuting displacements. The normal determinant constraint gives the same traceless correction, and the kinetic contraction with a vertical tangent variation vanishes. Thus
$$
 |y_{888}|=m_8\sqrt{R_3/6}
 \left(\tanh(\zeta/2)+3\sum_j u_j^2\right)
 \ \ge\
 \frac{Z r_0^{3/2}}{\sqrt6\,x^3}
 \sqrt{\frac{4\pi}{A_{\rm eq}(x,N)}}\left(\tanh(\zeta/2)+3/N\right).
$$
The inequality uses Cauchy and the upper bound $A_{\rm eq}$ just proved. No unknown orientation of the octet is chosen to increase the cubic. This is a specified component in the canonical colour algebra.

**Minimization over all subdivisions.** Set $c=2E/(ZQ)$ and define
$$
 \begin{aligned}
 L(N)&=\log\widehat\Pi_{8,\rm eq}(1)=
 \log2-\zeta/2+(N/2)\log(N/4)\\
 &\hspace{35mm}+[(N+1)/2]\log(N+1)+N\log c,\\
 B&=[2\pi A_3-\log(E/Q)-2\zeta]/10 .
 \end{aligned}
$$
The cap requires $x\le x_{\rm cap}(N)$ where
$$
 \log x_{\rm cap}(N)=\frac{B-L(N)+\zeta/(2N)}{N+1}-\frac{4\pi}{5},
 \qquad A_{\rm eq}(x_{\rm cap},N)=4(N+1).
$$
This follows by inserting $10L(N)+\log(E/Q)+2\zeta-5\zeta/N+10(N+1)\log x$ for the reference colour threshold. The factor $x^{-3}/\sqrt{A_{\rm eq}}$ decreases up to this cap since its log derivative is at most $-3+5/(8\pi)<0$.

Interpolate the formulas in N for this inequality alone. In particular
$$
 (N+1)L'-L=N+1+\tfrac12\log(N/4)+\log c-\log2+\zeta/2.
$$
Since $B>16$, $c>0.43$, $\zeta>0$ at the specified point, this gives $\partial_N\log x_{\rm cap}<-1/(N+1)$ for $N\ge8$. The log derivative of the lower estimate on the cubic evaluated at the cap is therefore greater than
$$
             \frac{5}{2(N+1)}-\frac{3\zeta}{2N^2}-\frac1N>0,
$$
where $\zeta<0.73$. Its smallest value is at $N=8$. The lower bound **$|y_{888}|>25$ holds for every $n\ge2$ in this class**, including arbitrarily uneven D-flat cycles. This is a joint restriction on the gauge cap and the canonical chiral expansion with fixed matching assumptions. It leaves open a changed physical tail scale, a changed threshold determinant, a different link metric or a different Higgs superpotential.

**Full colour factor.** In an orthonormal octet basis the symmetric tensor is proportional to $d_{abc}=2\operatorname{tr}(\{T_a,T_b\}T_c)$, with $|d_{888}|^2=1/3$. For fixed $8$ the matrix $d_{8bc}$ has eigenvalues $1/\sqrt3$ three times, $-1/(2\sqrt3)$ four times and $-1/\sqrt3$ once, by anticommuting the diagonal generator through the three colour blocks. Its squared sum is $5/3$. Therefore
$$
 \sum_{bc}|y_{8bc}|^2=5|y_{888}|^2,\qquad
 Y_{\rm weak}:=\sqrt{32\pi^2/5}=7.948\ldots .
$$
The positive octet contribution alone to the one-loop wavefunction convention $y_{ipq}\bar y^{jpq}/(32\pi^2)$ exceeds one at $|y_{888}|>Y_{\rm weak}$. The positive term tests the size of the expansion parameter. Other terms can contribute to the signed anomalous dimension.


## 12. Changing the tail and the topology

Now allow $t=V_t\sqrt{R_3}/2$ to vary with the original fixed matter logarithms. Write $x_0=x_{\rm cap}(N,1)$, $y_0$ for the original minimum cubic bound and $J=N+1$. The colour threshold gains $10\log t$, so $x_{\rm cap}(N,t)=x_0 t^{-1/J}$. The cap argument gives $|y_{888}|\ge y_0 t^{3/J}$. To keep even the pure octet term below one, every $N\ge8$ needs
$$
 t<(Y_{\rm weak}/25)^{J/3}<0.033 .
$$
An unbroken unit dipole A–B measures $K_{AB}=V_t^{-2}$, since the incident current runs only on the tail. Equivalently the static broken diagonal difference $G^X_{AA}-G^X_{BB}$ gives the same quantity. For any two marked cycle nodes the unbroken resistance is at most $R_3/4$. Thus even at unequal links the necessary condition is
$$
 \boxed{K_{AB}/K_{DE,3}\ge 1/t^2>900 .}
$$
This compares generator-normalized sources in one channel. It presumes calibrated brane probes and the absence of independent contact terms. The family D–E current alone does not measure the tail.

Put $f_N=c x_0\sqrt{J/(\pi r_0)}$, $c=2E/(ZQ)$. Then $f_N<0.18$ since it decreases from $N=8$ by the proved log-slope bound for $x_0$. With $X=x/(x_0 t^{-1/J})\le1$ one has
$$
 V_t/Q\le f_N t^{1-1/J}X\sqrt{1-(5/(4\pi))\log X}\le f_N t^{1-1/J}<0.01 .
$$
The last inequality uses the necessary small-$t$ condition. If both compensators still have mass $Q$, each ordinary tail Yukawa exceeds 100. The same holds for at least one if the geometric mean stays $Q$.

If the two compensator masses can vary as $m_i=y_i V_t$ instead, keep all other colour logs fixed and $\sqrt{|y_1 y_2|}\le Y$. Write $X=x/x_0$ now and $v=\sqrt{A_\Sigma/(4J)}\ge1$. The capacity inequality becomes
$$
 10J\log X+10\log t+8\pi J(v^2-1)
 \le 2\log(Yt X f_N v).
$$
Indeed $V_t/Q\le t X f_N v$ before using the cap and the two split-free mass logs shift by $-\sum\log(m_i/Q)$. Since $|y_{888}|\ge y_0 X^{-3}/v$, the additional demand $|y_{888}|<Y_{\rm weak}$ requires
$$
 t^4 < Y f_N (Y_{\rm weak}/y_0)^{(5J-1)/3}
        v^{1+(5J-1)/3} e^{-4\pi J(v^2-1)}
 \le Y f_N (Y_{\rm weak}/y_0)^{(5J-1)/3}.
$$
The last function of $v$ decreases on $v\ge1$. For $Y=4\pi$ this gives $t<0.019$ throughout $N\ge8$. A much weaker tail with lighter compensators survives as a branch requiring a new spectrum and placement of the comparison scale. A different charged threshold or altered superpotential also evades the bound.

### Triangle and two tails

Use the BCD triangle with AB and EC branches in [FIVE-SITES §11](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md#11-how-changing-the-graph-alters-the-constraint). Keep the symmetric kinetic prescription, two windings, no additional marginal triangle term and no winding-sensitive masses. Hold the noncycle colour logs at the same chosen value, including any split-site Higgs masses. This requires new choices of their couplings. It is an effective comparison of topologies. The new marginal matter interactions can change the ultraviolet analysis.

More generally take $N$ cycle edges and $p$ tree edges with $V_e\sqrt{R_3}\ge2$, and $J=N+p$. At equality use $C=2/\sqrt{R_3}$, $c_{\rm fine}=\sqrt{N/4}\,C$ for the elementary colour modulus. The colour tree product becomes
$$
 \widehat\Pi_{8,\rm eq}=2(N/4)^{N/2}J^{J/2}
      (g_{\rm diag} C/Q)^{J-1} .
$$
For nonuniformity the lower estimate gains $\tfrac12(N+1-p)\log(r/r_0)$ in its logarithm, since $\prod_{\rm tree} V_e\sqrt{R_3}$ contributes $R_3^{(1-p)/2}$ times a constant. The net colour threshold gains at least $5(N-p)\log(r/r_0)$, nonnegative for $N\ge p$. The new cap formulas are
$$
 L=\log 2+\tfrac N2\log(N/4)+\tfrac J2\log J+
 (J-1)(\log c-\zeta/(2N)),\quad
 \log x_0=\frac{B-L+\zeta/(2N)}J-\frac{4\pi}{5}.
$$
The old lower cubic formula holds at $x=x_0$ with $A_{\rm eq}=4J$. At fixed $p$ the derivative numerator $JL'-L$ is
$$
 J+\tfrac p2\log(N/4)+\log c-\log2+\frac\zeta2
     +\frac{(p-1)\zeta(2N+p)}{2N^2}.
$$
For $p=2,N\ge6$ this again gives $\partial_N\log x_0<-1/J$ and $5/(2J)-3\zeta/(2N^2)-1/N>0$. Therefore the weakest bound for any triangle with $n\ge2$ elementary segments per marked side occurs at $N=6,J=8$. Here $x_0<0.395$, $r_0>1.127$ and $Z>2.13$, yielding $|y_{888}|>8.8$ and $5|y_{888}|^2/(32\pi^2)>1.22$. Thus this topology also fails the small octet test on every such subdivision with the indicated tail and matching assumptions. The unsubdivided triangle at $N=3,J=5,x=1$ allows $A_{\rm eq}\simeq25.8$, $|y_{888}|\simeq1.18$ in the same prescription. It passes just these two checks. It has no demonstrated free high-energy trajectory.

For that triangle the D–E current includes the full EC branch. Measure $K_{EC}$ with its own dipole and subtract it. The uniform cycle predicts
$$
 K_{DE,r}-K_{EC}=2R_r/9,\qquad
 \frac{|G^X_{DE}|}{\sqrt{G^X_{DD}(G^X_{EE}-K_{EC})}}
   =\frac{\sinh(\zeta/6)}{\sinh(\zeta/2)}
   =\frac1{1+2\cosh(\zeta/3)} .
$$
For the broken ratio, the branch with scalar identical transport gives $G^X_{DE}=G^X_{DC}$ and $G^X_{EE}=G^X_{CC}+K_{EC}$. This distinguishes the triangle from a four-cycle even when an unknown tail changes the apparent family resistance ratio. At $N=3$, $V_{EC}=2/\sqrt{R_3}$, the raw weak-to-colour ratio is $(9+8e^{-2\zeta/3})/17$, about $0.82$ at this benchmark.

The new topology permits an additional holomorphic triangle trace. Its absence or absorption in the chosen winding coefficients must be specified. No conclusion above follows from the site budget alone.

## 13. Which assumptions are needed?

Each new internal site of a chiral chain has one incoming and one outgoing link with cancelling anomaly, costing five index units. Its addition releases nine units of unreserved capacity if arbitrary new charged elementary matter is admitted. Thus the original rank selector requires a restriction to the five marked matter sites. In the continuum the probe-sector convergence at fixed momenta does not make the finite-cutoff matter selection or the running controlled. A universal microscopic kinetic term with finer subdivisions and finite total coupling entails growing site couplings. The calculations of products are exact identities of quadratic matrices. Their replacement in a high-energy one-loop threshold requires a perturbative matching interval. The local Chern–Simons comparison has independent support in the pure chiral ring and does not by itself derive the chiral matter transport, link potential or a valid quantum continuum junction.

For the compact winding ansatz one possible strictly local **four-dimensional quiver** implementation triangulates the cycle. For a four-edge cycle introduce a diagonal pair $X,\bar X$ on B–D, and couplings $\operatorname{tr}[M\bar X X+u\bar X\Sigma_{CD}\Sigma_{BC}+v\Sigma_{EB}\Sigma_{DE}X]$ with $X$ transporting B to D. Their elimination supplies $-uv\operatorname{tr}(\Sigma_{EB}\Sigma_{DE}\Sigma_{CD}\Sigma_{BC})/M$. A reverse construction uses adjugates on the fixed determinant patch. The construction illustrates the possible origin of each oriented coefficient, but costs five index units per endpoint for each pair and can induce extra kinetic terms. It violates the reserved matter budget on the original sites. A genuine local five-dimensional realization of the winding potential and its relative coefficient remains open. The response and spectrum above remain conditional on the specified winding interaction. The two orientations of a holomorphic superpotential are independent inputs unless a microscopic symmetry relates them.

**Comparisons and provenance.** The matter question is tied to [DualSM #26](https://github.com/arivero/dualsm/issues/26#issuecomment-8123895489) and the [five-site construction](https://github.com/arivero/dualsm/blob/5266c238fd3f3d5a438ea92eed47af390259e054/papers/FIVE-SITES.md). [ConnesKK #24](https://github.com/arivero/conneskk/issues/24#issuecomment-7197637280) treats gauge-covariant blocking of an interval current, in a different one-loop fermion calculation. [ConnesKK #33](https://github.com/arivero/conneskk/issues/33#issuecomment-7639253162) distinguishes localized probes and extended currents. The present analysis is at tree level in vector matching, supplemented by a specified leading-log comparison. The cited pure-ring and interval results fix the normalization conventions. Extending them to the proposed junction retains the matching hypotheses of §5.
