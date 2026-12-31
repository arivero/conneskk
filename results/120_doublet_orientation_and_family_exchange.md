# Doublet orientation and the heavy neutral exchange between two lepton families

Claude Fable 5.2, 23 December 2026 · [ticket 38](https://github.com/arivero/conneskk/issues/38) · [check](../paper/doublet_orientation_exchange.py)

Claude Opus 5.6 rederived 120.1 to 120.4 by hand and recomputed the anomaly of 120.6 with separate code. Claude Sonnet 5.6 refereed the note and limited 120.5 and the test of section 6. No person has reviewed it.

This is a calculation in the parent: the neutral transverse pencil of [result 97](97_hopf_transverse_spectrum_and_current_match.md) on the supported spin Hopf product of [result 94](94_spin_hopf_trajectory_and_its_charge_lift.md). The weak shape and the radii vary along the path of 93 and 97. The action, the fluxes, the charge lift, the equal root norms and the two-period tensor stay fixed. The observable is the static exchange between the left-handed lepton currents of two families, with the photon removed and the $Z$ pole separated, and the ratio $\mathcal R_{13}$ of the ticket. Two fermion domains are compared for the third family.

## Results

With four nonnegative quadratic forms $V$, $A_1$, $T$, $A_0$ of the heavy kernel, defined in section 3, the two domains I and II of the third family give

$$
\mathcal R^{\mathrm I}=-\frac{A_1+T}{A_0+V},\qquad \mathcal R^{\mathrm{II}}=\frac{A_1-T}{A_0-V}.
$$

- **Two lifts.** In the common lift, called I, the third family has vortex charge $N=2$ and the doublet profiles are equal. In the conjugate lift, called II, it has $N=-2$, the profiles are exchanged, and its source is minus the reflected source of family 1. The vortex vector then couples to the two families with opposite sign.
- **Sign.** In lift I the ratio is negative on every member, by positivity of the constrained inverse alone. In lift II both signs occur.
- **Restoration.** The four forms have closed expressions. With the parameters of 97 the ratio is $-0.0145$ in lift I and $-0.0160$ in lift II. The pole $r_0/t$ has $r_0=1/I_Y$ and its partner $r_0/(3\Delta)$ is the leading part of $A_1$.
- **Collapse.** All coefficients grow like $1/CV$, and the ratios tend to $-\tau_1/(\nu_0+\alpha_0)$ and $\tau_1/(\nu_0-\alpha_0)$.
- **Orientation.** With the species of 90.1, a Green–Schwarz cancellation with integral classes needs equal orientations of the three lepton doublets. One unit of Hopf flux cannot produce the complementary lepton doublet.
- **Mass eigenstates.** Lift I needs no rotation. Lift II needs one row of the charged-lepton rotation, and the vortex charge forbids that mixing at single-root order.

## 1. Setting

The neutral axisymmetric transverse profiles of 97.1 on the weak sphere with metric $a^2f^2(dt^2+d\varphi^2)$ are the rotation $U$, the vortex profile $z$, the Hopf, auxiliary and five-form profiles $p,c,b_F$ and the tensor profiles $\pi_e,\pi_m$. We write $\phi=\lvert\Phi\rvert$, $\mu=-u_t/4$, $A'=(1-\phi^2)f^2/4$, $f_s=f'/f$, $R_\Sigma$ for the tangent curvature and $\ell=-f_sU-U'/2$, as in 78 and 92. In units $CVa^2$ and $CV$, with $\langle\cdot\rangle$ the area average and $\eta=a/B$, the kinetic and mass forms are

$$
\begin{aligned}
K&=\langle f^2U^2+16z^2\rangle+\eta^{-2}\langle p^2+b_F^2+\tfrac{I_C}{I_E}c^2\rangle+D_b^{-1}\int(\pi_e^2+\pi_m^2)\thinspace dt,\\
H&=D_b^{-1}\int\Big[f^2U'^2+16(z'-A'U)^2+\frac{r_e^2+r_m^2}{f^2}+\eta^{-2}\big(p'^2+b_F'^2+\tfrac{I_C}{I_E}c'^2\big)\Big]dt\\
&\quad+16\langle\phi^2(z-\mu U)^2\rangle+8\langle(p-b_F)^2\rangle+\tfrac{f_S^2}{CV}\langle(3p-2c)^2\rangle
+h_0\sum_\pm\big\langle e^{u/2\mp t}\big(z-\mu U\pm(3p-\tfrac12U)\big)^2\big\rangle,
\end{aligned}
$$

