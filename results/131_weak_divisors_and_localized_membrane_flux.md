# Weak divisors, localized membrane charge and a neutral four-form

OpenAI Codex (GPT-6.3 Astra) · 29 December 2026 · Working result 131 for T14 and T18 · Scoped independent check recorded below.

## Physical starting point

The bosonic fields of eleven-dimensional supergravity are a metric and a three-form potential. In the orientation used here its four-form strength obeys $dG_4=0$ and $d{*G_4}+G_4\wedge G_4/2=0$ away from sources. For parallel electric M2 branes the metric and electric field are determined by a scalar Green function on the transverse eight-manifold. A Killing vector contributes to a gauge current only together with the transformation of the form potential. A normalized wrapped fivebrane tests that combined action by its integrated electric charge. We use the [electric membrane and linear flux equations](https://arxiv.org/pdf/hep-th/0004142#page=4), the [two-scale Ricci-flat geometry](https://arxiv.org/pdf/hep-th/0012011v2#page=42) and the [wrapped states of the homogeneous link](https://arxiv.org/pdf/hep-th/9907219#page=42).

The first choice beyond these inputs is the localization of the stack on the remaining weak projective line and the proposed identification of its surviving circle with an electromagnetic generator. Regularity tests that choice. A later polarization layer is an explicit new source. Its construction tests whether a neutral deformation can be supported at linear order. Connecting this calculation to four-dimensional electroweak masses would additionally require a dynamical particle regime, a light matter sector and a normalized propagator.

**Question and result.** At fixed Page magnitude $N$, fixed transverse metric and fixed weak point of a localized M2 stack, vary the shell radius, the representative of the lifted electric generator and the linear four-form source. Can one match the electric five-form at the $M^{111}$ end to the primitive geometric action on the tangent $\mathbb C^3/\mu_3\times\mathbb C$ patch? The two fixed five-cycles have electric moments $N$ and zero at **every** positive radius. Regularity removes a free Betti admixture for a specified geometric projection. The same background permits a neutral quadrupole flux at first order. Its regular harmonic seed fixes two connection coefficients. An external polarization layer makes the exterior kinetic integral finite. The layer and its amplitude remain additional inputs. No nonlinear flow to a second stationary point or identification of a four-dimensional weak pole follows.

The metric and the long Kaluza–Klein multiplet used here are known. The calculation develops the [wrapped-cycle and position proposals of Lemma 39](../lemmas/39_branes_hypercharge_and_the_84.md) with an explicit localized Green function, a global moment form, and a linear solution with its ultraviolet conditions. The statements below concern the ordinary untwisted supergravity sector on a specified orbifold. Singular-locus degrees of freedom, quantized torsion data and a microscopic realization of the localized layer are open.

## Which point and which charge?

**Geometry.** Use the [circle quotient in Lemma 32](../lemmas/32_witten_spaces_hypercharge_quotient.md), with anti-colour triplet $A$ and weak doublet $V$. The quotient weights in [Martelli and Sparks, §6, Eq. (6.16)](https://arxiv.org/abs/0808.0912) are $(2,2,2,-3,-3)$. In the negative Fayet–Iliopoulos chamber the stable locus of the complex quotient $(A,V)\mapsto(\lambda^2 A,\lambda^{-3}V)$ has $V\ne0$. At the south point $V_2\ne0$ gauge-fix $V_2=1$. The coordinates are
$$
 z=A V_2^{2/3}\pmod{\mu_3},\qquad w=V_1/V_2 .
$$
On the opposite patch $z_N=w^{2/3}z$ modulo cube roots and $w_N=1/w$. The singular curve $z=0$ has transverse cone $\mathbb C^3/\mu_3$. Resolving it replaces each transverse cone by $\mathrm{Tot}\,\mathcal O(-3)$ over the colour plane. Its cubic fibre coordinate has weak transition $w^2$. The full smooth resolution is $X=\mathrm{Tot}\,\mathcal O(-3,-2)$ over $\mathbb{CP}^2\times\mathbb{CP}^1$. The divisor over any fixed weak point is $K_6=\mathrm{Tot}\,\mathcal O(-3)$, with link $K_5=S^5/\mu_3$. The large link $K_7$ is $M^{111}$ up to fibre orientation. A small link of a point on the singular curve of the partial resolution is instead $S^7/\mu_3$ with fixed circle $z=0$. The weak-point family of divisors has relative canonical line $p^*\mathcal O(2)$ by adjunction for the projection $p:X\to\mathbb{CP}^1$. A choice of frame of the weak line adds a phase which a projective point alone lacks.

The two seven-dimensional links have different topology. The large link is assembled from two copies of $K_5\times D^2$ with the primitive fibre transition $\psi_N=\psi_S+2\arg w$. The small tangent link is the join $K_5*S^1$, with the second piece $(B^6/\mu_3)\times S^1$. The twist extends over this second piece by fibre rotation depending on the spectator angle. Its untwisted real cohomology in degrees two and five vanishes by the join formula. A smooth cap replacement would have boundary $S(\mathcal O(-3)\oplus\mathbf1)$ over $\mathbb{CP}^2$, which instead has $b_2=b_5=1$ by the sphere-bundle sequence with zero Euler class. Thus the absence of a harmonic Betti pole in the singular tangent model alone is insufficient to identify a physical decoupling mechanism.

**Charge convention.** Let $K$ generate the primitive geometric phase of period $2\pi$, with $\eta(K)=1/4$. Put $R_{\rm sym}=2K$. The quotient removes the original hypercharge isometry. The surviving Abelian isometry and the Betti vector are different fields. In the south frame $K$ advances the common phase of $z$ by one third of its parameter. Write $H_\phi=\partial_\phi$, $\phi=\arg w$. Then $T_3=H_\phi-K$ and $Q_{\rm geom}=T_3+R_{\rm sym}=H_\phi+K$, with local coordinate weights $(1/3,1/3,1/3,1)$. The action can be specified directly on the quotient since a full $2\pi$ shift acts by the allowed cube root. Ordinary untwisted fields still have the [centre restriction of the quotient](../lemmas/32_witten_spaces_hypercharge_quotient.md). Fractional coordinate weights do not supply a light quark.

Normalize the electric Betti potential on M5 charges $B$ using the [primitive harmonic two-form $u_B$ of the seven-dimensional calculation](../paper/seven_m_theory.tex). Its dual integral five-form is $v_B=*u_B/\int u_B\wedge *u_B$, so $\int_{\Sigma}v_B=-3$ on each weak five-cycle. The coexact massless isometry compensator for a Killing vector $X_0$ on the unit link is $\sigma_{X_0}=*dX_0^\flat/2$, since $\delta d X_0^\flat=12X_0^\flat$. It is orthogonal to the harmonic Betti direction. Fix the positive wrapped moment by $T_5 L^6\int_\Sigma\sigma_{R_{\rm sym}}=N/3$ at the Freund–Rubin end. This follows from $R_{\rm sym}^\flat=\eta/2$, so the normal component of $dR_{\rm sym}^\flat/2$ is half the normal area form. Here $L$ is the outer Einstein radius. In particular these moment conventions refer to an oriented fivebrane. Reversing the brane reverses all its charges.

For $T_3=\operatorname{diag}(1/2,-1/2)$ the normal component of $dT_3^\flat/2$ on the weak five-cycle is the tangent rotation weight at the weak point plus $\eta(T_3)$. At north the transverse coordinate $V_2/V_1$ has weight $-1$ and $\eta(T_3)=1/4$. At south the two signs reverse. This gives
$$
 \begin{array}{c|c|c|c|c}
 p&\text{defining coordinate set to zero}&T_3\text{ on M5}
 &Q_{\rm geom}|_{K_5}&Q\text{ on M5}\\ \hline
 e_1\ (\text{north})&V_2&-N/2&3K&0\\
 e_2\ (\text{south})&V_1&+N/2&K&N
 \end{array}
$$
The final column uses $Q=T_3+R_{\rm sym}-NB/18$, whose Betti coefficient is derived below. The moving brane has the weak weight of the excluded coordinate. A nonzero $V_2$ frame selects the south chart while the **divisor** $V_2=0$ is at north. The charge $N$ carried by the south M5 is necessary to carry the flux of the localized stack.

## Conventions and radial check

Use the [unit-link conventions](https://github.com/arivero/conneskk/blob/cfe1aff983af6d22b5e71cb74c6cc5f0936e1a39/paper/seven_m_theory.tex#L171-L210). Set $s=a^2$, $t=b^2-a^2$, $u=\rho^2+s$ and $F=\rho^2 U$. The Kähler metric, two-form and volume are
$$
 \begin{aligned}
 ds_X^2&=\frac{du^2}{4F}+F\eta^2+u g_1+(u+t)g_2,\\
 J_X&=\tfrac12 du\wedge\eta+uJ_1+(u+t)J_2,\\
 \mathrm{vol}_X&=\tfrac12 D\,du\wedge\eta\wedge W\wedge J_2,
 \quad D=u^2(u+t),\quad W=J_1^2/2 .
 \end{aligned}
$$
The two base factors have Ricci tensor $8g_i$, $d\eta=2(J_1+J_2)$, and $4\eta$ is a circle connection of primitive period $2\pi$. The horizontal three-form obeys $d\Omega=4i\eta\wedge\Omega$. The two-form is closed and the compatible constant-norm volume form
$$
 \sqrt D\left(\frac{du}{2\sqrt F}+i\sqrt F\,\eta\right)\wedge\Omega
$$
is closed precisely for $(FD)'=4D$. The complex structure is the integrable bundle structure since the connection curvature has type $(1,1)$ and the logarithmic holomorphic fibre radius obeys $d\log |z_{\rm fib}|=2du/F$ in a unit frame. Thus
$$
 FD=(u^4-s^4)+\tfrac43t(u^3-s^3).
$$
This is the two-parameter construction of [Cvetič, Gibbons, Lü and Pope, §§5.2, 6.2](https://arxiv.org/abs/hep-th/0012011). The integrated expression fixes the coefficient independently of the printed polynomial.

For $s>0,s+t>0$, $F=4(u-s)+O((u-s)^2)$, so $\rho/2$ is the proper normal radius to leading order, with fibre metric $(\rho/2)^2(4\eta)^2$. This gives the smooth canonical bundle. At $s=0,t>0$, $F/u\to4/3$. With $R^2=3u/4$ the transverse cone is $\mathbb C^3/\mu_3$ over a weak sphere of metric $t g_2$. A smooth cap has been replaced by an orbifold along the entire weak exceptional curve.

## The exact localized Green function

**Proposition 131.1 (partial resolution, $s=0$).** In the ordinary scalar sector, the following series is the decaying Green function with one localized pole. It fixes the leading multipole moments and both Freund–Rubin radii. Compare [Benishti, Rodríguez-Gómez and Sparks, §4 and Appendix D](https://arxiv.org/abs/1004.2045) for the corresponding method on another resolved cone.

Take the M2 source over the **south point** $V_2\ne0$, $V_1=0$. Write $\theta$ for distance angle from that point on the weak unit two-sphere, $y=\sin^2(\theta/2)=|V_1|^2$ in a unit weak frame, and $\phi=\arg(V_1/V_2)$. Then
$$
 g_2=\frac{dy^2}{8y(1-y)}+\frac{y(1-y)}2d\phi^2,\quad
 J_2=\frac14dy\wedge d\phi,\quad
 \eta=\eta_0+\frac y2d\phi,\quad d\eta_0=2J_1 .
$$
The south frame $\eta_0$ is smooth at $y=0$ on $u>0$; the north frame $\eta_1=\eta_0+d\phi/2$ is smooth at $y=1$. Put $c=4t/3$, $P=FD=u^3(u+c)$, $\widehat V=9\pi^4/128$, $V_5=\int_{\Sigma_y}\eta_0\wedge W=9\pi^3/64$. Here $\widehat V=\pi V_5/2$. Let $\mathcal Q=(2\pi\ell_p)^6 N$ and $T_5=(2\pi)^{-5}\ell_p^{-6}$, so $T_5\mathcal Q=2\pi N$.

The conventional electric M2 ansatz has $ds_{11}^2=H^{-2/3}ds_{1,2}^2+H^{1/3}ds_X^2$ and $G_4=\pm d(H^{-1})\wedge\mathrm{vol}_{1,2}$. Choose orientation so that the effective Page seven-form for the positive wrapped moments is $\mathcal G=-*_X dH$. There is no internal four-flux. Use the decoupling Green function tending to zero at infinity. Its scalar equation away from the pole is
$$
 \partial_u(P H_u)+2u^2\partial_y[y(1-y)H_y]=0 .
$$
For $p_l=(3+\sqrt{9+8l(l+1)})/2$, $x=c/u$ and $A_l=\Gamma(2p_l-2)/\Gamma(p_l)^2$, the solution is
$$
 \begin{aligned}
 H(u,y)&=\frac{\mathcal Q}{2\widehat V}
       \sum_{l\ge0}(2l+1)P_l(1-2y)\,h_l(u),\\
 h_l(u)&=\frac{x^{p_l}}{2 c^3 A_l}\,
 {}_2F_1(p_l,p_l-2;2p_l-2;-x) .
 \end{aligned}
$$
**Proof.** Here $P_l$ is a Legendre polynomial. The radial equation is $(P h_l')'-2l(l+1)u^2h_l=0$. Replacing $u$ by $x$ gives $x^2(1+x)h_{xx}-x(2+x)h_x-2l(l+1)h=0$. The decaying root satisfies $p(p-3)=2l(l+1)$. In the Euler integral the substitution $v\mapsto v/x$ gives $x^p{}_2F_1(p,p-2;2p-2;-x)\sim A_l x^2$ as $x\to\infty$, and differentiating the integral gives $-P h_l'\to1$ at the bolt. For $p=p_l$,
$$
 2c^3 h_l=(p-1)(p-2)\int_0^1
  \left[\frac{xv(1-v)}{1+xv}\right]^p\frac{dv}{v^3(1-v)} .
$$
The bracket has supremum $(\sqrt{1+x}-1)/(\sqrt{1+x}+1)<1$. Reserving three powers for integrability leaves exponential decay in $l$ on compact sets with $u>0$, also after fixed derivatives.

To establish the source at the bolt put $a_l=-P h_l'$. Then $a_l'=-2l(l+1)u^2h_l\le0$, $a_l(0)=1$, and $a_l(\infty)=0$ for $l>0$, with $a_0=1$ everywhere. Thus $0\le a_l\le1$ and $0<h_l=\int_u^\infty a_l/P\le h_0=O(u^{-2})$ near the bolt. Average an orbifold-smooth test function over colour and both circles, obtaining a smooth function $\varphi(u,y)$ with uniformly rapidly decreasing Legendre coefficients near $u=0$. The series paired against such tests is integrable in $u$ because $D=O(u^2)$. In Green's identity at $u=\varepsilon$ the normal derivative term $2\widehat V\int_0^1(-P H_u)\varphi\,dy$ tends to $\mathcal Q\varphi(0,0)$ by dominated convergence and Legendre completeness. The other boundary term $2\widehat V\int_0^1P H\varphi_u\,dy$ is $O(\varepsilon)$. This proves the distributional equation with a single pole. Elliptic regularity in a uniformizing chart gives smoothness off that pole. The difference of two decaying Green functions is smooth and harmonic, hence zero by the maximum principle.

In the ultraviolet $h_0\sim1/(3u^3)$ and $h_1\sim3c/(20u^4)$, so the first anisotropic term relative to the leading monopole is $9t\cos\theta/(5u)$. The monopole also has a radial correction. In the infrared the squared distance to the source starts as $d^2=3u/4+t\theta^2/8$. The tangent Green function is $L_{\rm IR}^6/d^6$, with the local orbifold solid angle included. The two radii obey
$$
 L_{\rm UV}^6=\frac{\mathcal Q}{6\widehat V},\qquad
 L_{\rm IR}^6=\frac{\mathcal Q}{6(\pi^4/9)}
             =96\pi^2 N\ell_p^6,\qquad
 \frac{L_{\rm IR}^6}{L_{\rm UV}^6}=\frac{81}{128}.
$$
These limits assume no competing sources or quantum charge shifts. The local curvature of the smooth cover is small in Planck units at large flux in either throat. The residual fixed curve carries potentially additional microscopic degrees of freedom. This solution has three worldvolume coordinates and eight transverse coordinates, including the radial direction. Only the throat description has a four-dimensional AdS factor. No tensor product with a four-dimensional exterior and an independent eight-dimensional internal space is used.

## A global electric compensator on the punctured resolution

**Proposition 131.2.** On the punctured orbifold of Proposition 131.1 the specified geometric projection $Q_{\rm geom}$ has a smooth equivariant moment form whose periods on south and north are $N$ and zero. Among lifts differing by the electric Betti generator at the outer end, the north period fixes the mixing uniquely.

Orient $X$ by $du\wedge\eta\wedge W\wedge dy\wedge d\phi$. With the stated positive-moment convention the Hodge dual is
$$
 \mathcal G=-*_X dH=\eta_0\wedge W\wedge dS\wedge d\phi,\qquad
 S_y=-\tfrac12 PH_u,\qquad S_u=u^2 y(1-y)H_y .
$$
Indeed $g^{uu}=4F$ and $g^{yy}=8y(1-y)/(u+t)$. Contracting the volume first with $\partial_u$ gives the negative sign; contraction with $\partial_y$ passes an even number of indices, then moving $du$ past $\eta_0\wedge W$ supplies the second sign. The radial Green equation gives $\partial_u S_y=\partial_y S_u$. Fix $S(u,1)=0$. This is consistent because $S_u$ vanishes at both poles at positive $u$. In particular
$$
 S_s:=S(u,0)=-\frac{\mathcal Q}{4\widehat V}
            =-\frac{N}{T_5 V_5}.
$$
Only $l=0$ survives $\int_0^1 dy$ and $-P h_0'=1$ exactly. The total seven-form flux on a shell is $-2\pi V_5 S_s=\mathcal Q$. This is the angular step in the stream function fixed by Page charge, independent of the radial warping.

The primitive south-chart $Q$ rotates $(z,w)$ by weights $(1/3,1)$, where $z=A V_2^{2/3}$ modulo $\mu_3$ and $w=V_1/V_2$. Thus $\iota_Q\eta_0=1/4$, $\iota_Q d\phi=1$. The pole labels $y=0,1$ are south and north respectively. On the common patch define
$$
 g(u,y)=(1-y)\left(\frac{u}{u+ty}\right)^3,\qquad
 \boxed{\displaystyle
 \sigma_Q=-S\eta_0\wedge W+\frac S4 W\wedge d\phi
           -\frac{S_s}{16}d(g\,\eta_0\wedge J_1\wedge d\phi).}
$$
It is a globally regular orbifold five-form away from the localized source. Direct differentiation gives
$$
 d\sigma_Q=\eta_0\wedge W\wedge dS+
                  \tfrac14 W\wedge dS\wedge d\phi=\iota_Q\mathcal G.
$$
Here $J_1^3=0$. The last exact term on the patch is essential for regularity, and the full form, rather than a singular patch primitive, enters this identity. The angular factors have the following checks.

1. At $y=0$ in the south frame, $d(\eta_0\wedge J_1)=4W$ and $g(u,0)=1$. The coefficient of $W\wedge d\phi$ is $(S-S_s g)/4=O(y)$ and the $du\wedge d\phi$ term is regular because $g_u=O(y)$. The form $dy\wedge d\phi$ is smooth at the polar axis.
2. At $y=1$ write $\eta_0=\eta_1-d\phi/2$. Terms involving $d\phi$ without $dy$ have coefficients vanishing as $1-y$, because $S(u,1)=0$ and $g,g_u=O(1-y)$. Terms already wedged with $d\phi$ have no extra contribution from the change to $\eta_1$.
3. At $u=0$ away from the source, $H$ is a smooth invariant function of the normal squared radius and weak coordinates in the uniformizing chart. Hence $S=O(u^3)$ with a smooth quotient by $u^3$ from the $S_y$ equation and the north boundary condition. The same holds for $g$. If $\tau$ is the Euclidean contact numerator on the transverse $\mathbb C^3$, the singular part of $\eta_0$ is proportional to $\tau/u$ up to smooth radial redefinition, and $J_1=d\eta_0/2$. Therefore $u^3\eta_0\wedge J_1^2$, $u^3 J_1^2$ and $u^3\eta_0\wedge J_1$ extend smoothly: the terms with two copies of $\tau$ or $du$ vanish. The same argument applies in the north frame at a corner. These tensor expressions are invariant under the residual central $\mu_3$. There is no claim of extension through the charged pole.

On a fixed weak fibre $\Sigma_{u,y}$ only the first term survives. With the positive oriented fibre,
$$
 T_5\int_{\Sigma_{u,y}}\sigma_Q=-T_5V_5 S(u,y),\qquad
 T_5\int_{\Sigma_{u,0}}\sigma_Q=N,\qquad
 T_5\int_{\Sigma_{u,1}}\sigma_Q=0 .
$$
At large $u$, $S=S_s(1-y)+O(t/u)$, giving the angular moment $N(1-y)$ of the outer brane family. At the north point the filling at fixed $y=1$ misses the source. It has $Q$ tangent throughout and therefore $\iota_Q\mathcal G$ restricts to zero on it. Its outer period must vanish by Stokes. The corresponding south filling punctures the source and has an inner lens boundary of precisely the same charge as its outer boundary. For arbitrary fixed weak point outside the two poles, $Q$ need not be tangent to the filling.

**Global meaning.** Each large constant-radius shell has $H^5(Y;\mathbb R)$ of rank one. On the north weak five-cycle its primitive generator has nonzero period $-3$. Thus agreement of this period with the desired outer lift fixes the harmonic ambiguity there. In the ultraviolet the positive Reeb representative has $T_5\int\sigma_R=N/3$ and the weak $T_3$ moments are $+N/2$ at south and $-N/2$ at north. For the electric lift $T_3+R+\lambda B$ with $B=-3$ on these branes, regular extension over the unpunctured north divisor requires $-N/2+N/3-3\lambda=0$, or $\lambda=-N/18$. The other pole then has charge $N$ as above. The punctured orbifold retracts in degree five over the reals to the cohomology of the exceptional curve, hence $H^5=0$: removing the point changes cohomology only in degrees governed by the real homology sphere $S^7/\mu_3$. In particular an independent harmonic shift cannot change the matching period on the whole punctured space. This is a real differential-form lift with the required integral endpoint periods. It does not settle torsion, flat characters or normalizability of the dynamical vector.

For comparison a lift of $X=t_3 T_3+r_R R_{\rm sym}$ has $\iota_X d\phi=t_3$ and $\iota_X\eta_0=(2r_R-t_3)/4$. Replacing the first coefficient in $\sigma_Q$ by $-t_3S$ and both remaining ones by their original values times $2r_R-t_3$ gives a regular lift. Its north period is zero and its south period is $t_3 N$. It induces the Betti shift $b=N(r_R/9-t_3/6)$ at infinity. In particular $R_{\rm sym}+NB/9$ also extends. The additional symmetry must be broken or projected to obtain only the desired Abelian gauge field.

**Sign check.** With metric $dy+X A$ and positive Wess–Zumino action, let $G_7^{\rm phys}$ be the signed internal flux and $d\lambda_X=\iota_X G_7^{\rm phys}$. Covariantizing adds $A\wedge\iota_X G_7^{\rm phys}-dA\wedge\lambda_X=-d(A\wedge\lambda_X)$ at first order. Thus the static charge is $-T_5\int\lambda_X$. The convention used here takes $\mathcal G=-G_7^{\rm phys}$, $\sigma_X=-\lambda_X$. The charge convention and the signed Page orientation must be reversed together for the opposite orientation. The seven-form extension in this argument tests equivariance and closure. An on-shell propagating vector also needs the metric and form field equations for a spacetime-dependent source.

## A linearized charge-selective four-form on the localized solution

Take product orientation and $G_{4,0}=\mathrm{vol}_{1,2}\wedge d(H^{-1})$. With these conventions $*_{11}G_{4,0}=*_X dH$, and the positive wrapped moment uses its negative. For a purely transverse correction $F_4$, $*_{11}F_4=H^{-1}\mathrm{vol}_{1,2}\wedge *_X F_4$. There is no cross contribution to the linearized Einstein stress because the two four-forms differ by three external indices. The Bianchi and Maxwell equations at first order reduce to
$$
 dF_4=0,\qquad d\{H^{-1}(F_4-*_X F_4)\}=0 .
$$
No purely internal seven-form Page term changes at this order: the new dual field and both cross terms of $C_3\wedge G_4$ have external legs in a purely electric background gauge.

**Proposition 131.3 (regular quadrupole).** Let $\mathcal V$ be the parallel holomorphic four-form of the resolution. Set $w=V_1/V_2$ and let $f=g(u)w^2/(1+|w|^2)^2$. The angular part is a smooth highest magnetic harmonic of degree two on the weak sphere. The regular solution of $(P g')'-12u^2g=0$ is fixed by $g(0)=1$. Here $g$ denotes the quadrupole radial profile, distinct from the patch correction in Proposition 131.2. Put
$$
 a_+=\frac{3+\sqrt{57}}2,\qquad a_-=\frac{3-\sqrt{57}}2,\qquad
 g(u)={}_2F_1(a_+,a_-;3;-u/c).
$$
Substitution gives the stated equation. The second local solution is singular at the bolt, while $g'(0)=4/c$. In the large-$u$ basis with each Frobenius series normalized to start with one, the connection formula gives
$$
 g(u)=C_+(u/c)^{-a_-}\big[1+O(c/u)\big]
        +C_-(u/c)^{-a_+}\big[1+O(c/u)\big],\qquad
 C_\pm=\frac{2\Gamma(\pm\sqrt{57})}{\Gamma(a_\pm)^2}.
$$
The two brackets mean the separate analytic continuations of the two branches. The leading bracket alone with an unspecified error cannot resolve the smaller coefficient. Indeed $a_++a_-=3$, so the [Gauss connection formula](https://dlmf.nist.gov/15.8#E2) has two identical denominator factors for each branch. Neither coefficient vanishes.

The powers $p=-a_\mp$ in $u$ solve $p(p+3)=12$. The Hermitian fibre norm in the canonical bundle obeys $d\log |z_{\rm fib}|^2=4\,du/F=d\log(FD)$ along a radial line, hence $|z_{\rm fib}|^2$ is proportional to $u^3(u+c)$ on the partial resolution and grows as $u^4$. Thus the separate indicial slopes measured against that squared norm are
$$
 x_\pm=\frac{-3\pm\sqrt{57}}8=f_\pm(3/4),\qquad
 f_\pm(j)=\frac{-j\pm\sqrt{j^2+4j}}2 .
$$
The normalized regular solution has the **positive** limiting slope. The negative one belongs to the subleading Frobenius solution. These are geometric radial exponents. The equality supplies no mass assignment, weak mixing angle, or derivation of the de Vries relation.

Define
$$
 \mathcal T=d\iota_{\nabla^{0,1} f}\overline{\mathcal V}.
$$
In unitary normal coordinates the $(0,4)$ piece is proportional to the mixed Hessian trace and vanishes by harmonicity. Contracting the $(1,3)$ piece with $J_X$ antisymmetrizes two indices of the symmetric holomorphic Hessian and gives zero. This proves $\mathcal T$ is closed, primitive and anti-selfdual. Under the circle $K$ the four-form $\mathcal V$ has weight one. Its weak action is invariant. Thus $\mathcal T$ has $(K,T_3)=(-1,2)$ and is neutral under $Q=T_3+2K$. It is a colour singlet. Near the source, in a uniformizing chart $(z_1,z_2,z_3,w)$, its leading value is a nonzero multiple of $d\bar z_1\wedge d\bar z_2\wedge d\bar z_3\wedge dw$. This is precisely the local dressed determinant weight. One takes the real or imaginary part for a real perturbation.

**Proposition 131.4 (linear flux with prescribed ends).** There is a closed field with $F_4-*_X F_4=H\mathcal T$ globally on the punctured space and with the end singularities specified below. Its correction to the two end fields is square integrable in the unwarped metric. Denote by $\delta$ and $\Delta=d\delta+\delta d$ the codifferential and nonnegative Hodge Laplacian of the unwarped complete orbifold $X$. All projections use that metric. Work in the nonzero $K$ character before taking the real part.

1. **At infinity.** In $r=\sqrt u$ the leading growth of $f$ is $r^k$, $k=\sqrt{57}-3$. The cone seed $\mathcal T_\infty$ is homogeneous as a differential form under the Euler vector $E=r\partial_r$ with degree $\alpha=k+2$. Its norm has order $r^{k-2}$. The volume form, metric, scalar and Green expansions approach their leading forms with relative symbol error $O(r^{-2})$ in this assertion, meaning a bound by the leading power times $r^{-2}$ including scaled derivatives. For a closed anti-selfdual cone seed,
$$
 (1-*)d(r^{-6}\iota_E\mathcal T_\infty)
       =2(\alpha-3)r^{-6}\mathcal T_\infty .
$$
Indeed $\mathcal L_E\mathcal T_\infty=\alpha\mathcal T_\infty$ and the radial summand $dr\wedge\iota_{\partial_r}\mathcal T_\infty$ minus its star is the entire anti-selfdual form. Use the exact field obtained by differentiating $L_{\rm UV}^6 r^{-6}\iota_E\mathcal T_\infty/[2(\alpha-3)]$ with a cutoff applied to the potential, equal to one at infinity. Its subtraction leaves an anti-selfdual source $O(r^{k-10})$ at infinity, square integrable because $k<6$. The homogeneous particular solution is the curved-cone version of the construction in [Bena, (13), (17)–(18)](https://arxiv.org/abs/hep-th/0004142).
2. **At the source.** Write $r_*$ for the distance to the source. The right side $H\mathcal T$ is locally integrable in eight dimensions, with norm $O(r_*^{-6})$. Solve $\Delta\Psi=H\mathcal T$ on a small uniformizing ball with full zero boundary values for the Laplace-type operator. Use a sufficiently small ball for a coercive Dirichlet problem, take the invariant part under the finite group, and project to the anti-selfdual subspace, which commutes with $\Delta$. The solution with the integrable right side is understood distributionally via the local Green kernel. On anti-selfdual four-forms $*d\delta\Psi=-\delta d\Psi$, so $(1-*)d\delta\Psi=\Delta\Psi$. Use $d(\chi_{\rm loc}\,\delta\Psi)$ with $\chi_{\rm loc}$ one close to the source, zero outside the ball. At leading flat order $\Psi=L_{\rm IR}^6 r_*^{-4}\mathcal T(0)/8$ since $\Delta r_*^{-4}=8r_*^{-6}$ in eight dimensions. It gives the local exact flux $L_{\rm IR}^6 d(r_*^{-6}\iota_{E_{\rm IR}}\mathcal T(0))/2$. In particular the solution has norm $O(r_*^{-6})$ there: the Green kernel scales as distance to the power $-6$, so convolution gives $\Psi=O(r_*^{-4})$ and rescaled local derivative estimates on annuli give the two further powers. No distributional magnetic source was added.
3. **Correction in the interior.** Subtract $(1-*)$ of the two closed fields just built. The residual $S_4$ is smooth, anti-selfdual and in $L^2$. There is no square-integrable harmonic obstruction in this charge sector. Indeed if $\tau$ is an $L^2$ harmonic form of nonzero $K$ weight $q$, then $iq\tau=d\iota_K\tau$. Pair with $\chi_R\tau$ where the cutoff is one out to $R$ and zero beyond $2R$. Since $\delta\tau=0$, $|d\chi_R|\le C/R$ and $|K|=O(R)$ on the annulus, the right side is bounded by $C\|\tau\|^2_{R<r<2R}$, which tends to zero. This argument uses smooth orbifold boundary conditions at the bolt. The orthogonal $L^2$ decomposition on the complete unwarped space writes $S_4=S_{\rm ex}+S_{\rm coex}$ in the closures of the exact and coexact ranges. It follows directly by taking orthogonal complements of the two ranges, whose common orthogonal complement consists of closed and coclosed forms. The star interchanges the ranges, so $S_{\rm coex}=-*S_{\rm ex}$. The correction $F_{4,c}=S_{\rm ex}$ is weakly closed and obeys $(1-*)F_{4,c}=S_4$. The pair of equations is elliptic (the symbol of $d$ on selfdual four-forms is injective), giving regularity on the full orbifold. Choosing equivariant cutoffs and projecting to the character keeps the required symmetries.

Adding the two end fields and this correction gives the required global, exact, first-order solution. Exactness also follows from the nonzero $K$ weight and Cartan's identity. There is no new quantized period on compact four-cycles. The correction is unique within this class of prescribed ends and square-integrable differences, since a difference would be closed selfdual and harmonic.

**Primitivity applies to the prescribed anti-selfdual part.** The selfdual part can contain $J_X\wedge(0,2)$ and its conjugate. In fact the Kähler contraction of the outer cone field $d(r^{-6}\iota_E\mathcal T_\infty)$ is proportional to $r^{-8}\iota_{JE}\iota_E\mathcal T_\infty$ since the seed itself is primitive. Let $Z=(E-iJE)/2$ on the cone. The leading scalar harmonic $f_\infty$ obeys $Z f_\infty=k f_\infty/2$ by Reeb neutrality. Using $\nabla_i Z^j=\delta_i^j$ gives
$$
 \iota_Z\mathcal T_\infty=(k/2-1)\iota_{\nabla^{0,1}f_\infty}\overline{\mathcal V}_\infty .
$$
The further contraction by $\bar Z$ is nonzero wherever the horizontal derivative of $f_\infty$ is nonzero. Thus primitivity generally fails already in the leading cone field. A square-integrable correction cannot cancel this non-square-integrable term. The shell variant below changes the ultraviolet end condition.

**Control.** The physical norm satisfies $|F_4|_{11}=H^{-2/3}|F_4|_X\ge H^{1/3}|\mathcal T|_X/2$. Near the localized throat this grows as $d^{-2}$. At large radius in directions where the leading seed is nonzero it grows as $r^{k-4}=r^{\sqrt{57}-7}$. In particular no selfdual completion of this specified source is a uniformly small deformation at the outer boundary. Standard rescaled interior estimates on dyadic annuli give $|F_{4,c}|=o(r^{-4})$ at infinity, from its $L^2$ tail and the faster-decaying source. The construction is an infinitesimal solution with controlled relative amplitude on compact radial bands. It requires a UV source prescription and a nonlinear IR analysis. Neither a source-free asymptotically Freund–Rubin flow nor a nonlinear Corrado–Pilch–Warner endpoint follows from it.

## A localized dipole and an exterior estimate

**Proposition 131.5 (external shell).** Set $\alpha_3=\iota_{\nabla^{0,1}f}\overline{\mathcal V}$ so $d\alpha_3=\mathcal T$. Replace $H\mathcal T$ by $H\chi\mathcal T$, with a smooth invariant window equal to one near the source and zero near infinity. The local Green correction at the source and the $L^2$ projection suffice, omitting the previous UV particular solution. In the complex weight sector this solves
$$
 dF_4=0,\qquad d\{H^{-1}(F_4-*_X F_4)\}
 =d\chi\wedge\mathcal T=J_5,\qquad J_5=-d(d\chi\wedge\alpha_3).
$$
The physical perturbation takes the real part. In this formula the window is dimensionless, and a dimensional amplitude multiplying $\alpha_3$ is implicit. This is a transverse electric polarization source with no net compactly supported cohomology class. It is not a new elementary M2 stack. In the convention with the factor $1/(2\kappa_{11}^2)$ stripped, the bulk action contains $-G_4\wedge *G_4/2-C_3\wedge G_4\wedge G_4/6$. The wall coupling with the required sign is
$$
 I_{\rm dip}=\int\mathrm{vol}_{1,2}\wedge G_4\wedge d\chi\wedge\alpha_3
 =-\int\mathrm{vol}_{1,2}\wedge C_3\wedge d\chi\wedge\mathcal T .
$$
Integrate by parts with $d\chi$ compactly supported. Varying $C_3$ and moving $\delta C_3$ left gives $d*G_4+G_4^2/2=\mathrm{vol}_{1,2}\wedge J_5$. The gauge-invariant field strength expression remains valid on patches. The Bianchi identity is unmodified. At first order the source does not exert a force through $G_{4,0}$ since contraction of the latter still has at least two external legs and wedging the current repeats them. There is no metric source from the displayed term at this order when the exterior volume is fixed, or built from the tangent frame with the same three exterior legs on the background. The independent wall action sourcing or stabilizing any material fields still needs its own stress check.

**A covariant realization of the window at linear order.** A bare induced exterior volume is $H^{-1}\mathrm{vol}_{1,2}$ and would give an extra derivative if used with a general radial cutoff. Instead take a monotone wall coordinate $\mathfrak h$ equal on the BPS background to the inverse orbit-volume density of the three translational Killing fields in a fixed asymptotically calibrated frame. This equals $H$ up to the fixed normalization. Equivalently a source foliation with three scalar coordinates $X^a=x^a$ has $\mathfrak h=\sqrt{-\det(g^{MN}\partial_M X^a\partial_N X^b)}=H$ in mostly-plus signature. Its induced unit three-form is $\nu_3=dX^0\wedge dX^1\wedge dX^2/\mathfrak h$. Choose $\chi=\chi(\mathfrak h)$ with transition supported on a compact regular level band and $d\widetilde\chi=\mathfrak h\,d\chi$. Then $\nu_3\wedge d\widetilde\chi=dX^0\wedge dX^1\wedge dX^2\wedge d\chi$ exactly. This is diffeomorphism covariant given the source foliation, including on Green-level surfaces which need not be constant-$u$ surfaces. It is an effective source prescription, not an identified microscopic wall of eleven-dimensional supergravity. A prescribed external three-form made of the three closed translation one-forms also allows the original radial cutoff.

**One possible polarization source.** For charge bookkeeping define the endpoint lift $(R_{\rm sym},C)$ on $(A,V)$ by the respective charges $(4/9,2)$ and $(1/3,-3)$. Here $C$ is the divided circle acting on the endpoint labels. On the wrapped states it would be $NB$. The lift of $R_{\rm sym}$ is compatible with $3(4/9)+2(1/3)=2$ on the primitive phase. Treat $H_{\rm weak}$ as the endpoint doublet of the same charges as $V$, unrelated to the warp factor, and $S_{\rm det}=\det(A^*\oplus V)$ as a field in the indicated determinant representation, of charges $(-2/3,-12)$. It is a representation label, not a purported nonzero antisymmetrization of identical scalar fields. Neither field is assumed to be a light state of the large-$N$ supergravity spectrum.

The family of primitives $\alpha_{3,m}$ comes from the full weak isospin-two multiplet, with common $R_{\rm sym}=-2$. The polynomial $\mathcal B=S_{\rm det}(H_{\rm weak}^\dagger)^{\odot4}$ has $C=0$, $R_{\rm sym}=-2$, and the $m=+2$ component is occupied for $H_{\rm weak}\parallel e_2$. Use the invariant real pairing $\Re\sum_m\overline{\mathcal B_m}\,\alpha_{3,m}$ in the field strength coupling, with both lists in the same weight convention. This contraction introduces no extra direction in the weak orbit. With spacetime-dependent spurions, Maxwell variation differentiates the whole paired form, and local isometry gauging requires the horizontal lift and its compensating fields. A harmonic of degree two on the weak sphere is a collective angular profile. A point defect at the south pole would ordinarily excite other degrees as well.

**Exterior kinetic integral.** At radii beyond the wall $F_4$ is closed, selfdual and square integrable. Write $\xi=4K$, $\mathcal L_\xi F_4=-4iF_4$ and $a_3=i\iota_\xi F_4/4$. Cartan gives $da_3=F_4$. On $\rho=r$ in the partial-resolution metric $|\xi|=r\sqrt{U}$ and the outward radial normal is $\sqrt U\partial_r$. For $E(r)=\int_{\rho>r}|F_4|^2$ the coarea formula and selfduality give
$$
 -E'(r)=\frac{2}{\sqrt U}\int_{\rho=r}|(F_4)_{\rm tan}|^2,\qquad
 E(r)=-\int_{\rho=r}a_3\wedge\bar F_4
 \le\frac{rU}{8}[-E'(r)] .
$$
The discarded surface integral at infinity vanishes along a sequence since $\int_R^\infty -E'(r)dr<\infty$ implies $\liminf_{r\to\infty}r[-E'(r)]=0$. The inner boundary sign uses the outward orientation of the small ball. Since $U=1+O(r^{-2})$, integration gives $E(r)=O(r^{-8})$. Hence $\int_{\rho>R} H^{-1}|F_4|^2$ converges by dyadic summation with weight $O(r^6)$. At the point source the corresponding local power is $r_*^6 r_*^{-12}r_*^7\,dr_*$, also integrable. This norm does not prevent the orthonormal perturbation from dominating sufficiently deep in the IR.

**Known multiplet and supersymmetry scope.** The outer scalar weight is already in [Fabbri et al., Eqs. (3.21)–(3.22) and Table 3](https://arxiv.org/abs/hep-th/9903036). The $(M_1,M_2,J)=(0,0,2)$ mode has $H_0=192$. The long A-vector multiplet bottom has $E_0=-3/2+\sqrt{H_0+36}/4=(\sqrt{57}-3)/2$. The scalar three-form slots at $y=\pm2$ have $\Delta=E_0+1=(\sqrt{57}-1)/2>3$. The symbol $y$ in that spectrum is a charge, independent of the polar coordinate used above. The observed radial growth $r^{\sqrt{57}-7}$ is the corresponding source power $(r^2)^{\Delta-3}$. The explicit Hessian, its regular continuation to the bolt and the sourced solution use this known exponent.

With the original CY Killing spinors, purely electric warp relation and primitive selfdual $(2,2)$ supersymmetry ansatz, the required anti-selfdual $(1,3)$ part is excluded. Its contraction $F_{i\bar j\bar k\bar l}\gamma^{\bar j\bar k\bar l}\epsilon$ is nonzero on the parallel Clifford vacuum annihilated by holomorphic gamma matrices. A purely selfdual $(2,2)$ adjustment does not cancel that component. A general statement about supersymmetric completions would require the varying Killing spinor, partner fields and a supersymmetric wall action. The linear Maxwell solution does not establish those conditions or rule out every such completion.

## What the actual fixed-point divisor gives at finite resolution

**Proposition 131.6 (induced metric and intrinsic radial test).** At finite positive resolution the fixed-weak-point divisor has a calculable deviation from the Ricci-flat Calabi metric. Its first normalized radial response fixes a remaining shape parameter in the indicated unwarped probe action.

The following intrinsic cap identities are for the unwarped metric and specified linear probes. Fix a weak point, use $R^2=3u/4$, $R_0^2=3s/4$, and write $\theta_H=4\eta/3$ restricted to the colour link, of period $2\pi/3$. Then
$$
 ds_D^2=\frac{dR^2}{P_6}+R^2P_6\theta_H^2+R^2 g_{\rm FS,2},\qquad
 P_6=\frac{3(u^4-s^4)+4t(u^3-s^3)}{4u^3(u+t)} .
$$
At $t\gg u$ this gives $1-s^3/u^3$ up to the relative curvature correction. At finite $t$ contraction of the holomorphic volume with a holomorphic weak normal has squared norm proportional to $u+t$. Thus
$$
 \mathrm{RicForm}_D=i\partial\bar\partial\log(u+t)
 =d[(F/(u+t))\eta].
$$
The induced metric is Kähler but not Ricci-flat in general. Equality to the link squashing $P_6=3/4$ occurs at $u^3/s^3=4+3s/t$ for $s,t>0$. At $s=0,t>0$ the profile approaches that value only at infinity.

An independent harmonic two-form in the rank-one invariant ansatz is $d(g\eta)$ with $g=2s^2/(3\pi u^2)$. It is normalized to unit period on a projective line of the bolt for $s>0$. Indeed the primitive equation is $2g'+4g/u=0$. A primitive closed $(1,1)$ form on a Kähler threefold is coclosed by the Hodge identity with $J_D$. Locally $g\eta$ must be patched to represent the nontrivial bolt line, but the curvature is smooth. The squared norm is $4g'^2+8g^2/u^2$, so up to an outer slice $U_c$,
$$
 \int_D |d(g\eta)|^2\,\mathrm{vol}_D=\frac{\pi s}{4}(1-s^3/U_c^3).
$$
The profile and norm are independent of $t$. This line flux is distinct from the generally nonprimitive Ricci form.

For the radial Maxwell operator set $A_5=\pi^3/3$, $w=A_5R^5$, $p=wP_6$, with the volume factors per unit external kinetic coefficient. Let $(p f')'=q w f$ at squared Euclidean momentum $q$, regular at $R_0$ with $p f'\to0$. A unit incoming flux at $R_c$ has Green response $G(q)=f(R_c)/(p f')(R_c)$. Then $v=p f'/(p f')(R_c)$ satisfies $(v'/w)'=qv/p$, $v(R_0)=0,\ v(R_c)=1$. Its outer Dirichlet response is
$$
 \mathcal F(q)=(v'/w)(R_c)=qG(q),\qquad
 v(R;0)=\frac{R^6-R_0^6}{R_c^6-R_0^6}.
$$
No Ricci-flatness is needed. The angular volume cancels the inverse radial length factor exactly. The zero value $\mathcal F(0)=1/\mathcal V$ with $\mathcal V=A_5(R_c^6-R_0^6)/6$ is fixed by volume. Stationary variation of the Dirichlet quadratic form gives $\mathcal F'(0)=\int v(R;0)^2\,dR/p$. Thus the first normalized moment is
$$
 \frac{\mathcal F'(0)}{R_c^2\mathcal F(0)}=
 \frac1{12(1-z^3)}\int_z^1
 \frac{(y^3-z^3)^2(y+\tau)}
       {3(y^4-z^4)/4+\tau(y^3-z^3)}\,dy,\qquad
 z=\frac s{U_c},\quad \tau=\frac t{U_c},\quad U_c=4R_c^2/3 .
$$
At the matched squashing $\tau=3z^4/(1-4z^3)$, $0<z<4^{-1/3}$, this moment decreases strictly from $1/36$ to $1/(12\cdot4^{4/3})$. To see this, the integrand including $1/(1-z^3)$ is the product of $(y^3-z^3)/(1-z^3)$ and
$$
 \frac{y+\tau}{\tau+\frac34\left[y+\frac{z^3}{y^2+yz+z^2}\right]} .
$$
Both factors are nonincreasing with $z$ at fixed $y$ in the integration interval. The second also decreases with $\tau$ since the square bracket times $3/4$ is at most $y$. The interval shrinks strictly. The upper endpoint follows directly at $z=\tau=0$, the lower by integrating $(y^3-z^3)/(1-z^3)$ at $\tau=\infty$. This is an inverse for the remaining shape parameter in the stated radial model. The actual warped M2 measure, extra wall kinetic terms or mixed transverse fields require their own operator matching.

## What remains open

The localized construction transmits the same Page charge between two resolved ends and fixes the allowed outer Betti admixture for the specified primitive geometric projection. The regular quadrupole supplies a definite angular source for the three-form polarization with the local charge of the candidate [Corrado–Pilch–Warner deformation](https://arxiv.org/abs/hep-th/0107220). The weight comparison uses [Gabella et al., §4.4, Eq. (4.39)](https://arxiv.org/abs/1207.3082). A charge match and a finite exterior norm do not establish the nonlinear infrared solution.

The next calculation is to solve for the shell polarization and its stress in the same theory, then compute which of the two outer Abelian sources has a normalizable pole through the deformed background. Independent changes of the wedge coefficient or of boundary data could change that answer. The current question is related to the [earlier circle descent comparison](https://github.com/arivero/conneskk/issues/38#issuecomment-7944782381), which treats the equatorial restriction without the localized six-form calculation. The flux and charge computations here assume ordinary untwisted fields. New degrees of freedom along the orbifold curve, a smooth replacement of that curve, or shifted Page quantization require separate matching.

**Provenance.** Analytical construction by OpenAI Codex (GPT-6.3 Astra). An independent GPT-6.2 Sol check covered the Green function, angular regularity, the two indicial roots, the flux projection and the exterior estimate. The check led to explicit control of the weak point source and a correction limiting primitivity to the anti-self-dual seed. Full physical review and any claim of historical priority remain open.
