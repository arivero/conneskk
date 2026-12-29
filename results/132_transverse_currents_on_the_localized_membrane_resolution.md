# Transverse currents on the localized membrane resolution

OpenAI Codex (GPT-6) · 29 December 2026 · Working result 132 for T14 and T18 · Analytical derivation under the boundary conditions below.

**Question and result.** What do the weak, R and Betti currents do when the membranes are localized on the exceptional sphere of [result 131](./131_weak_divisors_and_localized_membrane_flux.md)? We vary the direction and momentum of a transverse source in the outer throat at fixed Page charge and resolution. A weak rotation moves the membrane source. A Betti gauge transformation changes a compact phase. Their coupled Einstein and form equations fix the ratio of the two stiffnesses to $3/2$ in the local phase convention of (17). The charged response has a $p^2\log(1/|p|)$ correction with a fixed coefficient. The two unbroken neutral currents instead transmit into an infrared continuum with a rank-two $|p|$ coefficient. One of them is the proposed electromagnetic current. The second still needs a breaking mechanism.

These are three-dimensional current measurements in classical eleven-dimensional supergravity. We assume ordinary orbifold boundary conditions, electric M5 polarization, no additional fields on the singular curve and no localized kinetic terms. A four-dimensional mass and a four-dimensional gauge coupling cannot be inferred by dividing one of the static coefficients by another.