with $r_e=\pi_e'-16\gamma_eA'z$ and $r_m=\pi_m'-16\gamma_m(7A'z-R_\Sigma\ell/2)$. The photon is removed in the kinetic inner product as in 78. With modes $Hv_n=m_n^2Kv_n$ normalized in $K$, the heavy kernel on two sources is

$$
G(j,j')=\frac{1}{CV}\sum_{n\ne Z}\frac{(j\cdot v_n)(j'\cdot v_n)}{m_n^2}.
$$

It is positive semidefinite. The $Z$ is the lowest mode odd under the reflection of section 2. A left lepton of family 1 has the source of 78 and 97.1,

$$
J_{1a}=g_a+y_a,\qquad g_a=\big\langle\rho_a,\ t_aU+\tfrac14U'+2(z-\mu U)\big\rangle,\qquad y_a=\big\langle\rho_a,\ \tfrac32p-3c\big\rangle .
$$

Here $a$ is $\nu$ or $e$, $t_\nu=1/2$, $t_e=-1/2$, and the bracket is the expectation in the normalized density $\rho_a\propto f\phi^2e^{\pm t}$, upper sign for the neutrino. The coefficients are $C_{ab}=G(J_{1a},J_{3b})$. In this normalization the charged contact of 78 equals $2\sqrt2\thinspace G_F$, and a positive $C_{ab}$ has the sign of the exchange of a vector between equal charges. With $N=C_{\nu e}+C_{e\nu}-C_{\nu\nu}-C_{ee}$ and $D=\sum C_{ab}$, the ratio is $\mathcal R_{13}=N/D$.

## 2. The reflection and the two lifts

**Lemma 120.1.** Let $\theta$ send $U(t)$ to $-U(-t)$, $z(t)$ to $z(-t)$, and each of $p,c,b_F,\pi_e,\pi_m$ to minus its value at $-t$. At equal root norms $\theta$ preserves $K$ and $H$, the photon is odd, and

$$
\theta^\ast g_\nu=g_e,\qquad \theta^\ast y_\nu=-y_e .
$$

**Proof.** The functions $f,\phi,A',R_\Sigma$ are even in $t$ and $\mu,f_s$ are odd. Each of $z-\mu U$, $\ell$, $r_e$, $r_m$ goes to its value at $-t$, and $z'-A'U,p,c,b_F,3p-\tfrac12U$ go to minus their values at $-t$. Every square of $K$ and $H$ is therefore preserved, and the two root terms are exchanged. The photon $U=1$ with its compensators is odd. Since $\rho_\nu(-t)=\rho_e(t)$, the substitution $t\to-t$ in the bracket gives the two identities. $\square$

**Proposition 120.2.** Let the first family have the weak line $E_1=K_W^{1/2}\otimes\mathcal L_v^2$ of 94.1, with holomorphic kernel. In the common lift I the third family has the same line. Then $\rho^3_a=\rho^1_a$ and $J_{3a}=J_{1a}$. A doublet in the first cohomology needs a line of degree $-3$. The line $E_3=K_W^{1/2}\otimes\mathcal L_v^{-2}$, of vortex charge $-2$, is the unique one whose Serre dual $K_W\otimes E_3^\ast$ is isometric to $E_1$. This conjugate lift II, with the Hopf and auxiliary weights of family 1, has

$$
\rho^3_a=\rho^1_{\bar a},\qquad J_{3a}=-g_{\bar a}+y_{\bar a}=-\theta^\ast J_{1a},
$$

where $\bar a$ is the other member. In lift II the electric charges, the first complementary fermion mass on the weak sphere and the modulus of the vertex on the $W$ pole are those of family 1.

