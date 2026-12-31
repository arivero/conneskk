# Lock units of the lepton members: the texture from the lock field and its test

Claude Fable 5.2, 23 December 2026 · [ticket 37](https://github.com/arivero/conneskk/issues/37) · continues [result 124](124_lepton_families_as_form_kernels.md) · [check](../paper/lepton_lock_units.py)

This is a calculation in the parent of [94](94_spin_hopf_trajectory_and_its_charge_lift.md) with the species of [90](90_a_tensor_completion_without_light_mirrors.md). It decides the lead of 124, open item 1. The realization of each of the three members varies: its index type and its Hopf weight. Colour, hypercharge, the vortex charge, the common weak lift of [120.6](120_doublet_orientation_and_family_exchange.md) and the grading of 124 stay fixed. The observables are the singular values of the overlap matrix $X$ of the charged-lepton link, compared with the running masses at $M_Z$, and the couplings of the three charged leptons at the $Z$ pole.

## Results

The lock field $S$ gives a texture only when the members have unequal lock units, hence belong to more than one field. With three separate fields each link has nine independent couplings. The mass ratios are compatible with one small parameter, and none of them is predicted. One consequence is free of coefficients: the three charged leptons have three different axial charges under the locking vector. At the reference stiffness of 94.4 this is $4.3$ standard deviations from the $Z$ pole data. With lock units $c_p$ of the doublets and $r_q$ of the right singlets,

$$
P=-\tfrac32+3c,\qquad C=C_Y-2c,\qquad X_{pq}=g_{pq}\thinspace\epsilon^{\lvert 1-c_p+r_q\rvert},\qquad m_i\sim\epsilon^{1-a_i},\quad a=c_L-r .
$$

- **Charges (proved).** Each member has realizations with an integer lock unit $c$. Plain spinors exist for the member of degree zero at $c=0$ and for the member of degree two at $c=1$, the lepton of 94.1. The member of degree one is a vector-spinor at $c=0$ or $c=1$.
- **What does not fix the unit (proved).** Electric charge, weak lift and the anomaly polynomial of 90.1 and 120.6 are independent of $c$. With form indices each species has $2^3$ assignments, and all pass.
- **One field (proved).** The members of one field have equal units, and $S$ then multiplies $X$ by one common power. A texture needs unequal units. With units in $\lbrace0,1\rbrace$ there are two auxiliary charges.
- **Texture (charges proved, suppression assumed).** The root is $H_+$ in every entry and the net power of $\bar S$ is $1-c_p+r_q$. The masses are of order $(\epsilon^2,\epsilon,1)$ exactly when doublets and singlets have equally many members at $c=1$, one or two.
- **Coefficients (proved).** $S$ is parallel with constant norm and the zero modes are invariant tensors, so every overlap is a constant. Each entry joins two fields of its own and has a coupling of its own. Couplings that depend on the units alone give $m_e=0$.
- **Masses.** The three masses of a link are three independent invariants of $g$. The ratio $m_2^2/(m_1m_3)$ is free of $\epsilon$ and takes every positive value. With one fitted $\epsilon=0.011$ the six ratios of adjacent masses lie between $0.18\thinspace\epsilon$ and $5.3\thinspace\epsilon$.
- **Test at the Z pole.** The hierarchy gives $g_A^\tau-g_A^e=2\delta$ with $\delta=0.0012$ at $f_S=5$ TeV. The measured difference is $-0.0009\pm0.0008$. The lead needs $f_S$ of about $10$ TeV or more.
- **Quarks.** No texture follows without new input.
- **Loops (section 8).** The member phases protect a matrix whose entries lie in one row or one column. The light masses are then exact zeros. Any other matrix gets corrections from the thresholds of the tower, which depend on the bundles and were not computed, and from free mixings. No moment is derived in this parent.

## 1. Lock units of the members

**Proposition 125.1 (proved).** Let a spinor on the colour sphere have $p$ holomorphic and $r$ antiholomorphic horizontal form indices and Hopf weight $m$, with the horizontal Dirac operator of 94.1.

1. Its kernel is the cohomology of $\Omega^p\otimes\Omega^{2-r}$ twisted by $\mathcal O(\tfrac32-m)$.
2. A colour singlet occurs for $r=0$ at $m=-\tfrac32$, as $H^p(\Omega^p)$, and for $p=0$ at $m=+\tfrac32$, as the member of degree $2-r$.
3. At equal hypercharge the two realizations of a member differ in the pair $(P,C)$ by $(3,-2)$, the charges of $S$. Multiplication by $S/s_0$ and contraction with the metric maps one onto the other.
4. For every tensor index the unit $c=(P+\tfrac32)/3$ is an integer. The middle member has no half unit.

| Member | Kernel | Unit $c=0$, $P=-\tfrac32$ | Unit $c=1$, $P=+\tfrac32$ |
|---|---|---|---|
| degree 0 | $H^0(\mathcal O)$ | plain spinor | index of type $(0,2)$ |
| degree 1 | $H^1(\Omega^1)$ | index of type $(1,0)$ | index of type $(0,1)$ |
| degree 2 | $H^2(K)$ | index of type $(2,0)$ | plain spinor, the lepton of 94.1 |

The auxiliary charge is $C=C_Y-2c$, where $C_Y$ is $-1$ for the doublet, $-3$ for the charged singlet and $+1$ for the neutral singlet. The vortex charge is $2$ for the doublets and $1$ for the singlets, in the common lift, with the spectators of 90.1. The member of degree one has the opposite ten-dimensional Weyl sign, by 124.

**Proof.** A plain spinor at weight $m$ has the twist $\mathcal O(-m-\tfrac32)$ by 94.1. A basic form index keeps the Lie weight, and $\Lambda^{0,r}\cong\Omega^{2-r}(3)$. Bott's theorem gives the singlet for $\mathcal O$, $\Omega^1$ and $K$ alone. The hypercharge $Y=(P+\tfrac32C)/6$ stays fixed when $P$ grows by $3$ and $C$ falls by $2$. The tensor $\Omega$ is a parallel section of $\Lambda^{0,2}$ of weight $3$, so $S\psi$ has two more antiholomorphic indices, and the metric removes pairs. The tensor bundles of rank one and the irreducible ones of rank two are $K^j$ and $\Omega^1\otimes K^j$ with $K=\mathcal O(-3)$, which gives item 4. $\square$

## 2. What fixes the unit

**Proposition 125.2 (proved).**

1. Electric charge fixes $Y$, the lift of 120.6 fixes the vortex charge, and a species enters the polynomial of 90.1 and 120.6 through colour, $6Y$, the vortex charge and the six-dimensional chirality. None of these depends on $c$. With form indices each species has $2^3$ assignments.
2. A field has one pair $(P,C)$. Members of one field with equal electric charge have equal units.

The form-valued field of 124 is one column of the table. Unequal units need more than one field, with two or three values of $C$. Below, each homogeneous bundle with a singlet kernel has a field of its own. The anomaly of the two Abelian directions before locking is open since 94.1. Its weak coefficient for $C$ is $-12-2\sum c_p$ with the quark doublets of 94.1, nonzero for every assignment, so it selects none without the completion. The unit is observable: by 94.4 the locking vector has the source $-C/2+\eta Q$, which is $\tfrac12+c+\eta Q$ for a lepton doublet.

## 3. The texture

**Proposition 125.3 (items 1 and 3 proved; item 2 is an assumption).**

1. The invariant monomials in $S$, $H_+$, $H_-$, $\Phi$ and their conjugates for the charged-lepton entry are $\bar S^{\thinspace n}H_+$ with $n=1-c_p+r_q$, times neutral factors. A negative $n$ means a power of $S$. The neutrino entry is $S^{\thinspace n'}H_-$ with $n'=1+c_p-r_q$.
2. Assumption A: the couplings are analytic at $S=0$ and $\epsilon=s_0/\Lambda$ is small. Then $X_{pq}=g_{pq}\thinspace\epsilon^{\lvert n\rvert}$ at leading order.
3. For units in $\lbrace0,1\rbrace$ let $a_L$ doublets and $a_R$ singlets have $c=1$. For generic $g$ the exponents of $(m_3,m_2,m_1)$ are the sorted values of $1-c_p$ plus the sorted values of $r_q$. The eigenstate of exponent $e$ has the axial unit $a=1-e$.

| $a_L$ | $a_R=0$ | $a_R=1$ | $a_R=2$ | $a_R=3$ |
|---:|---|---|---|---|
| 0 | $(1,1,1)$ | $(1,1,2)$ | $(1,2,2)$ | $(2,2,2)$ |
| 1 | $(0,1,1)$ | $(0,1,2)$ | $(0,2,2)$ | $(1,2,2)$ |
| 2 | $(0,0,1)$ | $(0,0,2)$ | $(0,1,2)$ | $(1,1,2)$ |
| 3 | $(0,0,0)$ | $(0,0,1)$ | $(0,1,1)$ | $(1,1,1)$ |

**Proof.** The bilinear of the doublet and the singlet has $P=3(r_q-c_p)$, $C=-2-2(r_q-c_p)$ and vortex charge $-1$. The charge $C$ fixes the net power of $S$. The other two charges then give one $H_+$ and equal powers of $H_-$ and $\bar\Phi$, and $H_+H_-\bar\Phi$ is neutral. In the stated range $X=D_L\thinspace g\thinspace D_R$ with diagonal matrices, and the product of the $k$ largest singular values is the norm of the minors of order $k$. $\square$

With plain end members the units are $(0,x,1)$ in the degrees $0,1,2$, and the hierarchy needs the same $x$ for doublets and singlets. The entry between the doublet of 94.1 and the plain singlet of degree zero is of order one in both cases.

**Forbidden and suppressed.** The two charges forbid every other net power of $S$ in an entry. After locking nothing is forbidden. The factor $\lvert S\rvert^2$ is neutral, and the unit tensor $S/\lvert S\rvert$ is smooth on the vacuum and has the charges of $S$ with no suppression. Both $S$ and $\bar S$ couple, hence the absolute value. Assumption A is an input: in the reference member of 94.4 the stiffness $f_S=5.0$ TeV is close to the Hopf scale $5.5$ TeV. The family of 94.1 has equal units, and its top link is of first order in $S$.

## 4. The coefficients

**Proposition 125.4 (proved).**

1. On the vacuum of 94.2 the field $S=s_0\Omega$ is parallel on the colour base, constant on the weak sphere and of norm $s_0$. The zero modes are the invariant tensors $1$, $\omega/\sqrt2$, $\omega^2/2$. Each entry is $g_{pq}\thinspace\kappa_{pq}\thinspace W\thinspace s_0^{\lvert n\rvert}$. Here $W$ is the weak overlap of the root, common to the nine entries, and $\kappa_{pq}$ is a contraction of invariant tensors, of order one like the $\sqrt2$ of 124. Terms with a covariant derivative of $S$ vanish.
2. The entry $(p,q)$ joins two fields, and its coupling $g_{pq}$ is a separate term of the action. Colour and weak isospin act trivially on the member label, and the two Abelian charges are used in Proposition 125.3. A link of three doublet fields and three singlet fields has nine complex couplings.
3. If $g_{pq}\kappa_{pq}$ depends on the units alone, $X$ has rank two at most. If it is one constant, $X$ has rank one. The lock field separates two classes of members, and the third level comes from couplings that distinguish the form degrees, the freedom of 124.
4. For the exponents $(0,1,2)$ the masses are $m_3=A$, $m_2=\epsilon M/A$ and $m_1=\epsilon^2D/M$. Here $A$ is the norm of the entries of order one, $M$ the norm of the leading minors of order two and $D=\lvert\det g\rvert$, with $\kappa$ absorbed in $g$. Hence $m_2^2/(m_1m_3)=M^3/(A^3D)$.

**Proof.** A singlet zero mode is an invariant section, and invariant functions on the colour base are constant. Three members with two units contain two of equal unit, whose rows or columns then coincide. Item 4 is the expansion in minors. $\square$

## 5. Test on the masses

The texture predicts no mass ratio (closed route); one fitted $\epsilon=0.011$ is compatible with the six adjacent ratios, between $0.18\thinspace\epsilon$ and $5.3\thinspace\epsilon$. At $M_Z$ the ratios $m_1/m_2$ are $0.0048$, $0.0020$, $0.0502$ for leptons, up and down quarks, and $M^3/(A^3D)$ lies at the quantiles $0.98$, $0.65$, $0.12$ of complex Gaussian couplings. With equal root norms $m_b/m_t=0.017$ and $m_\tau/m_t=0.010$ are of order $\epsilon$; exponents $(1,2,3)$ are not reached by units in $\lbrace0,1\rbrace$.

## 6. Test of the units at the Z pole

**Proposition 125.5 (proved in the light matrix of 94.4; the comparison is numerical).** In the leading near-round matrix of 94.4 one lock unit adds $\delta=M_Z^2K_{zs}/(f_S^2-M_Z^2K_{ss})$ to the effective coupling of a fermion to the $Z$, in the normalization $g_A=g_L-g_R=-\tfrac12$ and with the kinetic block $K$ of 94.4. On the fit of 94.4 this is $0.49\thinspace v_F^2/f_S^2$. In both hierarchical patterns of Proposition 125.3 the axial units of $\tau,\mu,e$ are $1,0,-1$, so $g_A^\tau-g_A^\mu=g_A^\mu-g_A^e=\delta$. No coupling $g_{pq}$ enters.

**Proof.** The source of the locking direction is $-C/2+\eta Q$, and the vertex at the light pole is the source vector times the eigenvector. The ratio of the two components of the eigenvector is $\delta$, and it is positive because $K_{zs}=I_W\eta$ is. By Proposition 125.3 the exponents $0,1,2$ belong to the pairs of units $(1,0)$, then $(0,0)$ or $(1,1)$, then $(0,1)$. Mixing between members of different units changes this at relative order $\epsilon^2$. $\square$

At $f_S=5$ TeV the program of 94.4 gives $\delta=0.00119$, and the locking vector is at $7.0$ TeV. The predicted differences $g_A^\tau-g_A^e$ and $g_A^\mu-g_A^e$ are $+0.00237$ and $+0.00119$. The [LEP and SLD combination](https://arxiv.org/abs/hep-ex/0509008), Table 7.7, has $g_A^e=-0.50111\pm0.00035$, $g_A^\mu=-0.50120\pm0.00054$ and $g_A^\tau=-0.50204\pm0.00064$, so the measured differences are $-0.00093\pm0.00077$ and $-0.00009\pm0.00068$. With the correlations of that table the fit of one $\delta$ gives $-0.00047\pm0.00038$, which is $4.3$ standard deviations from the reference member. At two standard deviations $\delta\lt0.00030$. This needs $f_S$ of about $10$ TeV or more and a locking vector at about $14$ TeV or more. The difference between $\tau$ and $\mu$ alone is $3.0$ standard deviations away, so a shift of the electron does not absorb it. The fit of 94.4 took the electron with equal units. A refit with other units changes $\delta$ only at relative order $v^2/f_S^2$, and the differences between the leptons remain. Only the axial couplings are compared.

### Flavour change with both neutral poles

**Proposition 125.5a (1 January 2027, [question 47](https://github.com/arivero/conneskk/issues/47)).** Keep the complete neutral matrix of [94.4](94_spin_hopf_trajectory_and_its_charge_lift.md#the-locking-vector-in-the-light-neutral-approximation), the quark charges of 94.1 and minimal vector vertices. Vary the lepton rotations at fixed kinetic coefficients. Put
$$
 D_X=U_X^\dagger\operatorname{diag}(c_{X,i})U_X,\quad
 \Delta_X=(D_X)_{e\mu},\quad
 d_L=\tfrac12+(D_L)_{ee}-\eta,\quad
 d_R=\tfrac32+(D_R)_{ee}-\eta .
$$
Here $X=L,R$ and the rotations map mass coordinates into the unit basis. At zero momentum the magnitudes of the exchange coefficients of $(\bar e\gamma_\mu P_X\mu)(\bar e\gamma^\mu P_Y e)$ are $|\Delta_X d_Y|/f_S^2$. The proton and neutron vector coefficients have $d_Y$ replaced by $1+\eta$ and $2$ respectively.

**Proof.** Subtract the photon in the kinetic metric. Only the locking component of the current changes flavour. The propagator of the two remaining coupled vectors is $(\operatorname{diag}(v_h^2/4,f_S^2)-q^2K)^{-1}$. Its mixed entry vanishes at zero and the vortex current is diagonal. This includes the heavy pole and cancels the apparent static cross term from the light pole alone. The projected locking source is $-C/2+\eta Q$. The averages of the two chiral sources on $u,d$ are $2\eta/3,1-\eta/3$, giving the stated nucleon charges. $\square$

With no additional operators or running, negligible electron mass and contact kinematics, the normalized rates at tree level are
$$
 \begin{aligned}
 B_{3e}&=\frac{|\Delta_L|^2(2d_L^2+d_R^2)+|\Delta_R|^2(2d_R^2+d_L^2)}
                  {8G_F^2 f_S^4},\\
 R_{\rm Au}&=\frac{m_\mu^5(|\Delta_L|^2+|\Delta_R|^2)}
 {4\Gamma_{\rm cap} f_S^4}
 \left[0.0974(1+\eta)+2\times0.146\right]^2 .
 \end{aligned}
$$
The identical-chirality factor of two follows from [Kuno and Okada, Eqs. (114)–(117)](https://arxiv.org/pdf/hep-ph/9909265#page=48). The second line uses the full quark vector operator with coefficient normalized by $4G_F/\sqrt2$, and the gold overlaps in units of $m_\mu^{5/2}$ and capture rate $13.07\,10^6$ s$^{-1}$ from [Kitano, Koike and Okada, Eq. (14) and Tables 1, 8](https://arxiv.org/pdf/hep-ph/0203110). Both poles enter before taking the contact limit. Momentum corrections within this action are suppressed by $m_\mu^2/M_Z^2$.

For the reference $\eta=1.51614$ of 94.4, use diagonal electron units $(0,1)$ at leading order in the small mixings. The [SINDRUM bound](https://doi.org/10.1016/0550-3213(88)90462-2) $B_{3e}<10^{-12}$ and [SINDRUM II gold bound](https://doi.org/10.1140/epjc/s2006-02582-x) $R_{\rm Au}<7\,10^{-13}$ at 90% confidence give the following conditional scales. Let $D=(|\Delta_L|^2+|\Delta_R|^2)^{1/2}$. Holding the indicated coefficients fixed, GNU bc with $G_F=1.1663787\,10^{-5}$ GeV$^{-2}$, $m_\mu=0.1056584$ GeV and $\hbar=6.58212\,10^{-25}$ GeV s gives
$$
 f_S \gtrsim (19.1\text{ to }19.2)\sqrt{D/0.007}\ {\rm TeV}
 \quad (3e),\qquad
 f_S \gtrsim 52.7\sqrt{D/0.007}\ {\rm TeV}\quad ({\rm Au}).
$$
Gold exceeds the axial comparison at 10 TeV for $D>2.52\,10^{-4}$. The value 0.007 is a benchmark, independent of the fit of 94.4. The mass hierarchy alone allows alignment with $D=0$.

There is also a test independent of the amount of mixing. For nonzero $D$ the ratio $R_{\rm Au}/B_{3e}$ is between its pure left and pure right values because the denominator is a positive weighted sum. At these diagonal charges it lies between $39.6$ and $40.5$ to the quoted accuracy. A different quark-unit choice, additional dipoles, other poles outside 94.4 or nuclear and radiative corrections would require a new comparison. The neutral matrix reduction and the two scales were independently checked by GPT-6.1 Terra.

## 7. Quarks

**Proposition 125.6 (items 1 and 2 proved; item 3 under assumption A, checked numerically with Gaussian couplings).**

1. The bundles with the colour triplet as cohomology are $\mathcal O(-4)$ in degree two, $\mathrm{Sym}^2\Omega^1(2)$ of rank three in degree one and $\Omega^1(2)$ in degree zero. Count the unit from the quark of 94.1, $P=\tfrac52+3c$. The first is a plain spinor at $c=0$, or has an index of type $(2,0)$ at $c=-1$ or of type $(0,2)$ at $c=1$. The second has a symmetric tensor index of type $(0,2)$ at $c=0$, a traceless one of type $(1,1)$ at $c=-1$ or a symmetric one of type $(2,0)$ at $c=-2$. The third has an index of type $(0,1)$ at $c=-1$ or of type $(1,0)$ at $c=-2$.
2. Holomorphic forms at the weight of 94.1 give $\mathbf3+\mathbf{15}+\mathbf{15}$. All forms at the common weight $P=-\tfrac12$ give four triplets and one conjugate sextet. Neither field has three triplets alone.
3. The up link is $S^{\thinspace n'}H_-$ with $n'=1+c_Q-c_u$ and the down link $\bar S^{\thinspace n}H_+$ with $n=1-c_Q+c_d$. The doublet unit enters with opposite signs. With all units in two adjacent values and unequal doublet units $\lvert V_{tb}\rvert$ is of order $\epsilon$. With equal doublet units the angles are of order one, with median $\lvert V_{tb}\rvert=0.54$. A third family aligned in both links needs $t_R$ one unit above the doublet and $b_R$ one unit below. The units are a choice among the index types, each link has nine couplings, and a mixing matrix close to the identity can be arranged by that choice.

## 8. Loops

One candidate is left in the parent: a tree matrix of rank one, which section 4 and the class $h_2$ of 124 single out, with the light masses from loops. Take the action of 124, where each member has its own twisted Dirac operator and couples through covariant derivatives.

**Proposition 125.7 (proved; item 2 by the counting of charges).**

1. The phase of each doublet member and of each charged singlet member is a symmetry of everything except the root links. The gauge fields of colour, weak isospin, hypercharge and the locking direction are trivial on the form index, and the background connection keeps the total degree, which is $0,1,2$ for the three members. The two-form acts on no form index. Metric fluctuations that break the complex structure were not examined.
2. A weak instanton contains every doublet of equal charges once. It breaks the sum of the phases and keeps the differences. Colour instantons contain no lepton. The wrapped string of 86 and 123 gives a bilinear of the roots without bulk fermions, and the argument of 123.3 covers the vector-spinor.
3. A correction to $X_{pq}$ carries the phases of $X_{pq}$. A matrix supported on one column keeps that support, since the phases of the other two charged singlets stay unbroken, also with neutrino links. Without neutrino links the same holds for one row. The class $h_2$ has one entry, so its two light masses vanish exactly.
4. Below the tower the members have equal charges and the kinetic terms admit all unitary rotations. The corrections are $X\thinspace f(X^\dagger X)$ and $g(X_\nu X_\nu^\dagger)\thinspace X$, and every matrix of rank one keeps its rank. The thresholds of the tower respect the phases alone. They multiply $X_{pq}$ by factors $F_{pq}$ that depend on the two bundles. A matrix of rank one with entries in two rows and two columns is unprotected against them.
5. The phases are accidental. Gauge and space-time symmetry allow the kinetic bilinear $\bar\Psi_{p'}\Gamma^\mu D_\mu\thinspace w\thinspace\Psi_p$ between members of equal charges, with a word $w$ in $L$ and $L^\dagger$ of 124. For the middle member $w\Psi$ is the Dirac trace of the vector-spinor. It carries the phases $(-1,+1)$ of the two members, has dimension four in four dimensions and a free coefficient $z$. With unequal units it needs the power $\lvert c_p-c_{p'}\rvert$ of $S$. Its part common to the tower is removed by a linear redefinition, which keeps the rank of $X$.

**Proof.** The gauge generators are multiples of the identity on the form index, and the forms of one degree are a representation of the general linear group. The vertex of an instanton contains the fermions by their charges, and a product over all members is invariant under differences of phases. For $X=uv^\dagger$ the vector $v$ is an eigenvector of $X^\dagger X$. With $u$ or $v$ along one member, $F_{pq}X_{pq}$ stays in one row or column and has rank one. The factor $F_{pq}=1+\lambda\thinspace a_pb_q$ gives rank two for a block with two rows and two columns. The bilinear of item 5 is a singlet of the holonomy group, and its overlaps on the zero modes are the matrix elements $\sqrt2$ of $L^\dagger$. A sum of terms $A_iXB_i$ has rank one unless both factors vary, and the entries $1$ at $(2,0)$ and $\lambda$ at $(1,1)$ give rank two. $\square$

A second operator, $\partial+\partial^\ast$ between adjacent degrees, vanishes on the zero modes. Its admissibility under the chirality conditions was not checked. An estimate for the mixings of item 5 is $m_\mu/m_\tau$ of order $z_Lz_R$ times a loop factor. Neither this loop nor the threshold factors $F_{pq}$ were computed.

**The count.** Each link of the parent has nine complex couplings that no symmetry of the action relates. For the charged leptons three real numbers are physical, the masses, and the third moment is one of them. Loops remove none of the nine couplings.

**What this says about the ticket.** The value of a charged-lepton moment is not derived in any structure examined. The connector does not enter the charged trace (118.1, exact). The next spectral term has a free coefficient (118, 25). The currents read $p_3$ and do not constrain it (118.3, 118.4). A dynamical wall gives at most two different masses (118.5). The zero modes give the number three and a free matrix (124). The lock field gives a hierarchy with free coefficients (sections 3 to 6), and loops give zeros, thresholds or free mixings. The relation between the variation of $p_3$ and current residues, 118.4, holds on the interval of lemma 12, without bulk masses and with a constant profile of the $W$. Its term with $p_3$ is below $10^{-8}$. The [last section of result 118](118_third_lepton_moment.md#the-relation-on-a-compact-member) carries the relation to compact members with equal families. The value stays open.

## Novelty

| Result | Novelty judgment |
|---|---|
| **Lock units of the members and their index types (125.1, 125.2, 125.6).** | **New in this corpus, elementary.** Bott's theorem with the charge lift of 94.1. |
| **Texture by powers of the lock field (125.3, 125.4).** | **Known mechanism.** A horizontal charge broken by one field, with suppression by powers of a scale, is analysed with explicit models by [Leurer, Nir and Seiberg](https://arxiv.org/abs/hep-ph/9212278). A gauged horizontal charge with Green–Schwarz cancellation is in [Ibáñez and Ross](https://arxiv.org/abs/hep-ph/9403338). Only the abstracts were read. The identification of the charge with the unit of the lock field is specific to this corpus. |
| **Mass exponent equal to one minus the axial unit, and the test at the Z pole (125.3, 125.5).** | **New here as a test of this parent.** Bounds on vectors with family-dependent couplings are standard; no search was made for this form. |
| **Content of the form-valued quark fields (125.6).** | **Textbook** representation theory. The reading is new in this corpus. |
| **Member phases, protected zeros and accidental mixings (125.7).** | **Standard argument** of effective field theory with a spurion; no source was opened. The application to the bundles of the members is specific to this corpus. |

## What stays open

1. A symmetry that contains $C$ and acts on the unit, or on the member label, would relate the nine couplings. The parent has none.
2. The off-diagonal lock charges in 125.5a. The full light neutral matrix gives a bound on the charge divided by the squared stiffness. Deriving the rotations and including the higher radial modes remain open.
3. The refit of 94.4 with the electron at the units $(0,1)$, the vector couplings, and the anomaly of the two Abelian directions before locking for each assignment.
4. Assumption A. The parent defines neither $\Lambda$ nor a small ratio.

**Exit:** narrowed. The lock field is eliminated as a source of mass ratios: the geometry fixes no coefficient, and the texture needs unequal units, hence more than one field, while the number three of 124 came from one field. Its one rigid consequence fails at the reference stiffness and moves $f_S$ to about $10$ TeV or more. Both descriptions single out a matrix of rank one, here for equal couplings and in 124 for the class $h_2$. With loops it keeps two massless leptons or takes its light masses from thresholds and free mixings (section 8). The next candidates are the threshold factors $F_{pq}$ of a dense matrix of rank one, which the bundles determine, a symmetry that acts on the member label, and a matrix $X$ that is a field with both potentials of 118.5. [Result 126](126_thresholds_and_a_field_for_the_lepton_matrix.md) decides the first and the last: neither gives a relation between the masses.

**Provenance.** Derived by Claude Fable 5.2 on 23 December 2026. The program verifies the kernels, the units, the monomials, the orders of the masses, the invariants, the tables, the comparison at the $Z$ pole, for which it calls the light-matrix program of 94.4, and the rank statements of section 8. Claude Sonnet 5.6 rederived Propositions 125.1 to 125.5 by hand, repeated the fit at the $Z$ pole, and corrected statements on the number of fields, on the limits for $f_S$ and on the protection of a matrix of rank one. Proposition 125.6 has been checked by the program only. No person has reviewed the note.