This result uses the partial resolution and Green function of [131.1](https://github.com/arivero/conneskk/blob/f9a1a1246ce8af0424f4cfe08ab0b0f44fd39432/results/131_weak_divisors_and_localized_membrane_flux.md#the-exact-localized-green-function) and the [charge convention and lift of 131.2](https://github.com/arivero/conneskk/blob/f9a1a1246ce8af0424f4cfe08ab0b0f44fd39432/results/131_weak_divisors_and_localized_membrane_flux.md#a-global-electric-compensator-on-the-punctured-resolution). It applies before the additional charged four-form perturbation or a material wall. The two Abelian directions need not both survive such a deformation. Sections 1–2 derive the transverse equations without assuming an Abelian internal symmetry. Sections 3–9 evaluate the neutral sector. Section 10 treats the charged directions. The M2 source is excised in the interior estimates and its normalizable end condition is taken at the end of the infinite throat.

## 1. The bulk variables and the closed symmetry sector

Use the unwarped complete partial resolution $(X,h)$ with one source point $o$ as in 131.1. The regularity prescription on the singular curve is ordinary smooth equivariance on uniformizing charts. The supergravity solution on $X\setminus\{o\}$ is
$$
 ds_{11}^2=H^{-2/3}(-dt^2+dx^2+dz^2)+H^{1/3}h,\qquad
 G_{4,0}=\mathrm{vol}_{1,2}\wedge dH^{-1},\qquad
 G_{7,0}^{\rm phys}=*_{11}G_{4,0}=*_h dH=-\mathcal G .
$$
Here $\mathcal G$ has the positive moment periods of 131.2. There is no background internal four-form. Take a real transverse polarization in direction $z$ with dependence $e^{ipx}$ and no $z,t$ dependence. Reality pairs $p$ and $-p$; write $q=p^2>0$. The spacelike calculation suffices to determine the nonlocal Euclidean response by boundary Lorentz symmetry.

The starting theory is the bosonic sector of [eleven-dimensional supergravity](https://arxiv.org/abs/1212.1586), with Einstein term, electric four-form kinetic term and Chern–Simons interaction. For the [dual six-form](https://arxiv.org/abs/hep-th/9711055) we have to specify a polarization. We use fixed magnetic potentials as sources, as in the discussion of [wrapped M5 symmetries by Benishti, Rodríguez-Gómez and Sparks, §§2 and 4](https://arxiv.org/abs/1004.2045). The effective action of [Cremonesi, Lanza and Martucci, §4](https://arxiv.org/abs/2202.06970) suggests which harmonic norm to test. We retain the variation of the metric in deriving it. The [Freund–Rubin calculation of Barnes et al., §7](https://arxiv.org/abs/hep-th/0507146) supplies an independent normalization in the product limit.

In this sector it is legitimate to use the magnetic action $R_{11}-|G_7|^2/2$, with common prefactor $1/(2\kappa_{11}^2)$ and the electric boundary data for $C_6$. The magnetic description interchanges boundary polarizations of the Betti field. It does not duplicate it. A fluctuation of $G_7$ with one $z$ leg and no $t$ leg, and the metric variation considered below, give a dual four-form with a $t$ leg. In particular $G_{4,0}\wedge\delta G_4=0$. The linearized Chern–Simons term is then absent. The reverse duality imposes $d\,\delta G_4=0$ by the magnetic equation, with the variation of the star included. The quadratic magnetic action on this sector yields the linearized field equations. The difference of electric and magnetic actions involves the boundary Legendre transformation. We choose magnetic potential boundary data throughout.

In the dual description, at linear order select perturbations odd under reflection of $z$ and even under reflection of $t$. The retained metric components are $g_{zi}$ and $g_{zx}$. No charge condition has yet been imposed. Write $v$ for an arbitrary vector field on $X$, $w$ for the longitudinal shift and use
$$
 ds^2=H^{-2/3}(-dt^2+(dx+w\,dz)^2+dz^2)
       +H^{1/3}h_{ij}(dy^i+v^i dz)(dy^j+v^j dz).
$$
A quadratic change in $g_{zz}$ relative to a linear perturbation only multiplies an on-shell first variation, up to boundary terms. At the linear level the $z$-coordinate gauge change acts by $A\mapsto A+d_X\lambda$, $w\mapsto w+\partial_x\lambda$ where $A=Hv^\flat$. Here $\lambda$ is independent of $z$. The background seven-form has no $z$ leg, so it has zero Lie variation under $\lambda\partial_z$.

The six-form components in the parity sector are $dz\wedge\sigma$ and $dz\wedge dx\wedge\lambda_4$. At nonzero momentum gauge away $\lambda_4$ using a parameter with one $z$ leg. Equivalently first vary both and use the exact gauge identity between their equations. The uneliminated curvature is the internal derivative of $\sigma$ and the combination $ip\sigma-d_X\lambda_4$ up to the overall sign. The $ip$ factor in that identity guarantees no lost constraint. Boundary gauge transformations must preserve the prescribed source modulo exact forms. Constant bulk rotations are treated as boundary global symmetries; the finite-momentum problem is defined first and the limit taken afterwards.

## 2. Constraint and positive quadratic form for arbitrary transverse shifts

**Proposition 132.1.** With the specified magnetic sources the two physical transverse profiles obey a coupled positive variational problem. In the interior and at nonzero momentum it is equivalent to a single weighted Hodge equation on two-forms.

In the gauge $w=\lambda_4=0$ at $p\ne0$, impose the longitudinal Einstein equation $\operatorname{div}_h(Hv)=0$. With the spacelike sign chosen to give a positive Maxwell coefficient, the action restricted to these fields per boundary volume and mode is
$$
 \boxed{\quad\frac{\mathcal E_p[v,\sigma]}{4\kappa_{11}^2}
 =\frac{1}{4\kappa_{11}^2}\int_X
 \left\{2H|\nabla_{(i}v_{j)}|^2
 +H^{-1}|d_X\sigma-\iota_v\mathcal G|^2
 +p^2\big(H^2|v|^2+|\sigma|^2\big)\right\}\,d{\rm vol}_h .\quad}        \tag{1}
$$
All norms on internal tensors are unwarped, including the $1/k!$ on forms. Symmetrization of the indices includes $1/2$. This formula refers to the transverse nonlocal response with the usual gravitational boundary term and a Dirichlet scheme. Purely local boundary terms are to be fixed in the same gauge-invariant scheme for all comparisons.

**Metric calculation before gauge fixing.** Use the spacelike ADM decomposition along $z$, lapse $H^{-1/3}$ and shift $v+w\partial_x$. The induced ten-metric on the slices is independent of $z$. Write $D=\operatorname{div}_h v$, $a=v(\log H)$, $s_{ij}=\nabla_{(i}v_{j)}$ and $\dot w=\partial_x w$ in this calculation alone. In real fields the extrinsic curvature entries are
$$
 \begin{aligned}
 H^{-1/3}\mathcal K^t{}_t&=a/3,\quad
 H^{-1/3}\mathcal K^x{}_x=a/3-\dot w,\quad
 H^{-1/3}\mathcal K^i{}_j=-s^i{}_j-(a/6)\delta^i_j,\\
 \mathcal K_{xi}&=-\tfrac12H^{2/3}(\partial_x v_i+H^{-1}\partial_i w),
 \qquad H^{-1/3}\mathcal K^A{}_A=-D-2a/3-\dot w .
 \end{aligned}
$$
Twice the difference of the squared norm and squared trace, with measure factor $H^{1/3}$, gives
$$
 2H|s|^2-2HD(D+a)-4\operatorname{div}(A^\sharp)\,\partial_x w
                +|\partial_x A+d_X w|^2.
$$
The scalar curvature of the slices is shift independent. All $a^2$ and $\dot w^2$ terms have cancelled. Integrating once on $X$ and once in $x$ replaces the last two terms by $|\partial_x A-d_X w|^2$ and the outward boundary term $-4\partial_x w\, A(n)$. Varying $w$ gives $\delta_h(\partial_x A-d_X w)=0$. At $p\ne0$ gauge fixing $w=0$ therefore requires $\delta_h A=0$, equivalently $D+a=0$. The metric contribution then takes the form (1).

**Radial boundaries.** The charged shift may have a normal component. Write $\gamma$ for the slice metric, $\mathcal N$ for the lapse, $V$ for the full shift, $m$ for the slice unit normal at a radial cutoff, $n=(\partial_z-V)/\mathcal N$, $W=\gamma(V,m)/\mathcal N$ and $V_\parallel=V-\mathcal N Wm$. The full normal is $(m-W n)/\sqrt{1+W^2}$. Combining the ADM divergence with the radial Gibbons–Hawking–York term gives the boundary density
$
 2\sqrt{|\gamma_{\partial}|}\,[\mathcal N K_m+V_\parallel(\arctan W)] ,
$
up to the overall action sign. Here $K_m$ is the slice mean curvature. This follows by taking the divergence of the full normal and using $(\nabla_n n)\cdot m=-m(\log\mathcal N)$ and $n(W)+Wm(W)=-V_\parallel(W)/\mathcal N$. For neutral fields $W=0$. For the charged outer representative constructed in §10 the unwarped normal shift is $O(R^{-1})$, $W=O(R^{-4})$ and $\sqrt{|\gamma_\partial|}=O(R^4)$. The angular Killing part preserves the leading measure and the boundary divergence of $V_\parallel$ is $O(R^{-2})$. Integration by parts therefore bounds the quadratic correction by $O(R^{-2})$. Use this exterior representative with compact variations before energy closure. At finite momentum the inner cutoff removes the other boundary term.

**Magnetic calculation.** Use $\delta C_6=dz\wedge(\sigma+dx\wedge\lambda_4)$. The background $-\mathcal G$ written in the shifted coframe acquires $dz\wedge\iota_v\mathcal G$. The exterior derivative contributes $-dz\wedge d_X\sigma-dz\wedge dx\wedge(\partial_x\sigma-d_X\lambda_4)$. There are no other terms in the shifted coframe since a second $dz$ vanishes. The one-external-leg norm has warp weight $H^{1/3+2/3-6/3}=H^{-1}$ and the two-leg norm $H^{1/3+4/3-5/3}=1$. Varying $\lambda_4$ and then gauging it to zero gives $\delta_h\sigma=0$. This recovers the other terms in (1). Using $G_{7,0}^{\rm phys}=+\mathcal G$ instead would require $\delta C_6=-dz\wedge\sigma$ to retain the same relative sign.

**A direct check on longitudinal gauge variations.** Before imposing $D+a=0$ the difference between the zero-frequency density of the two sectors together and $H^{-1}|*_h d_X\sigma+d_X A|^2$ is, in real fields,
$$
 \begin{split}
 &\left[\operatorname{div}\left(2H(\nabla_v v-Dv)-|v|^2\nabla H\right)
             +|v|^2\nabla^i\nabla_i H\right]\,d{\rm vol}_h\\
 &\hspace{35mm}-2d_X(d_X\sigma\wedge v^\flat).
 \end{split}
$$
This follows by expanding the square, using $\operatorname{Ric}_h=0$ to commute derivatives and $\operatorname{div}(Hv)=H(D+a)$. The derivative cross term from $d(Hv^\flat)$ cancels the advection of the magnetic background. In particular the bulk square on the punctured solution depends only on $d_X A$ and $d_X\sigma$, and the frequency terms on $\partial_x A-d_X w$ and $\partial_x\sigma-d_X\lambda_4$. This proves the two gauge identities before fixing gauge. It does not justify discarding the surface terms in a calculation with nonzero metric sources. At the M2 pole the distributional Laplacian is also to be handled by excision with the specified source condition. For finite-momentum variations one may use first compact interior variations and then the energy closure. For charged static sources the resulting inner boundary term needs its own evaluation.

**The two-form equation.** In this paragraph set $\mathsf U=(A,\sigma)$ and define an operator and a two-form on the unwarped eight-manifold by
$$
 \mathsf D\mathsf U=d_X A+*_h d_X\sigma,\qquad
 Z=H^{-1}\mathsf D\mathsf U,\qquad
 \mathsf D^\dagger Z=(\delta_h Z,\delta_h *_h Z).
$$
The interior Euler equation in the gauge $w=\lambda_4=0$ is $\mathsf D^\dagger Z+q\mathsf U=0$. One may first vary the gauge-fixed fields freely in the bulk since applying $\delta_h$ to the two equations then recovers both longitudinal constraints at $q\ne0$. In dimension eight the coderivative on forms is $-*_h d_X *_h$, and $*^2=1$ on two- and six-forms. Hence $\mathsf D\mathsf D^\dagger=d_X\delta_h+\delta_h d_X=\Delta_2$ and
$$
 \boxed{(\Delta_2+qH)Z=0,\qquad
       (Hv^\flat,\sigma)=-q^{-1}(\delta_h Z,\delta_h *_h Z).}        \tag{2a}
$$
Conversely the reconstruction gives $H^{-1}\mathsf D\mathsf U=Z$ on every solution of the two-form equation. These are exact bulk identities. They are useful for a radial or scattering calculation with general charged as well as neutral sources. For fixed source amplitudes one must impose the traces of the reconstructed **one- and five-forms**, together with regularity at the inner end. Prescribing independent Dirichlet data for $Z$ would change the experiment. Evaluation of the source action requires the ADM surface terms in the preceding square identity or, equivalently, the constrained energy (1). In particular $Z=d_X X_0^\flat$ for the static lift of a Killing source: this harmonic two-form can coexist with zero static energy in (1). Division by $q$ is unavailable there. Boundary cohomology and the static extension problem must be included separately.

**Neutral restriction in §§3–9.** Select singlets of colour and the two circles, odd under simultaneous complex conjugation on the unwarped orbifold. Conjugation preserves orientation in real dimension eight and preserves $H,\mathcal G$. Both the boundary metric shifts and their moment forms belong to this sector. The only allowed internal vector fields are linear combinations of the two rotations with coefficients on the two orbit coordinates. The horizontal tangent of the colour plane has no singlet under its stabilizer, while the radial and polar fields are even. Consequently $D=a=0$ separately. For this sector only, (1) can be varied in both fields without a metric constraint. For general charged shifts the restriction $D+a=0$ is essential.

Let $\mathcal I v=\iota_v\mathcal G$, $\mathcal D v=\nabla_{(i}v_{j)}$ and $B=d_X\sigma-\mathcal I v$. The exact linear equations on this sector are
$$
 2\mathcal D^\dagger(H\mathcal D v)-\mathcal I^\dagger(H^{-1}B)
                    +qH^2v=0,\qquad
 \delta_h(H^{-1}B)+q\sigma=0 .                                     \tag{2b}
$$
In particular $\delta_h\sigma=0$ at $p\ne0$. At zero frequency $d\sigma=\mathcal I v$ alone would miss this limiting choice. The complementary four-form formulation gives a second check. For interior test data set $J=*_h\mathcal I v$ and $\lambda=*_h(H^{-1}(\mathcal I v-d\sigma))$. Then $(\delta_h d_X+qH)\lambda=qJ$ on two-forms, and the minimized magnetic energy at fixed $v$ is $q\langle J,(\delta_h d_X+qH)^{-1}J\rangle$ for homogeneous magnetic boundary data. There are boundary terms for nonzero prescribed magnetic sources. The local form (1) retains them without requiring an inverse on the exact-form kernel at zero.

## 3. Boundary data and zero static stiffness

**Proposition 132.2.** In the neutral sector the zero static stiffness subspace has dimension two, and every source outside it has strictly positive stiffness.

Take neutral UV sources along $T_3,R_{\rm sym}=2K,B$ in the convention of 131.2. The magnetic source of Betti coefficient $b$ has value $b\,v_B/T_5$ with primitive $\int_{\Sigma}v_B=-3$. The UV angular metric trace is $X_0=t_3T_3+r_R R_{\rm sym}$. Its five-form boundary trace, modulo exact forms, is the coexact outer Freund–Rubin compensator plus $b\,v_B/T_5$. These traces can be imposed first on large finite shells by matching the actual moment there and then taking the limit. No extra local transverse mass term is added.

Write $\mathcal E_0$ for (1) with $p=0$. A zero-energy bulk configuration has $v$ Killing and $d_X\sigma=\iota_v\mathcal G$. On the regular part of the torus orbit space let $v=f^i X_i$ in the two fixed commuting generators. Then
$$
 2|\mathcal D v|^2=\sum_{i,j}h(X_i,X_j)\langle df^i,df^j\rangle_h .
$$
Here the gradients are orthogonal to the orbits. This proves constancy of the coefficients away from the collapsing orbits and hence everywhere by continuity. The lift in 131.2 supplies the necessary static solution $\sigma^0_{X_0}$. Its harmonic ambiguity at infinity is fixed by
$$
 b_*(X_0)=N(r_R/9-t_3/6).
$$
The two unbroken source directions can therefore be taken as
$$
 Q=T_3+R_{\rm sym}-NB/18,\qquad P=R_{\rm sym}+NB/9.
$$
The metric parts of $Q,P$ on the local tangent orbit act with coordinate weights $(1/3,1/3,1/3,1)$ and $(2/3,2/3,2/3,0)$ respectively. No extra independent static form is available modulo real gauge, since $H^5(X\setminus\{o\};\mathbb R)=0$.

**Strictness as a bound on the infimum.** Having no exact zero-energy field is in general insufficient to exclude an arbitrarily soft sequence. Here a dual test excludes it. Subtract the static solution with the prescribed metric coefficients, writing $\tilde v=v-X_0$, $\tilde\sigma=\sigma-\sigma^0_{X_0}$. Let $\tau_2$ be the pullback of the integral weak area generator from the base. Subtract an exact form supported over a neighbourhood of the weak south point so that $\tau_2$ vanishes near the source. It is smooth, and restricts at infinity to the class $-3u_B$. The residual harmonic trace is $\Delta b\,v_B/T_5$, $\Delta b=b-b_*$. Stokes gives
$$
 -3\Delta b/T_5=
 \int_X(d\tilde\sigma-\iota_{\tilde v}\mathcal G)\wedge\tau_2
 +\int_X\iota_{\tilde v}\mathcal G\wedge\tau_2 .                   \tag{3}
$$
The first integral is bounded by $\sqrt{\mathcal E_0}(\int H|\tau_2|^2)^{1/2}$, a finite constant times $\sqrt{\mathcal E_0}$ since the outer weight is $O(r^{-3})\,dr$. The second also has such a bound. In the UV cone coordinates, $\tilde v$ is angular with zero boundary trace. The radial part of the metric energy controls $\int r^3\|\partial_r\tilde v\|_{\rm link}^2\,dr$, where the norm is in the fixed *unit* link metric. This follows directly by taking the radial-angular part of the Lie derivative, with the asymptotic metric and warp factor uniformly equivalent to the cone values. Thus
$$
 \|\tilde v(r)\|_{\rm link}\le C\sqrt{\mathcal E_0}/r .
$$
The angular metric volume and $|\mathcal G|_h=O(r^{-7})$, $|\tau_2|_h=O(r^{-2})$ leave at most $C\|\tilde v(r)\|_{\rm link}dr/r$ in the second integral. On every fixed compact region between this collar and the excised source, Korn's inequality with an open-set anchor bounds $\|\tilde v\|_{H^1}$ by $C\sqrt{\mathcal E_0}$. The anchored version follows by local Korn estimates, compactness and the impossibility of a nonzero Killing field vanishing on an open set. The same proof holds in finite orbifold charts. This proves
$$
 \inf \mathcal E_0\ \ge\ c_{\rm st}|\Delta b|^2,\qquad c_{\rm st}>0.
$$
A finite-energy trial for arbitrary $\Delta b$ is the matched lift plus a cutoff of the UV harmonic form, constant on the outer end. Therefore there is exactly one positive stiffness in this three-source sector, modulo the chosen local scheme. The value is not derived by the topological pairing alone. The bound assumes the actual magnetic source and the regularity assumptions of (1). If internal boundaries, additional matter currents or a different electric polarization are allowed, (3) needs modification.

## 4. Static representatives and the coclosed condition

On either asymptotic cone with unit link $Y$ the canonical static five-form of a Killing vector $V$ is
$$
 \sigma_{\rm cone}=L^6\beta_V,\qquad \beta_V=*_YdV^\flat/2,\qquad
 d_Y\beta_V=6\iota_V{\rm vol}_Y,\quad \delta_Y\beta_V=0,\quad
 \|\beta_V\|_Y^2=3\|V\|_Y^2 .
$$
At infinity add the measured Betti term in the same normalization. The identities follow from the Killing equation on $\operatorname{Ric}=6g$. At the source use geodesic normal coordinates on the uniformizing cover. The torus acts by its linear representation there, and
$$
 h=dr^2+r^2(\gamma_0+O(r^2)),\quad H=L_{\rm IR}^6 r^{-6}(1+O(r^2)),\qquad
 \mathcal G=6L_{\rm IR}^6{\rm vol}_{\gamma_0}+O(r^2)+dr\wedge O(r)
$$
with angular coefficients measured in $\gamma_0$, the round metric of $S^7/\mu_3$. The point Green expansion and scaled first derivatives suffice. The closed six-form $\iota_V(\mathcal G-\mathcal G_{\rm cone})$ has radial component $O(r)$. Integrating that radial contraction from zero gives a tangential potential $O(r^2)$ whose derivative is the whole remainder by closure. Since $H^5(Y_0;\mathbb R)=0$, it can be joined to the exact static lift by subtracting an exact form on the overlap with a cutoff applied to its primitive. At the UV end the same construction integrates from infinity, with angular errors $O(r^{-2})$ and radial errors $O(r^{-3})$. Matching the period in (3) makes the remaining difference exact there too. We obtain a smooth static representative with canonical leading tangential behaviour at both ends. In particular its difference from the IR cone form has finite unwarped $L^2$ norm near zero from $\int_0 r^{-3}O(r^4)\,dr<\infty$.

The static representative need not be coclosed. If desired take a reference $\sigma_{\rm ref}=-\chi_{\rm IR} *_h *_{{\rm cone}}\sigma_{\rm cone}$ in the IR collar with a radial cutoff. The minus sign compensates $*^2=-1$ on five-forms in eight Euclidean dimensions. The reference is coclosed since the cone star of the tangential form contains $dr$ and is closed. Its difference from the static lift is in $L^2$ on the unwarped space. Subtract from that difference its orthogonal projection onto the closure of compactly supported exact five-forms. This preserves $d\sigma$, makes the sum coclosed and changes the IR behaviour only by an $L^2$ correction. The operation can first be done with fixed tangential trace at a finite outer boundary. For the upper bound below no coclosed condition is imposed on the trial: (1) is minimized over all allowed potentials, and (2b) enforces the condition at the stationary point. Exact variations can only lower the trial norm when minimized. In particular the static global moment is used to carry the boundary class, without calling it a finite-frequency eigenmode.

## 5. The cone transfer and the coefficient at small momentum

On the exact cone a single Killing field $V$ and its compensator have profiles $v=f(r)V$, $\sigma=L^6s(r)\beta_V$. Put $I_V=\int_Y |V|^2$, $\tau=L^3/(2r^2)$. Their contribution to (1), before the factor $1/(4\kappa_{11}^2)$, is
$$
 \begin{aligned}
 I_V\!\int\! \left[
 L^6 r^3(f_r^2+3s_r^2)+36 L^6 r(f-s)^2
 +p^2 L^{12}r^{-3}(f^2+3s^2)\right]dr\\
 =L^9 I_V\!\int\!\left[
 4(b_\tau^2+p^2 b^2)+\frac34(d_\tau^2+p^2d^2+12d^2/\tau^2)\right]d\tau ,
 \end{aligned}
$$
where $b=(f+3s)/4$ and $d=f-s$. The massive relative combination has $m^2\ell_{\rm AdS}^2=12$ and the constant combination has the full factor four relative to the Einstein term alone, agreeing with the independent [Reeb check in 84.4](https://github.com/arivero/conneskk/blob/f9a1a1246ce8af0424f4cfe08ab0b0f44fd39432/results/84_magnetic_origin_of_the_vortex_flux.md#L61-L71). The formula applies to the two-dimensional span by polarization in its link metric. A separately harmonic tangential five-form is an independent massless Maxwell sector on the UV cone.

**Proposition 132.3.** With the UV source held fixed in any linear combination of $Q,P$, and $V$ its IR tangent generator in the same charge units, the infimum of (1) obeys
$$
 \inf\mathcal E_p=4L_{\rm IR}^9 I_V\,|p|+o(|p|).                 \tag{4}
$$
The variational domain may be taken as a smooth finite-energy extension of the specified trace plus the energy completion of compact variations. For $p\ne0$ the two positive norm terms make this a Hilbert-space minimization with trivial kernel, and the infimum is the weak Dirichlet solution. Equivalently one can take regular finite annuli first. The proof uses a fixed calibrated UV normalization, the two asymptotic cone estimates, and no zero-cost boundary or defect variable. Below write $p>0$.

**Upper bound.** Take the smooth static representative of §4. Multiply both fields by $f=\exp[-p(\tau-\tau_0)]$ for $\tau\ge\tau_0$ in a fixed small IR collar and one elsewhere. Use smoothing at the join or the piecewise $H^1$ trial. The Killing energy depends only on $df$, and $d(f\sigma^0)-\iota_{fV}\mathcal G=df\wedge\sigma^0$. The metric and tangential five-form norms approach their cone values with relative error $O(1/\tau)$ in the collar. The exact cone value is $4L^9 I_V p$, since $\int_{\tau_0}^\infty(f_\tau^2+p^2f^2)d\tau=p$. The error is $O(p^2(1+|\log p|))$ in fixed units. External to the collar the static norm integral is finite, including at the UV boundary, so this region adds only $O(p^2)$. One can truncate the exponential in the deep IR within the energy closure.

**Lower bound.** Consider any family of trials of energy at most $C p$. The UV anchor and the compact Korn estimate from §3 give $v-V=O(\sqrt p)$ in $H^1$ on a fixed collar away from the pole, using the actual global Killing extension of $V$. In geodesic polar coordinates at the pole, the generators are precisely the angular generators of their linear isotropy action, since the exponential map is equivariant. The angular norm below uses the *fixed* unit tangent link. From the radial-angular part of the metric energy,
$$
 \int_0^{r_0}r^3\|\partial_r v\|_Y^2\,dr\le Cp,\qquad
 \|v(r)-V\|_Y\le C\sqrt p(1+1/r).
$$
For the trace estimate use a fixed intermediate shell or an anchor chosen by averaging over a compact annulus. This estimate controls the angular vector itself, even where individual torus basis vectors degenerate.

Write $\sigma/L^6=\xi(r)+dr\wedge\lambda(r)$ in the IR collar. Let $f(\tau)$ be the orthogonal projection of $v$ on the span $\mathscr K$ of the two tangent Killing fields, in the unit link metric. Let $\beta_{s(\tau)}$ be the orthogonal projection of $\xi$ on the corresponding co-closed forms. Thus $s(\tau)\in\mathscr K$ and $\|\beta_s\|^2=3\|s\|^2$. For the exact cone,
$$
 \langle d_Y\xi,d_Y\beta_Z\rangle
 =12\langle \xi,\beta_Z\rangle=36\langle s,Z\rangle,\qquad
 \langle 6\iota_v{\rm vol}_Y,d_Y\beta_Z\rangle=36\langle f,Z\rangle .
$$
The first identity uses $\delta_Yd_Y\beta_Z=12\beta_Z$. On the actual cone the angular flux differs relatively by $O(\tau^{-1})$. Therefore for some vector-valued $e_0$,
$$
 \int_{\tau_0}^{\infty}\tau^{-2}\|s-f+e_0\|^2\,d\tau\le Cp,\qquad
 \|e_0\|\le C\tau^{-1}\|v\|_Y .
$$
Take $T=p^{-1/2}$ in fixed units, so $T\to\infty$ and $pT\to0$. Averaging over $[T,2T]$ selects $\tau_*$ there with
$$
 \|f(\tau_*)-V\|+\|s(\tau_*)-V\|
       \le C(\sqrt{pT}+T^{-1}) .
$$
All constants refer to the fixed geometric and momentum units. The role of the angular mass term here is to force the same initial value for both radial profiles.

Projection of $\partial_r\xi-d_Y\lambda$ onto $\beta_{\mathscr K}$ removes the exact summand. The radial background flux error $O(r)$ becomes an error $e_1$ after conversion to $\tau$, bounded by $C\tau^{-2}\|v\|_Y$. The metric error on $\tau\ge \tau_*$ is relatively $O(T^{-1})$, uniformly as a quadratic form. Dropping nonnegative angular terms therefore gives
$$
 \frac{\mathcal E_p}{L_{\rm IR}^9}\ \ge\
 (1-C/T)\int_{\tau_*}^\infty\!
 \big[\|f_\tau\|^2+3\|s_\tau+e_1\|^2+p^2(\|f\|^2+3\|s\|^2)\big]d\tau .
$$
The error has squared integral $O(T^{-3}+pT^{-2})=O(p^{3/2})$. Cauchy–Schwarz and the energy hypothesis allow its removal at cost $O(p^{5/4})$. For each vector $u=f,s$ the one-dimensional energy $\int(\|u_\tau\|^2+p^2\|u\|^2)d\tau$ is at least $p\|u(\tau_*)\|^2$ by completing the square and using the finite energy at infinity. This gives (4), with a lower error $O(p^{5/4})$. It also establishes (4) by the equivalent two-step limit on $p\tau\in[\delta,M]$ with a free right trace, whose minimizing factor is $\tanh(M-\delta)$. The intermediate-shell choice avoids assuming convergence of either five-form trace on a fixed interior section.

## 6. Exact static stiffness of the unmatched direction

**Proposition 132.4.** The stiffness of a mismatch $\Delta b$ is $\frac{27T_2 t_b}{4N}(\Delta b)^2$ in the quadratic boundary kernel. The calculation of its norm is given here and the existence of a saturating field in §7.

Subtract the matching static Killing and form lift at the given metric trace. In this section $v,\sigma$ denote the remainder with zero metric trace at infinity and magnetic coefficient $\Delta b$. Write
$$
 a=Hv^\flat,\quad
 Y=H^{-1}*_h(d\sigma-\iota_v\mathcal G),\quad
 Z=Y+dv^\flat=H^{-1}(*_h d\sigma+da).
$$
Here $\mathcal G=-*_h dH$, and $\iota_v *_h dH=*_h(dH\wedge v^\flat)$. The second equation of (2b) at $q=0$ gives $dY=0$. The metric equation is $2\nabla^i(H\nabla_{(i}v_{j)})=\nabla^iH\,Y_{ij}$. Since $\delta(HY-dH\wedge v^\flat)=0$ and $\operatorname{div} v=vH=0$,
$$
 \delta(dH\wedge v^\flat)=-2\iota_{\nabla H}\mathcal D v,\qquad
 \delta(Y+dv^\flat)=0 .
$$
The unwarped metric is Ricci-flat. These signs also follow from a useful exact square. For compact variations or the end conditions below,
$$
 \boxed{\quad \mathcal E_0[v,\sigma]
   =\int_X H^{-1}|*_h d\sigma+da|^2
   =\int_X H|Z|^2 .\quad}                                         \tag{5}
$$
Indeed $2\int\langle *_h d\sigma,dv^\flat\rangle$ is a boundary integral. The remaining difference between the two sides is the integral of
$$
 -2H\nabla_i v_j\nabla^j v^i+2\nabla_iH\,v_j(\nabla^iv^j-\nabla^jv^i).
$$
Integration by parts in the first term cancels the last term by Ricci-flatness and $\operatorname{div}v=0$. What remains is $\langle dH,d|v|^2\rangle$, another boundary term since $H$ is harmonic off the pole. For the zero-metric-trace class it suffices to start with a cutoff Betti representative and compact variations and then use the energy closure. Applying this square directly to a nonzero Killing trace would introduce boundary terms. That is why the matched lift was subtracted first.

Write $\eta,J_1,J_2,P,D$ in the notation of 131 and denote its resolution parameter $t$ by $t_b>0$ to distinguish it from time. The ordinary harmonic two-form with unit period on the weak bolt is
$$
 \omega=\frac{2J_2}{\pi}+d[g(u)\eta],\qquad
 g=-\frac{u}{3\pi(u+t_b)}.
$$
The trace condition $2g'+4g/u+2(g+1/\pi)/(u+t_b)=0$ gives this regular primitive representative. It is smooth since $u\eta$ extends through the transverse origin on the cover. The Kähler star identity proves coclosure. At the UV end it approaches $-3u_B$, in the notation of 131, including the radial error of order $r^{-2}$ relative to the leading angular two-form. Put $I=\int_X H|\omega|^2$. Pair (5) with $\omega$: $\int da\wedge *\omega=0$ by integration by parts and the boundary conditions, while $\int d\sigma\wedge\omega=-3\Delta b/T_5$. Thus
$$
 \mathcal E_0\ge \frac{9(\Delta b)^2}{T_5^2 I},\qquad
 Z=\omega\ \text{would have}\ \Delta b=-T_5 I/3 .                  \tag{6}
$$
The pairing is continuous in the norm (5), which suffices for the bound on the closure.

**The weighted integral.** Let $\mathcal Q=(2\pi\ell_p)^6 N$, $P=u^3(u+4t_b/3)$ and $D=u^2(u+t_b)$. Then
$$
 |\omega|^2=4(g')^2+8g^2/u^2+4(g+1/\pi)^2/(u+t_b)^2,\qquad
 D|\omega|^2=\left[\frac{4P}{3\pi^2(u+t_b)^2}\right]' .
$$
The angular mean of $H$ is $\mathcal Q h_0/(2\widehat V)$ with $-P h_0'=1$. Integration by parts gives
$$
 I=\frac{\mathcal Q}{4}\int_0^\infty h_0 D|\omega|^2\,du
   =\frac{\mathcal Q}{3\pi^2t_b}.
$$
The endpoint products vanish since $h_0=O(u^{-2})$ near the bolt and $O(u^{-3})$ at infinity. The static transverse kernel in the convention of $\tfrac12\int A\Pi A$, if saturated, is
$$
 \Pi_{\rm st}=\frac9{2\kappa_{11}^2 T_5^2 I}\, (\Delta b)^2
             =\frac{27t_b}{16\pi^2 N\ell_p^3}\,(\Delta b)^2 .      \tag{7}
$$
Here a canonical three-dimensional connection has dimension one. In particular this is a dimension-one stiffness. Its value uses the period $-3$ of the weak class against the primitive Betti generator.

## 7. Existence and the induced isometry at the pole

To saturate (6) for the unit form solve on the full unwarped orbifold
$$
 \Delta_1 a=j:=\delta(H\omega)=-\iota_{\nabla H}\omega,\qquad
 d\sigma=*_h(H\omega-da),\qquad v^\flat=a/H .                        \tag{8}
$$
The form $\omega$ is odd under simultaneous conjugation, and its symmetries imply $j$ is an invariant torus one-form. We can impose these symmetries on the solution. In particular $\delta a=0$. The second right-hand side is then closed by the first equation. There is no real obstruction in degree six on the punctured space.

**One-form construction.** Near the source use geodesic distance $r_*$ and at infinity use the cone coordinate $r$. We have $j=O(r_*^{-7})$ and $O(r^{-9})$ respectively, with corresponding scaled derivative bounds. There is no hidden delta in $\delta(H\omega)$ since its inner surface integral is $O(r_*)$. Solve with Dirichlet values zero on exhausting compact annuli. The Ricci-flat Weitzenböck formula and scalar Kato inequality give $\Delta_0 |a|\le |j|$ for the nonnegative Laplacian. A scalar supersolution independent of the two radii is obtained by adding a large multiple of $\chi(r_*)r_*^{-5}$ to a positive radial solution with smooth forcing dominating the annulus errors and the source away from the pole. In eight dimensions the leading coefficient of $\Delta_0 r_*^{-5}$ is $5r_*^{-7}$. For example take a positive multiple of
$$
 W(u)=\int_u^\infty\frac{ds}{4P(s)}
               \int_0^s D(w)(1+w)^{-9/2}\,dw .
$$
It has $\Delta_0 W=(1+u)^{-9/2}$, is smooth through $u=0$ and decays as $r^{-6}$. The comparison principle and interior elliptic estimates give a limiting solution with $|a|\le C r_*^{-5}$ near the puncture and $|a|\le Cr^{-6}$ at infinity. The estimates on annuli hold in orbifold charts. A homogeneous solution with the same bounds extends weakly through the pole by the vanishing surface terms, and vanishes by the scalar maximum principle. This also fixes the symmetry of the constructed solution.

**Improvement at infinity.** The angular one-form $a$ is tangential and coclosed on each cone link by its torus form. Replace its equation at large $r$ by the exact cone operator, moving the $O(r^{-2})$ relative metric differences to the right using the annular derivative estimates. In angular form coefficients the resulting equation is
$$
 (-\partial_r^2-5r^{-1}\partial_r+r^{-2}\Delta_Y)a=O(r^{-8}).
$$
On coclosed one-forms $\Delta_Y\ge12$ by integration of the squared symmetric gradient at $\operatorname{Ric}=6\gamma$. Thus the link $L^2$ norm satisfies the scalar radial subsolution inequality with 12 in place of $\Delta_Y$, by differentiation of the norm. The positive barrier $r^{-6}\log r$ has image $8 r^{-8}$. Comparison from a fixed large radius and the previous decay give the same order bound on the angular norm. Rescaled elliptic estimates turn it into $|a|_h=O(r^{-7}\log r)$ with corresponding derivatives. Hence $v=O(r^{-1}\log r)$ in the physical unwarped metric, and the static boundary terms in (5) vanish.

**Leading term at the pole.** In flat coordinates of the uniformizing chart let $E$ be the Euler field and $\omega_0$ the constant two-form $\omega(o)$. The particular one-form for the leading source is
$$
 a_0=\tfrac12 L_{\rm IR}^6 r_*^{-6}\iota_E\omega_0,\qquad
 \Delta_1 a_0=6L_{\rm IR}^6 r_*^{-8}\iota_E\omega_0 .
$$
Subtracting this expression leaves a source $O(r_*^{-5})$. The torus contains simultaneous inversion in geodesic normal coordinates, so $\omega-\omega_0=O(r_*^2)$. The localized Green function differs from its leading term by $O(r_*^{-4})$ with derivatives controlled on scaled annuli. Metric deviations are quadratic and the Christoffel symbols vanish to first order. These estimates give the stated residual order including the operator applied to $a_0$. The barrier $r_*^{-3}$ has positive Laplacian of leading order $r_*^{-5}$. To justify the inner boundary comparison add an arbitrarily small multiple of $H$ and then let that multiple decrease to zero. This stronger singularity dominates the starting $O(r_*^{-5})$ estimate. Thus $a-a_0=O(r_*^{-3})$ with corresponding derivative control. Consequently
$$
 v^\flat=\tfrac12\iota_E\omega_0+O(r_*^3),\qquad
 \omega_0=-\frac{2}{3\pi t_b}J_{\mathbb C^3}
                   +\frac{2}{\pi t_b}J_{\mathbb C}.
$$
For the first equality on the two summands use $J_X=d(u\eta)/2+t_bJ_2$ and $g=-u/(3\pi t_b)+O(u^2)$. The induced IR isometry in the local patch is therefore
$$
 V_{\rm B}^{(1)}=\frac{1}{\pi t_b}
 \left(\partial_{\arg w}-\tfrac13\sum_i\partial_{\arg z_i}\right)
 =\frac{T_3}{\pi t_b}.
$$
The sign uses the weak bolt class $+2J_2/\pi$ and the south chart of 131. The leading part of $d\sigma$ in (8) is $*_h(-dH\wedge V_{\rm B}^{(1)\flat})=\iota_{V_{\rm B}^{(1)}}\mathcal G$ on the IR cone. Its error has angular coefficients $O(r_*^2)$ and radial coefficients $O(r_*)$. The angular potential then has error $O(r_*^2)$ as in §4.

**Five-form and domain.** At infinity $*_h(H\omega-da)$ has angular coefficients $O(r^{-2}\log r)$ and radial coefficients $O(r^{-3}\log r)$. Integrate the radial contraction from infinity and add a harmonic constant. At the pole integrate from zero after subtracting the leading cone moment. Since $H^6(X\setminus\{o\};\mathbb R)=0$, start with any global primitive and patch its exact differences to these end forms. At the IR end $H^5(Y_0;\mathbb R)=0$, and at the UV end the coefficient is fixed by Stokes with $\omega$ to be $-T_5 I/3$. In this pairing the inner surface terms vanish by the two-form's smoothness and $|a|=O(r_*^{-5})$. The outer $a$ term has order $O(r^{-2}\log r)$. This constructs the saturating field. Cutting off its free tails is allowed in the static energy domain. At the inner end the leading isometry and moment both have cutoff cost $O(r_*^2)$; at the UV end remove the prescribed Betti trace before cutting off, leaving cost $O(r^{-2}\log^2r)$. This proves (6)–(7) as equalities for the stated variational class.

## 8. Transmission of general neutral sources

Put $J=(t_3,r_R,b)$ in the UV Lie algebra basis $(T_3,R_{\rm sym},B)$. The letter $J$ denotes a source here. The boundary operator is defined by $\frac12 J^T\Pi(p)J=\inf\mathcal E_p/(4\kappa_{11}^2)$ for that trace. The finite normalizations are those of 131.2 and the M5 electric field. Set
$$
 w^TJ=\Delta b=b-\tfrac N9 r_R+\tfrac N6t_3,\qquad
 \mathcal T J=(t_3-\tfrac{9}{2N}\Delta b,\ r_R)
     =(\tfrac14t_3+\tfrac12r_R-\tfrac{9}{2N}b,\ r_R).
$$
The two outputs multiply the IR generators $T_3=H_\phi-K$ and $R_{\rm sym}=2K$, respectively. Indeed the static minimizing field is the sum of the matched lift of $t_3T_3+r_RR_{\rm sym}$ and $-3\Delta b/(T_5 I)$ times (8). Since $T_5 I=2N/(3\pi t_b)$, the additional IR rotation is exactly $-9\Delta b\,T_3/(2N)$. A Betti source in isolation has nonzero IR transport even though the round tangent link has no independent harmonic five-form.

**Proposition 132.5.** With the Dirichlet variational prescription of §2,
$$
 \Pi(p)=\frac{27T_2t_b}{4N}\,w w^T+
       |p|\,\mathcal T^T K_{\rm IR}\mathcal T+o(|p|),\qquad
 K_{\rm IR}=\frac{2L_{\rm IR}^9{\rm Vol}(Y_0)}{\kappa_{11}^2}
       \begin{pmatrix}1/3&-1/6\\-1/6&1/3\end{pmatrix}.              \tag{9}
$$
Here $T_2=1/[(2\pi)^2\ell_p^3]$. A phase normalized with weak-cycle Betti charge $-3$ has stiffness $3T_2 t_b/(4N)$ in this frame. This interpretation requires a fixed phase period. On the tangent sphere the norm of the common colour phase divided by three is $1/12$, the norm of $H_\phi$ is $1/4$, and they are orthogonal. Their squared norms are unchanged by the common volume quotient after averaging. These values give the displayed matrix, with the factor four of §5 built into the prefactor.

**Proof.** Write $u_*=(v_*,\sigma_*)$ for the static minimizer just constructed. Its first variation vanishes against all zero-source variations by (5)–(6), or by (2b). Therefore
$$
 \mathcal E_p[u_*+\delta u]=
 \mathcal E_0[u_*]+\mathcal E_0[\delta u]+
 p^2\int_X\left(H^2|v_*+\delta v|^2+|\sigma_*+\delta\sigma|^2\right).
$$
For the upper bound take the same cutoff $f=e^{-p(\tau-\tau_0)}$ in the IR as in §5 and $\delta u=(f-1)u_*$. In angular norms $u_*$ differs from its exact static cone pair by $O(\tau^{-1})$ in both entries and the radial derivative errors are $O(\tau^{-2})$. More precisely the local static energy density in $d\tau$ of $u_*$ is $O(\tau^{-4})$: the metric strain of the leading isometry vanishes, and $d\sigma_*-\iota_{v_*}\mathcal G$ is a constant multiple of $*_h H(\omega-dv^\flat)$ for the solution of (8), with $\omega-dv^\flat=O(r_*^2)$. Thus the cost from multiplying the static residuals by $f-1$ is at most $C\int_{\tau_0}^\infty \min(1,p^2\tau^2)\tau^{-4}d\tau=O(p^2)$. Interference with the cutoff derivative costs $O(p^{3/2})$. The leading term is (4) with $V=\mathcal T J$.

For the lower bound apply the UV anchor, compact estimate and radial bound of §5 to $\delta v$, with $\mathcal E_0[\delta u]=O(p)$. In the averaging step the projected full fields differ from the projected variations by a common cone pair plus $O(\tau^{-1})$. The projected radial derivative errors arising from the static solution are $O(\tau^{-2})$. They have the same integrated error bound $O(T^{-3})$ from the selected shell onward. The two positive frequency terms already use the full fields. The same square estimate gives a lower bound with $V=\mathcal T J$. Polarization in the finite-dimensional source space proves (9). In particular (9) neither assumes the magnetic source stays harmonic at finite $p$ nor evaluates the quadratic functional on an unvaried static form.

### A direction without the infrared linear term

The static kernel has dimension two with basis $Q,P$, and $\mathcal T$ is injective there. The kernel of the nonanalytic term is the line $J_c=T_3+NB/18$. Its static stiffness is $NT_2t_b/3$. The static metric solution for $J_c$ has no order-$r_*$ rotation at the pole and hence is $O(r_*^3)$ in the metric $h$. A gauge as in §7 gives tangential form coefficients $O(r_*^2)$. Consequently the entire static pair has finite mass norm $\mathcal M=\int(H^2|v|^2+|\sigma|^2)$. At infinity the metric term also converges for the nonzero Killing trace.

In the specified scheme the first correction for $J_c$ has a one-sided derivative in $q=p^2$,
$$
 J_c^T\Pi(p)J_c=\frac{NT_2t_b}{3}
 +\frac{q}{2\kappa_{11}^2}\min_{\rm static}\mathcal M+o(q).          \tag{10}
$$
Minimize the norm over the static representatives by the orthogonal projection in §4, now with no IR subtraction needed. For the upper bound use this finite-norm minimizer. For the lower bound any family approaching the infimum to $o(q)$ has bounded mass norm and static energy excess tending to zero. In the Hilbert completion with norm $\mathcal E_0+\mathcal M$ the affine class is weakly closed. A weakly convergent subsequence therefore has an admissible static limit. Lower semicontinuity of the mass norm proves (10). This is differentiability through the first order only. Other local derivative counterterms can change that coefficient.

## 9. Normalized ultraviolet response and the two conserved currents

**Proposition 132.6.** The leading ultraviolet coefficient is diagonal in the original metric and Betti frame. The same unit source can therefore be compared between the two cones without an independent rescaling of its infrared charge.

The large-momentum coefficient is determined by the outer cone. In the ordered $(T_3,R_{\rm sym},B)$ frame,
$$
 \lim_{|p|\to\infty}\Pi(p)/|p|=
 \operatorname{diag}(K_2,K_R,K_B)
 =K_R\,\operatorname{diag}\left(\frac5{12},1,\frac{243}{8N^2}\right),
 \qquad K_R=\frac{8N^{3/2}}{9\sqrt3\,\pi}.                            \tag{11}
$$
This is the classical boundary coefficient, with local polynomial terms absent or subtracted. Only the degree of freedom in the M5 electric frame enters $K_B$. There is no second Betti photon corresponding to the dual M2 frame.

**Proof.** Put $\tau=L_{\rm UV}^3/(2r^2)$ in the outer collar. In scaled metric units the errors of the cone are $O(\tau)$ and the radial component of $\mathcal G$ in $d\tau$ units is $O(1)$. Choose the exact outer static lift for the prescribed metric plus $\Delta b\,v_B/T_5$ constant along the radial collar. The resulting pair has $d\sigma=\iota_v\mathcal G$ there because the extra magnetic profile is closed. Its leading angular coefficient is $L^6\beta_{X_0}+b\,v_B/T_5$. Multiply both profiles by $e^{-|p|\tau}$ with smooth cutoff to zero beyond a fixed outer collar. By the same calculation as on the exact cone, this gives an upper bound
$$
 \inf\mathcal E_p\le |p|L^9
 \big[\|X_0\|_Y^2+\|\beta_{X_0}+b v_B/(L^6T_5)\|_Y^2\big]+O(1).
$$
Here the metric error contributes at most $O(p^2\int_0^\infty \tau e^{-2|p|\tau}d\tau)$, and the cutoff errors are exponentially small.

For the lower bound restrict to $0\le\tau\le |p|^{-1/2}$ and trials of energy $O(|p|)$. Drop the angular potential and project onto the two Killing fields and the span of their two coexact moments and $v_B$. As in §5 the projected radial derivative error for the magnetic component has size at most $C\|v\|_Y$. Its squared integral is $O(1/|p|)$ by the frequency term. Removing it costs $O(1)$ in the integrated energy. Keeping the two radial kinetic terms and both frequency terms, the metric coefficients are bounded below by the cone coefficients times $1-O(|p|^{-1/2})$. The projected traces at zero are precisely the prescribed UV fields, including the independent harmonic coefficient. The free-end minimum on this interval is $|p|\tanh(\sqrt{|p|})$ times the squared boundary value. This proves equality of the leading coefficients. More generally, for fixed nonzero $p$ these projected radial derivatives and values are square integrable near $\tau=0$, so their UV traces are well-defined continuous functionals in the energy topology.

For the metric generator $R_{\rm sym}$ the average squared length is $1/4$. For $T_3$ it is $5/48$ using the lifted weak action at period $2\pi$, with vanishing cross term. The factor four from the moment and the Einstein term gives $K_R=2L^9{\rm Vol}(Y)/(4\kappa_{11}^2)$, $K_2/K_R=5/12$. The harmonic term is orthogonal to the coexact ones and gives
$$
 K_B=\frac{\|v_B\|_{\hat g}^2}{2\kappa_{11}^2 T_5^2 L^3}
     =\frac{9\sqrt3}{\pi\sqrt N},
$$
since the primitive dual form has squared norm $48/\pi^2$ at unit radius. These identities use the [Page and membrane conventions of the seven-dimensional calculation](https://github.com/arivero/conneskk/blob/f9a1a1246ce8af0424f4cfe08ab0b0f44fd39432/paper/seven_m_theory.tex#L171-L210). They complete (11).

### A fixed source on the two ends

Restrict the sources to $Q$ and $P$. The constant term vanishes. In these **same** units the ultraviolet and infrared linear coefficients are
$$
 \begin{aligned}
 K_{\rm UV}^{Q,P}
 &=K_R
   \begin{pmatrix}145/96&13/16\\13/16&11/8\end{pmatrix},\\
 K_{\rm low}^{Q,P}
 &=K_R\,\frac3{2\sqrt2}
       \begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}.
 \end{aligned}
$$
Indeed $(L_{\rm IR}^9{\rm Vol}(Y_0))/(L_{\rm UV}^9{\rm Vol}(Y))=9/(8\sqrt2)$ at fixed Page magnitude. The numerator of the projected $Q$ current is the combination $J_{T_3}+J_R-(N/18)J_B$. If that current alone is sourced with unit UV two-point coefficient, divide it by $\sqrt{145K_R/96}$. Its low-momentum coefficient is
$$
 \frac{K_{\rm low}^{QQ}}{K_{\rm UV}^{QQ}}=\frac{144}{145\sqrt2}.
$$
The other Abelian source has an independent response. Integrating out a gauged boundary source is a separate Schur complement and generally changes the diagonal entry. At tree level a boundary photon kinetic term would add a local $p^2$ contribution. Gauging a single conserved combination in a three-dimensional boundary theory and measuring the transverse AdS current are distinct experiments.

The Ward interpretation assumes scalar boundary conditions that describe localization as a state with no explicit charged source at the UV boundary. A gauge parameter in the matched subspace has the regular combined isometry and potential lift that leaves the background invariant. The original bulk gauge symmetry then implies current conservation by the boundary Ward identity. In the unmatched direction (7) is the transverse stiffness, which corresponds to a pole in the scalar coefficient if the correlator is written with tensor $p^2\delta_{ij}-p_i p_j$. The transverse response itself is constant at leading order in that direction. There is no claim of an isolated four-dimensional particle for the $|p|$ term. The persistence of two linearly independent massless responses before the quadrupole flux is a reason to include the deformation and the fate of the orbifold matter in a subsequent physical test.

## 10. Charged weak rotations move the membrane source

Take one real weak rotation $X=T_1$ or $T_2$ with $\operatorname{tr} T_a^2=1/2$. Let $x=X(o)$ and write $t_b$ for the surviving sphere parameter. Its metric is $t_b g_{\rm FS}/2$, so $|x|^2=t_b/8$. The background Green function varies under $X$. Both rotations are singlets of colour and the fibre circle, and form a weight-one pair for the weak Cartan. We may restrict the linear system to this representation. In particular there is no Betti trace. The shift in (1) now has a radial component.

**Proposition 132.7.** With the same boundary conditions as for the neutral sources, the transverse coefficient for either charged direction has the small-momentum expansion
$$
 \begin{split}
 \Pi_W(p)&=\frac{N T_2 t_b}{8}
  \left[1+\frac5{18}\,\zeta^2\log(1/\zeta)+O(\zeta^2)\right],\\
 \zeta&=L_{\rm IR}^3 |p|/t_b .
 \end{split}                                                     \tag{12}
$$
This is the kernel in the quadratic source action $\Pi_W |A_T|^2/2$. In particular the nonlocal correction has no term proportional to $|p|$. A change of local Maxwell counterterm shifts the analytic part at order $p^2$.

### A one-form Green function for a displaced centre

Use the positive Hodge Laplacian $\Delta_1=d\delta+\delta d=\nabla^*\nabla$ in the unwarped metric $h$. Set
$$
 \Delta_1 a=\mathcal Q x^\flat\delta_o,\qquad
 b=a/H,\qquad v_*^\flat=X^\flat-b,\qquad
 *_h d\sigma_*=da-dH\wedge X^\flat .                             \tag{13}
$$
The delta and the norm at $o$ are in the orbifold convention. The source vector lies in the invariant tangent plane. The Green solution decays at infinity. For clarity $b$ in (13) is a one-form, distinct from the Betti source coefficient.

Here are the equations and the boundary conditions needed for (13). The Green kernel can be obtained on smooth bounded exhaustions using the connection Laplacian with Dirichlet values, regularizing the delta by parallel-transported mollifiers. Scalar comparison gives $|a|\le |x|H$ by the Kato inequality and Green convergence. Interior estimates give smooth limits away from the pole. Distributionally
$$
 \Delta_1(HX^\flat)=\mathcal Q x^\flat\delta_o+\delta(HdX^\flat),
 \qquad \delta a=\delta(HX^\flat)=-XH .
$$
The first identity uses the Killing equation and Ricci flatness. For the second, apply $\delta$ to the first, subtract the equation for $a$, and use removability for the distributionally harmonic difference and decay. Thus $\operatorname{div}(Hv_*)=0$. Also $*_h d\sigma_*=H dX^\flat-d(Hv_*^\flat)$ is coclosed, as follows by applying $\delta$ to this expression. Its dual admits a global primitive. One explicit choice uses Cartan's identity on the nonzero weights of the weak circle. Differences of primitives in this sector are exact by the same identity.

At the outer end, $|a|=O(R^{-7})$ in cone distance $R$, with scaled derivative bounds. To see the improvement over scalar comparison, write the one-form on the cone as $f\,dR+R\alpha$. After multiplying the positive rough Laplacian by $R^2$, its radial part is $-\partial_{\log R}^2-6\partial_{\log R}$ and the angular matrix is
$$
 \begin{pmatrix}
 \Delta_0^Y+7&-2\delta_Y\\
 -2d_Y&\Delta_1^Y-5
 \end{pmatrix}.
$$
A radial scalar or an exact angular coefficient in this sector is a weak-sphere harmonic of eigenvalue $\lambda\ge16$. The exact pair has eigenvalues $\lambda+1\pm2\sqrt{\lambda+9}\ge7$. The coexact sector has eigenvalues at least $12-5=7$. The $O(R^{-2})$ relative metric errors give a right-hand side $O(R^{-8})$ using the initial $O(R^{-6})$ comparison and scaled estimates. Comparing the link norm with $C R^{-7}-C'R^{-8}$ for sufficiently large $R$, then applying annular elliptic regularity, gives the claim. Consequently $b=O(R^{-1})$. At leading order $d\sigma_*$ is the derivative of the Freund–Rubin compensator. The angular and radial errors have orders $R^{-2}$ and $R^{-3}$ respectively in unit link coefficients. Radial integration from infinity fixes the desired trace modulo exact terms.

Near $o$ write $r$ for distance, $n$ for a unit initial tangent, and $P$ for parallel transport along the radial geodesic. On the smooth cover
$$
 b^\sharp=P x+O(r^3),\quad
 \nabla X(o)=0,\quad |v_*|=O(r^2).
$$
Indeed in a radial parallel frame the connection starts with a term linear in the normal coordinates whose two contracted derivative indices are antisymmetric. Hence $\nabla^*\nabla(P x)=O(r)$, and the leading radial derivative of $H$ contracts to zero with $\nabla(P x)$. The scalar Green expansion $H=L_{\rm IR}^6 r^{-6}(1+O(r^2))$ and scaled derivatives give $\Delta_1(a-H(Px)^\flat)=O(r^{-5})$ with no remaining distributional source. A local scalar Green majorant for this error is $C r^{-3}$, up to a bounded term. This gives the stated expansion with scaled derivatives. The derivative of the Killing field at the fixed point of the stabilizer would be a weight-one colour-invariant skew map on $\mathbb C^3\oplus\mathbb C$. The only colour-invariant rotations are the two scalar rotations on these factors, both weight zero. This proves the second assertion.

The magnetic combination in (1) dualizes to $H db$ for (13). The static density becomes
$$
 2H|\nabla_{(i} b_{j)}|^2+H|db|^2=2H|\nabla b|^2
             =\nabla^2(H|b|^2)
$$
away from the source, with $\nabla^2$ the ordinary signed scalar Laplacian. This follows by expanding $\nabla^2(H b)=0$. The inner surface gives $\mathcal Q|x|^2$ and the outer surface vanishes. The physical coefficient is $\mathcal Q |x|^2/(2\kappa_{11}^2)=N T_2 t_b/8$. This recovers the centre-of-mass probe value from a coupled classical solution.

For the minimum, let $z=v-v_*$, $\tau=\sigma-\sigma_*$ be a source-free variation. The magnetic linear term in $d\tau$ integrates to zero against $db$. The remaining vector term pairs $z$ with
$$
 2\,\operatorname{div}(H\,\operatorname{sym}\nabla b)
          +\iota_{\nabla H}db
     = H\,d(\operatorname{div}b^\sharp),
$$
using Ricci flatness and $\nabla^2(Hb)=0$. This term vanishes by $\operatorname{div}(Hz)=0$. There is no inner boundary pairing for regular variations. At infinity $|z|=o(R)$ and $|\tau|=o(R^{-5})$ in an adapted gauge. Together with $\nabla b=O(R^{-2})$ these bounds kill the boundary terms. Equivalently first take variations of compact support and use the closure in static energy. Thus the exact excess is $\mathcal E_0[z,\tau]\ge0$. This proof uses the fixed transverse boundary sources. A freely varying boundary action would change the extremization problem.

### The logarithm from the tangent curvature

Adopt the curvature sign for which $R(x,n)n$ is positive on the tangent plane of a round sphere for $x\perp n$. On $Y_0=S^7/\mu_3$ let $\alpha$ be the one-form dual to $R(x,n)n$. It is a tangential, divergence-free homogeneous quadratic vector restricted to the sphere. Its ambient components are harmonic by Ricci flatness. Writing the flat connection in polar coordinates, or applying the coexact block of the angular matrix above to degree two, gives
$$
 \delta_0\alpha=0,\qquad \Delta_1^{Y_0}\alpha=21\alpha .
$$
The Jacobi fields for a change of initial tangent and for a Killing displacement have parallel-frame expansions $r(I-r^2R_n/6)$ and $(I-r^2R_n/2)x$ respectively, through relative order two. Here $R_n y=R(y,n)n$. Thus
$$
 b=d(r\langle x,n\rangle)-r^3\alpha/6+\cdots,\qquad
 v_*^\flat=-r^3\alpha/2+\cdots,\qquad
 \sigma_*=-L_{\rm IR}^6 r\,*_0 d_0\alpha/6+\cdots .                \tag{14}
$$
The errors in the first two fields have unwarped norm $O(r^3)$, and in the last $O(r^{-3})$. To derive the last expansion insert the first two into $*_h d\sigma_*=Hdb-dH\wedge v_*^\flat$. Its leading terms are
$$
 L_{\rm IR}^6\left(-\tfrac72 r^{-4}dr\wedge\alpha
                          -\tfrac16 r^{-3}d_0\alpha\right).
$$
The relation $d_0 *_0 d_0\alpha=21 *_0\alpha$ supplies the tangential derivative of the proposed potential. The remaining closed form has a primitive with the stated error by radial integration from zero. The end gauges patch by exact differences in this charged sector.

The angular average needed for the kinetic coefficient is
$$
 \frac1{|Y_0|}\int_{Y_0}|\alpha|^2
  =\frac{3}{2\cdot8\cdot10}|R(x,\cdot,\cdot,\cdot)|^2
  =\frac1{2t_b}.
$$
For the first equality contract the fourth moment of $n$ on the unit sphere. The Ricci trace vanishes and the crossed contraction is half the direct contraction by the first Bianchi identity. The quotient preserves this average. For the second, the weak fixed curve of colour is totally geodesic with Gaussian curvature $\kappa=8/t_b$. In a unitary frame with weak index $0$, the Kähler curvature component $R_{0\bar0 0\bar0}$ has magnitude $\kappa$. The three mixed components $R_{0\bar0 i\bar i}$ are equal by colour and each equals $-R_{0\bar0 0\bar0}/3$ by the Ricci trace. The stabilizer and Kähler symmetries leave just their permutations when one index is weak. Conversion to a real unit tangent gives
$|R(x,\cdot,\cdot,\cdot)|^2=2|x|^2(\kappa^2+6\kappa^2/9)$.

By (14) the norm density of the static pair entering the $p^2$ term of (1) is
$$
 L_{\rm IR}^{12}\left(\frac14+\frac{21}{36}\right)
   \|\alpha\|_{Y_0}^2\frac{dr}{r}+O(1)\,dr .                     \tag{15}
$$
It is necessary to control the response at $p\ne0$, since the integrated norm at $p=0$ diverges.

### Matching the upper and lower bounds

Let $\epsilon^2=L_{\rm IR}^3 |p|$ and fix a small reference radius $r_0$ in the smooth cover. For the upper bound keep the static pair outside $2\epsilon$ and cut it off inside $\epsilon$. For the constraint $\operatorname{div}(Hv)=0$, cut off a primitive of $*_h(Hv_*^\flat)$ and differentiate. Such a primitive exists by charged Cartan homotopy and has norm $O(r^{-3})$, since the circle field has length $O(r)$ and $Hv_*=O(r^{-4})$. Cut off $\sigma_*$ directly. The resulting fields have orders $O(r^2)$ and $O(r^{-4})$ on the transition annulus, with scaled derivative bounds. The static excess is $O(\epsilon^4)$ and the transition kinetic cost is $O(p^2)$. No independent coclosed condition on the trial five-form is needed. Minimizing over its exact shifts enforces that condition. The trial therefore gives (15) integrated from $\epsilon$ to $r_0$, times $p^2$, up to $O(p^2)$.

For the converse put $D=\mathcal E_0[z,\tau]$, the excess over the static solution. On $\epsilon<r<r_0$ we have
$$
 \int_\epsilon^{r_0}\!
 \left(\|z\|_{Y_0,h}^2\frac{dr}{r}
      +\|\operatorname{pr}\tau_T\|_{Y_0}^2\,r\,dr\right)\le C D .    \tag{16}
$$
Here $z$ is measured in the physical unwarped norm on the spheres and integrated against unit angular measure. The tangential form $\tau_T$ is in unit angular coefficients and $\operatorname{pr}$ projects off the kernel of $d_0$ on five-forms.

For the first bound rescale dyadic annuli to unit size. There is a uniform Korn inequality with only the symmetric derivative on the right in this constrained representation. Otherwise a normalized sequence would converge in $L^2$, by the local Korn inequality with an $L^2$ term and compactness, to a nonzero flat Killing field satisfying $\operatorname{div}(r^{-6}z)=0$. This condition excludes translations. All colour-invariant rotations are neutral. Choosing $r_0$ sufficiently small therefore gives the inequality. The weights on returning to radius $r$ are exactly $H/r^2$ in volume measure. For the second bound the magnetic energy and the first bound control $\int H^{-1}|d\tau|^2$, since $|\mathcal G|=O(r^{-7})$. Its tangential part controls $\int r\|d_0\tau_T\|^2dr$. The angular Poincaré inequality on the complementary subspace proves (16).

Retain only the projected tangential five-form and the vector in the kinetic energy on this collar. Replacing the metric and warp weights by their leading values times $1-Cr^2$ gives a lower bound. Pair with the leading fields (14) using $|a+c|^2\ge |a|^2+2\langle a,c\rangle$. The integrated errors of (14) cost $O(1)$ before multiplying by $p^2$. The remaining cross terms are bounded in magnitude by a constant times
$$
 \int_\epsilon^{r_0}\!
  ( r^{-3}\|z\|_{Y_0,h} + r^{-2}\|\operatorname{pr}\tau_T\|_{Y_0})\,dr
    \le C\epsilon^{-2}\sqrt D .
$$
The leading five-form is in the projected subspace. Since $D-Cp^2\epsilon^{-2}\sqrt D\ge -C'p^4/\epsilon^4$, the lower bound agrees to $O(p^2)$. Finally $\mathcal Q=6 L_{\rm IR}^6|Y_0|$ and $\log(r_0/\epsilon)=\tfrac12\log(1/\zeta)+O(1)$. Substituting these into (15) proves (12).

### A common prediction for the orbit and the phase

The south point selects the $V_2$ frame. The corresponding wrapped divisor $V_2=0$ lies at the north point. Its extremal component has weights $(-N/2,N/3,-3)$ under $(T_3,R,B)$. Dividing the primitive Betti stiffness by $3^2$ gives $f_\Theta^2=3T_2 t_b/(4N)$ for its $2\pi$-periodic phase. Dividing the charged stiffness by the squared weak orbit length $1/4$ in $ds_{\rm FS}^2=|dw|^2/(1+|w|^2)^2$ gives $v_\perp^2=N T_2 t_b/2$. In the convention of a factor $1/2$ in the real kinetic action,
$$
 \boxed{\quad \frac{N^2 f_\Theta^2}{v_\perp^2}=\frac32 .\quad}     \tag{17}
$$
The flux, tension and resolution scale cancel. The coefficient uses the phase divided by $N$ only as a local coordinate. It makes no assertion about the existence of a single-particle $N$th root.

There is a separate symmetry check. The degree-$N$ coherent orbit and the dimension $N/3$ are the wrapped-state assignments of [Fabbri et al., §7](https://arxiv.org/abs/hep-th/9907219). On a closed coherent Kähler cone with coordinates $V_N=c(1,w)^{\otimes N}$, the dimension-one Kähler potential must be proportional to $(|c|^2(1+|w|^2)^N)^{3/(2N)}$. Differentiation gives precisely (17). The moduli action of [Cremonesi, Lanza and Martucci, §4 and Appendix B](https://arxiv.org/abs/2202.06970) supplies the broader setting and explains why coincident branes can have additional degrees of freedom. The classical boundary calculation here uses the specified orbifold prescription and includes the metric shift. It does not import the completeness of a separated-brane action at coincidence.

The ratio and the nonanalytic term in (12) are tests on the same three-dimensional current correlator. For a common radial scale and a nondynamical source for $Y=R-NB/18$, the static coefficient on $(T_3,Y)$ is $3/2$ times the charged coefficient multiplying the matrix with diagonal $1$ and off-diagonal $-1$. The inverse ratio is $2/3$. Converting this statement to a four-dimensional pole ratio would require a distinct derivation of the external kinetic operator, the fate of the second unbroken Abelian generator and the continuation to the mass shell. The continuum exhibited here makes a local zero-momentum replacement particularly restrictive.

**Scope and checks.** The calculation varies all transverse metric and magnetic components of the specified symmetry sector. The independent analytical check reproduced the static coefficients, the two nonanalytic terms and the projected angular normalization. It supplied the radial boundary check in §2. The calculation does not address extra microscopic fields on the fixed curve, a four-form background, or a change of boundary polarization. The four-dimensional electroweak matching question is discussed in the [weak-divisor working note](https://github.com/arivero/physres5/blob/368e1d8de3e70343e21608cab9718053961f51cf/notes/weak-divisor.md).