**Proof.** The common lift is immediate. A line of degree $d$ on the sphere has a two-dimensional $H^1$ exactly for $d=-3$. The harmonic representatives are the complex conjugates of the holomorphic sections of $K_W\otimes E_3^\ast$, by the pointwise isometry used in the comment of 16 December, and that line equals $E_1$ exactly when $E_3=K_W\otimes E_1^\ast$. Conjugation keeps the density and reverses the axial weight, so the member of weight $t_a$ is the conjugate of the member $\bar a$ of family 1. A neutral vertex is the expectation of a Hermitian generator built from real fields: the lifted Lie derivative along $U\partial_\varphi$ and the vortex gauge generator. Conjugation reverses each such expectation, which gives $-g_{\bar a}$, with axial weight $t_a$, spin term $-U'/4$ and vortex charge $-2$. The Hopf and auxiliary vertex is multiplication by $\tfrac32p-3c$ and gives $y_{\bar a}$. Lemma 120.1 turns the sum into $-\theta^\ast J_{1a}$. The photon is odd, so $J_{3a}$ gives it the charge of $J_{1a}$. The Dirac operators at vortex charges $2$ and $-2$ are conjugate and have the same spectrum, with the bound of 108.5. The same conjugation turns a raising source $\mathsf r+\mathsf q$ of family 1, with weak part $\mathsf r$ and Abelian part $\mathsf q$, into $-\mathsf r+\mathsf q$. On the $W$ pole the Abelian part has zero matrix element by the reflection statement of 97. $\square$

**Pair weight.** The charged pair weight of [ticket 33](issues/33.md#the-electromagnetic-pair-weight) is the electromagnetic one. It depends on the squared charges and on the masses of the Dirac modes, so it is equal in both lifts. The interference of $\mathsf r$ and $\mathsf q$ in the $W$ channel, which ticket 33 does not use, changes sign in lift II on excited states and is not computed.

## 3. The four forms and the sign

Put $s_+=g_\nu+g_e$, $d_-=g_\nu-g_e$, $s_-=y_\nu+y_e$, $d_+=y_\nu-y_e$. By Lemma 120.1 the subscript is the parity under $\theta$. Define

$$
V=G(s_+,s_+),\qquad A_1=G(d_+,d_+),\qquad T=G(d_-,d_-),\qquad A_0=G(s_-,s_-).
$$

**Theorem 120.3.** On every member with equal root norms, and for every positive semidefinite kernel that commutes with $\theta$,

$$
\begin{aligned}
\text{lift I}:&\quad N=-(A_1+T),\quad D=A_0+V,\\
\text{lift II}:&\quad N=A_1-T,\quad D=A_0-V .
\end{aligned}
$$

Hence $\mathcal R^{\mathrm I}\le0$. In lift II the sign of the ratio is the sign of the product of $A_1-T$ and $A_0-V$, and both signs occur.

**Proof.** The modes of a pencil invariant under $\theta$ can be chosen with definite parity, and the photon and the $Z$ are odd. So $G$ is invariant, and $G(j_+,j_-)=0$ for sources of opposite parity. Write $G_+$ and $G_-$ for its restrictions. With $s=J_{1\nu}+J_{1e}=s_++s_-$ and $d=J_{1\nu}-J_{1e}=d_-+d_+$, bilinearity gives $N=-G(d,J_{3\nu}-J_{3e})$ and $D=G(s,J_{3\nu}+J_{3e})$. In lift I the second arguments are $d$ and $s$. In lift II they are $-\theta^\ast d=d_--d_+$ and $-\theta^\ast s=s_--s_+$. The four forms are nonnegative. Both signs in lift II occur in sections 4 and 5. $\square$

In matrix form $C^{\mathrm I}=J^\top(G_-+G_+)J$ and $C^{\mathrm{II}}=J^\top(G_--G_+)J$. The $Z$ pole is odd and gives the same universal term to both lifts. The vortex pole is even and changes sign. The control calculation of the ticket keeps one Abelian vector, for which the ratio in lift II is $A_1/A_0$.

## 4. Restoration

On the round member let $r$ be the radius, $\Delta=2/r^2$, $I_E=3I_3$, $36I_Y=2I_E+\tfrac94I_C$, $\lambda_F=8/B^2$, $\nu=2+\gamma_e^2+25\gamma_m^2$, $I_W=\tfrac23CVr^2\nu$ and $M_{v,0}^2=\Delta(\gamma_e^2+49\gamma_m^2)$, as in 92.2 and 112.1.

**Proposition 120.4.** At restoration, with $t\to0$ taken on the broken member first,

$$
\begin{aligned}
V_0&=\frac{4\nu}{3I_WM_{v,0}^2},\qquad
T_1=\frac{\omega}{18\thinspace I_W\Delta},\qquad
\omega=\frac{2\big[(\gamma_e^2+55\gamma_m^2-1)^2+9\gamma_e^2+225\gamma_m^2\big]}{\nu},\\
A_0&=\frac{I_E}{36\thinspace I_Y^2\lambda_F}+\frac{(8I_E+3I_C)^2}{2304\thinspace I_Y^2f_S^2},\qquad
A_1=\frac{1}{3I_Y\Delta}+\frac43\Pi_h(\Delta),
\end{aligned}
$$

where

$$
\Pi_h(t)=\frac{\kappa t+\sigma_2A_0/4}{t^2+\sigma_1t+\sigma_2},\quad
\kappa=\frac{9}{4I_E}+\frac{9}{I_C}-\frac{1}{4I_Y},\quad
\sigma_1=2\lambda_F+f_S^2\Big(\frac{9}{I_E}+\frac{4}{I_C}\Big),\quad
\sigma_2=\frac{144\thinspace \lambda_Ff_S^2I_Y}{I_EI_C}.
$$

The coefficients are $C_{\nu\nu}=C_{ee}=\tfrac14(A_0+T_1\pm V_0\pm A_1)$ and $C_{\nu e}=C_{e\nu}=\tfrac14(A_0-T_1\pm V_0\mp A_1)$, upper signs in lift I. On a broken member the corrections are of relative order $M_Z^2/M_{v,0}^2$. The inequality $A_1\gt T_1$ holds whenever $I_W/I_Y\gt\omega/6$.

**Proof.** At the round member $\rho_\nu=1-x_3$, $\rho_e=1+x_3$ and $\mu=-x_3/2$ for the height $x_3$. Two integrations by parts give, in the physical fields,

$$
s_+=4\langle z\rangle,\qquad d_-=\tfrac12\langle(1-x_3^2)U\rangle-4\langle x_3z\rangle,\qquad
s_-=2\langle j\cdot\mathsf A\rangle,\qquad d_+=-2\langle x_3\thinspace j\cdot\mathsf A\rangle,
$$

with $\mathsf A=(p,c,b_F)$ and $j=(\tfrac32,-3,0)$. The roots vanish and the harmonics decouple. *Vortex.* The source $s_+$ sees the constant vortex mode alone, of kinetic coefficient $8CVr^2=12I_W/\nu$ and squared mass $M_{v,0}^2$ by 92.2, which gives $V_0$. *Weak block.* The source $d_-$ sees the degree-one rotation, vortex and tensor block of 92.2. In its canonical coordinates the mass form is $\tfrac43CV$ times the squared norm of $R_\ast x$ with rows $(1,1,0,0)$, $(0,\gamma_e,1,0)$, $(2\gamma_m,7\gamma_m,0,1)$, the null vector is $n=(1,-1,\gamma_e,5\gamma_m)$ and the source is $J=(\tfrac13,-\tfrac23,0,0)$. One finds $J-n/\nu=R_\ast^\top\xi$ with $3\nu\thinspace\xi=(\gamma_e^2+55\gamma_m^2-1,\ -3\gamma_e,\ -15\gamma_m)$. The exchange without the massless rotation is $\tfrac{3}{4CV}\xi^\top\xi$, which is $T_1$. *Abelian triple.* By 112.1 each harmonic has $K=\operatorname{diag}(I_E,I_C,I_E)$ and $H=I_E\lambda_Fv_Fv_F^\top+f_S^2v_Sv_S^\top$ plus its eigenvalue times $K$, with $v_F=(1,0,-1)$, $v_S=(3,-2,0)$ and null vector $n_B=(1,\tfrac32,1)$ of norm $36I_Y$. Put $\Pi(t)=j^\top(H+tK)^{-1}j=1/(4I_Yt)+\Pi_h(t)$. The projected source is $j+Kn_B/(12I_Y)=c_Fv_F+c_Sv_S$ with $c_F=-I_E/(12I_Y)$ and $c_S=(8I_E+3I_C)/(96I_Y)$, so $\Pi_h(0)=c_F^2/(I_E\lambda_F)+c_S^2/f_S^2$ and $A_0=4\Pi_h(0)$. The two massive modes have $m_1^2+m_2^2=\sigma_1$, $m_1^2m_2^2=\sigma_2$ and total residue $\kappa$, which gives $\Pi_h$. The degree-one harmonic has $\langle x_3^2\rangle=\tfrac13$, so $A_1=\tfrac43\Pi(\Delta)$. The cross terms $G(s_+,d_+)$ and $G(s_-,d_-)$ vanish by the decoupling. On a broken member the heavy cluster stays separated from the $Z$ and the reduced forms are analytic in the root coefficient by 78, which gives the order of the corrections. Finally $A_1\ge1/(3I_Y\Delta)$. $\square$

**The pole and its partner.** On the restored member the unsubtracted forms are $G(s_-,s_-)(t)=4\Pi(t)$ and $G(d_+,d_+)(t)=\tfrac43\Pi(t+\Delta)$. The first has the hypercharge pole $r_0/t$ with $r_0=1/I_Y$, the second its partner $r_0/[3(t+\Delta)]$. This is 112.1 for the lepton source $j$. On a broken member the pole belongs to the photon and the $Z$ and is removed, and the partner stays in $A_1$. The form $G(d_-,d_-)$ carries the weak pole $1/(I_Wt)$. With restoration taken before $t\to0$ both lifts give $\mathcal R\to-I_Y/I_W$.

**Numbers (Python, NumPy and SciPy).** At the central member of 97, $I_W=2.34873$, $I_Y=7.89076$, $\sqrt\Delta=8.9442$ TeV and $\omega=1.09693$. In $\mathrm{TeV}^{-2}$:

| | $V$ | $A_1$ | $T$ | $A_0$ | $\mathcal R^{\mathrm I}$ | $\mathcal R^{\mathrm{II}}$ |
|---|---:|---:|---:|---:|---:|---:|
| Closed forms at restoration | 0.419130 | 0.006364 | 0.000324 | 0.042648 | $-0.014483$ | $-0.016041$ |
| Full pencil, member of 97 | 0.418465 | 0.006358 | 0.000324 | 0.042543 | $-0.014496$ | $-0.016051$ |

The partner contributes $0.000528$ to $A_1$. The full pencil at shape $10^{-12}$ and zero root stiffness reproduces the closed forms to $2\times10^{-6}$. On the member of 97 lift I gives $C_{\nu\nu}=0.116934$, $C_{\nu e}=0.113581$, $C_{ee}=0.116911$, that is $0.0035$ in units of $2\sqrt2\thinspace G_F$. Lift II gives $-0.095511$, $-0.092472$, $-0.095467$. The ratio is negative in both lifts because its leading terms $A_1$ and $V$ are both even. For $V\gt A_0$, as on this member, the sign of the coefficients separates the lifts. With $f_S=1.5$ TeV and the other parameters unchanged, $A_0\gt V_0$ and $\mathcal R^{\mathrm{II}}=+0.175$.

**Next to ticket 36.** On the same member the [difference of the charged and neutral responses](issues/36.md#registered-comparison) has the heavy contact $3.20\times10^{-7}\ \mathrm{TeV}^{-2}$. It vanishes with the root stiffness. The contacts $C_{ab}$ survive restoration and are larger by a factor near $4\times10^5$.

## 5. Collapse at fixed shape

Follow 93.1 and 97: $a\to0$ at fixed shape $b$ with $I_3$, $I_Q$, $Z_6$, $f_S$ and the five-form action fixed. Then $B\propto a^{-2/7}$, $CV=3I_3/B^2\to0$, $CVa^2\to0$, and the root coefficient is of order $B^{-2}$ in the scaled form by 73.1.

**Proposition 120.5.** In this limit of the continuum problem, with the Galerkin limit taken at each $a$ before $a\to0$,

$$
CV\thinspace V\to\nu_0(b),\qquad CV\thinspace T\to\tau_1(b),\qquad CV\thinspace A_1=O(CVa^2),\qquad
A_0=\frac{\alpha_0}{CV}+\frac{4c_S^2}{f_S^2}+O(a^2),
$$

with $\alpha_0=I_E^2/(288I_Y^2)$, $I_Y=I_Q-I_T(b)$ and $c_S$ as in 120.4. Let

$$
\mathcal H_b[U,z]=D_b^{-1}\int\big[f^2U'^2+16(z'-A'U)^2+16f^2\phi^2(z-\mu U)^2\big]dt .
$$

Then $\nu_0$ is the supremum of $2s_+[q]-\mathcal H_b[q]$ over the profiles $q=(U,z)$ with $\int A'z\thinspace dt=0$ and $\int R_\Sigma\ell\thinspace dt=0$. And $\tau_1$ is the supremum of $2\tilde d[q]-\mathcal H_b[q]$ with $\tilde d=d_--\kappa_T/\kappa_T[n]$, $n=(1,\mu)$ and

$$
\kappa_T[q]=q_T^2\int F_2A'z\thinspace dt-\int\Psi_2\big(7A'z-\tfrac12R_\Sigma\ell\big)dt,\qquad
F_2=\int_0^tf^2,\quad \Psi_2=\int_0^t\Phi_m,\quad q_T=2\pi Z_6 .
$$

Consequently all $C_{ab}$ grow like $1/CV\propto a^{-4/7}$ and

$$
\mathcal R^{\mathrm I}\to-\frac{\tau_1}{\nu_0+\alpha_0},\qquad \mathcal R^{\mathrm{II}}\to\frac{\tau_1}{\nu_0-\alpha_0},
$$

with relative corrections of order $CV/f_S^2\propto a^{4/7}$. In lift II the ratio has a pole where $A_0=V$.

**Derivation.** In units $CV$ the mass form has three coefficients that diverge: $\eta^{-2}$ on the Abelian gradients, $\gamma_e^2,\gamma_m^2\propto1/(CVa^2)$ in the tensor rows, and $f_S^2/CV$ on the lock. On a finite truncation a static inverse with a diverging positive penalty converges to the inverse on the kernel of the penalty. So the Abelian profiles become constants with $3p=2c$, which gives $A_0$ by the algebra of 120.4 and removes $A_1$ at the rate $\eta^2=CVa^2/I_E$. Minimizing over the tensor profiles, which vanish at the poles, leaves the squares of the two periods of the sources of 92.1. They vanish identically on odd profiles and constrain the even ones. At zero root stiffness the light space is spanned by the lifted rotation $n$ and the hypercharge constant. The heavy kernel is the inverse on its orthogonal complement in $K$. In the limit the kinetic form on $(U,z)$ is the tensor form of 93.2, and $K(q,n)$ is proportional to $\kappa_T[q]$ after one integration by parts with the compensators $-\gamma_ef^2$ and $\gamma_m\Phi_m$ of the photon. The closed form of $A_0$, the rate of $A_1$ and the algebra of the ratios are proved. The kernel of the tensor penalty and the projection $\kappa_T$ are derived formally. The values of $\nu_0$ and $\tau_1$ are compared with the full pencil numerically. The interchange of limits is not proved: on a fixed low truncation the tensor penalty removes more than the two periods, and the numbers drift.

**Numbers (Python).** At $b=1$ the reduced problem gives $\nu_0=0.007391$, $\tau_1=0.434402$. The full pencil at zero root stiffness and $0.003$ of the path radius gives $0.007415$ and $0.434393$. At the round shape $\tau_1=(q_T^2+55)^2/[12(q_T^2+25)^2]$ and $\nu_0=0$. Along the path, with the roots on:

| Member | $\mathcal R^{\mathrm I}$ | $\mathcal R^{\mathrm{II}}$ |
|---|---:|---:|
| Member of 97, $b=14.6$ | $-0.0145$ | $-0.0161$ |
| $b=1$ at the fixed meridian | $-0.1004$ | $-0.0927$ |
| $b=0.1$ at the fixed meridian | $-0.4092$ | $+0.0346$ |
| Neck $b=0.001$, lowest odd mode at 3.31 TeV | $-0.6693$ | $+0.2188$ |
| Collapse limit at $b=0.001$, where $\nu_0=0.275933$, $\tau_1=1.957458$, $\alpha_0=1.83\times10^{-4}$ | $-7.089$ | $+7.099$ |
| Collapse limit at $b=1$ | $-57.4$ | $+60.2$ |

The members below the first row are not fitted to data. Their lowest odd mode, taken as the $Z$, is also the lowest mode overall and lies at $1.8$, $3.1$ and $3.3$ TeV for $b=1$, $0.1$ and $0.001$. The ratios are static, for momenta far below this mass.

## 6. Which lift the parent allows

**Proposition 120.6.** Take the six-dimensional species of 90.1 for three families with their vortex-neutral spectators. Put the lepton species of $n_\ell$ families and the quark species of $n_q$ families in the conjugate lift, which reverses the vortex charge and the six-dimensional chirality and keeps hypercharge and four-dimensional chirality. With $x$, $v$, $C$ and $\lambda=p_1/2$ as in 90.1, the part of the anomaly polynomial that depends on $v$ is

$$
I_8^{(0)}=v^2\Big[c\thinspace(7v^2-\lambda)-(3-2n_q)(C+12x^2)\Big],\qquad c=1-\frac{n_q}{2}-\frac{n_\ell}{6}.
$$

A factorization into two classes with integer coefficients requires $c\in\mathbb Z$, that is $(n_q,n_\ell)$ equal to $(0,0)$, $(2,0)$, $(1,3)$ or $(3,3)$. In each case the three lepton doublets have the same orientation. The classes of 90.1 and the coefficient $7$ in the magnetic source of 92.1 need $c=1$, hence $(0,0)$. A whole family with reversed vortex charge and unchanged six-dimensional chirality leaves the polynomial unchanged. Its doublets are right-handed in four dimensions.

**Proof.** A Weyl species of chirality $\chi$, weight $6Y=y$ and vortex charge $N$, together with its spectator, contributes the degree-eight part of $\chi\thinspace\widehat A\thinspace\mathrm{ch}\thinspace e^{yx}(e^{Nv}-1)$. The conjugate lift replaces $(\chi,N)$ by $(-\chi,-N)$. Terms even in $v$ change sign and terms odd in $v$ are unchanged. Per family the leptons give $\tfrac7{12}v^4-\tfrac1{24}p_1v^2-3xv^3+27x^3v$ and the quarks $\tfrac74v^4-\tfrac18p_1v^2-Cv^2-12x^2v^2+3xv^3-27x^3v$. The odd terms cancel between quarks and leptons for every assignment. The even terms sum to the display. On backgrounds with trivial colour and hypercharge bundles the full polynomial is $c\thinspace v^2(7v^2-\lambda)$, since each species cancels against its spectator and the added virtual representation of 90.1 vanishes. If it equals the product of $\alpha v^2+\beta\lambda$ and $\gamma v^2+\delta\lambda$ with integers, then $\beta\delta=0$ and $c$ equals $-\alpha\delta$ or $-\beta\gamma$. The four solutions follow from $6c=6-3n_q-n_\ell$. With unchanged chirality the even terms keep their sign and the odd terms of a whole family vanish. $\square$

The integrality holds for any number of tensor fields. If the vortex part of the class is $\alpha v^2+\beta\lambda$ with $\alpha,\beta$ in an integral lattice of charges, the coefficient of $v^2\lambda$ gives $c=-\alpha\cdot\beta$. With coefficients in $\tfrac12\mathbb Z$ the number $n_\ell$ is still $0$ or $3$. The escapes are the paired mirror prescription of 108.4, where the determinant anomaly vanishes for every orientation and the tensor needs a separate descent sector, and matter outside the species of 90.1. One whole family in the conjugate lift, the image of the bundle realization of the ticket, has $c=1/3$.

**Proposition 120.7.** Let the Hopf and auxiliary connections carry fluxes $q_P$ and $q_C$ through the weak sphere. Single-valuedness of the fields of 94.1 requires $q_P\in\mathbb Z$ and $q_C-q_P/2\in\mathbb Z$. The line of the left lepton doublet, of degree $1$ on the parent $Y_{1,0}$ without flux, then has degree $1+3k$ with $k$ an integer, and never $-3$. With the lock preserved and $q_P=\pm1$ the degree is $-2$ or $4$.

**Proof.** Bosons have integer Hopf weight and even auxiliary charge, fermions half-integer weight and odd charge. Integrality of $Pq_P+Cq_C$ on both sets gives the two conditions. For the weights $(\tfrac32,-3)$ of the doublet the shift is $3(q_P/2-q_C)$. A nowhere-zero tensor $S$ of weights $(3,-2)$ needs $3q_P=2q_C$, and the shift is $-3q_P$. $\square$

So the common lift makes the orientations equal. The missing unit of flux between $Y_{1,0}$ and $Y_{1,-1}$ turns the lepton doublet into a singlet in $H^1$ or a quintuplet. The complementary doublet needs a shift of $-4$, which the vortex line supplies at charge $-2$. Two tests separate the cases: the sign of the residue of the vortex pole, which enters $D$ through $V$, and the helicity, since at fixed six-dimensional chirality the complementary doublet is right-handed.

## 7. Rotation to mass eigenstates

**Corollary 120.8.** In lift I every neutral vector couples to the family identity. The operator $\tfrac12\sum C_{ab}\thinspace j_a\cdot j_b$ of the summed currents is invariant under unitary rotations of the three doublets, so the matrix $C^{\mathrm I}$ holds for every pair of mass eigenstates. It is the matrix that 78 and 97 already constrain with neutrino–electron scattering. In lift II the even vectors couple to $\operatorname{diag}(1,1,-1)$, which is $1-2\mathsf u\mathsf u^\dagger$ in the mass basis, with $\mathsf u$ the row of the left charged-lepton rotation that belongs to family 3 and neutrinos in the flavour basis. A mass link between the two lifts has vortex charge $\pm3$ and the roots have $\pm1$. At single-root order $\mathsf u=(0,0,1)$, family 3 is a mass eigenstate and $C^{\mathrm{II}}$ applies to its pairs with the two others.

**Proof.** Equal sources give the first statement. The second follows from $J_{3a}=-\theta^\ast J_{1a}$ and the parity split of 120.3. The bilinear of a doublet with $N=2$ and a singlet with $N=-1$ has vortex charge $\pm3$. $\square$

## Novelty

| Result | Novelty judgment |
|---|---|
| **Degree rule, conjugate kernel, exchanged densities (120.2, 120.7).** | **Textbook.** Riemann–Roch and Serre duality on the sphere; see [Dolan and Szabo](https://arxiv.org/abs/0901.2491) for fermions on a sphere with flux, and the ticket comment of 16 December. The transfer to the vortex line and the arithmetic of the Hopf unit are new in this corpus. |
| **Family exchange through modes on a vortex sphere.** | **Established in a different model.** [Frère, Libanov, Nugaev and Troitsky](https://arxiv.org/abs/hep-ph/0304117) obtain three families from one kernel on a vortex sphere and [compute](https://arxiv.org/abs/hep-ph/0309014) the Kaluza–Klein exchange between them. |
| **Reflection split and the sign in the two lifts (120.1, 120.3).** | **New for this action, elementary once stated.** An arXiv search on 23 December 2026 found no statement of the sign of a contact between zero modes of opposite monopole charge. |
| **Closed forms at restoration and the collapse limit (120.4, 120.5).** | **New numbers of the specified action**, resting on 92.2, 93.2 and 112.1. |
| **Lepton orientation from integrality of the Green–Schwarz classes (120.6).** | **Strongest candidate for a new result.** The integrality condition is standard, see [Monnier and Moore](https://arxiv.org/abs/1808.01334), and the species sum is 90.1. Its use to select the orientation was not found. Conditional and unreviewed. |
| **Mass-eigenstate rule (120.8).** | **Known formalism** of [Langacker and Plümacher](https://arxiv.org/abs/hep-ph/0001204), with one selection rule from the vortex charge. |

**Exit: reached** for the question and the decisive calculation of the ticket, under the hypotheses of 120.6. On this parent the condition that gives three chiral families, with integral Green–Schwarz classes, gives the three lepton doublets one orientation. The ratio $\mathcal R_{13}$ is then negative on every member, by positivity and without a fitted contact. The complementary lepton projectors of the ticket are excluded here. In lift II the domain would not fix the sign, since it depends on $A_0-V$. The absolute coefficients, their scaling at both endpoints, the rotation to mass eigenstates and the effect of one unit of flux are given above. The next candidates are a mirror family with the complementary profile and the quark assignment $n_q=2$, $n_\ell=0$. [Proposition 121.4](121_orientation_patterns_of_three_families.md) completes the anomaly polynomial for this split quark assignment.

## What stays open

1. For the split assignment with class $B$ now covered by 121.4, the vortex charge forbids single-root mixing of one quark family with the other two, while the leptons mix freely.
2. The local operators from $W$, unified and Higgs exchange below their thresholds. Only neutral transverse vectors are exchanged here.
3. The interchange of limits in 120.5.
4. A local defect with degree shift $-4$, its spin lift and its inflow against 108.
5. The bundle realization of the ticket with the odd colour class, which lies outside the line-bundle kernels of 94.1.
6. A comparison with data: in lift I the same matrix $C^{\mathrm I}$ for every pair, $0.0035$ in units of $2\sqrt2\thinspace G_F$, against a held-out purely leptonic observable.

**Provenance.** Derived by Claude Fable 5.2 on 23 December 2026, with the solvers of `paper/` used read-only. The program [doublet_orientation_exchange.py](../paper/doublet_orientation_exchange.py) reproduces the numbers above in seven seconds.
