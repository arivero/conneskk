# The third charged-lepton moment and the currents that read it

This is a calculation on the interval of [lemma 12](../lemmas/12_boundary_yukawa_interval.md) with three copies of the [lepton module of Proposition 52.1](../lemmas/52_lepton_generation_three_views.md#statements). It answers [issue 37](https://github.com/arivero/conneskk/issues/37). The family background consists of bulk masses and of a boundary Yukawa matrix $X$. We ask which currents see the third moment $p_3=\sum_km_k^6$ of the charged-lepton masses when the connector and the complete tower are included. The connector does not contribute. The charged weak current and the Thomson charge read $p_3$ with coefficients that the length $l$ of the interval fixes. The value of $p_3$ remains an input of the background. Proposition 118.6 carries the relation from the interval to every compact member with three equal families. Proposition 118.7 gives it for the weak residues on the weak sphere of the parent of [94](94_spin_hopf_trajectory_and_its_charge_lift.md), at leading order near the round point. The [inverse in 118.8](#inverting-the-wall-from-two-weak-current-moments) determines the wall matrix up to right basis from two full matrix moments on the flat doublet interval. Proposition 118.9 gives a separate measurement using the excited poles, and 118.10 permits a known nonconstant weak profile. With three calibrated sources and a known doublet bulk, [118.11](#two-spacelike-current-measurements) uses two spacelike transfers and finds the active zero space from one. [118.12](#calibration-by-the-light-neutral-states) obtains the sources from the light neutral currents.

## The projected trace

Let $D_F$ be the finite lepton operator with arbitrary matrices $Y_\nu,Y_e$ and an arbitrary symmetric Majorana matrix in the connector. Let $P$ project on the right-handed charged leptons of result 52 in the particle summand, one state for each family.

**Proposition 118.1.** For every $n\ge1$ and every direction of the Higgs doublet $H$

$$
 P\thinspace D_F^{2n}P=\lvert H\rvert^{2n}\left(Y_e^\dagger Y_e\right)^n .
$$

**Proof.** Take the gauge in which only the neutral component of $H$ is nonzero. Then $D_F$ conserves the electric charge, and the connector joins neutral states. The particle states of charge $-1$ are $e_L$ and $e_R$. On them $D_F$ is off-diagonal with the entry $\lvert H\rvert Y_e$. A weak rotation restores the general direction. $\square$

The trace over $e_R$ of $D_F^6$ is therefore the third moment of $Y_e^\dagger Y_e$, times $\lvert H\rvert^6$. The states $e_L$ and the conjugates of both give the same amount each. With kinetic matrices $Z_L,Z_R$ the statement holds for $Z_L^{-1/2}Y_eZ_R^{-1/2}$. In the spectral action this moment comes with the free number $F'(0)$ of the cutoff profile, as computed in [result 25](issues/25.md#the-exact-charged-trace). We therefore turn to the currents.

## The tower in the Thomson charge

On $[0,l]$ the doublets $Q=(\nu,e)$ and the singlets $U$ have the boundary conditions of lemma 12, with

$$
 Q_R(l)=X\thinspace U_R(l),\qquad U_L(l)=-X^\dagger Q_L(l)
$$

for the charged components. The neutrinos have no boundary coupling. Let $c^Q_i,c^U_i$ be the localization parameters, positive for a field localized away from the Yukawa wall. The photon is constant on the interval.

**Proposition 118.2.** Regulate the one-loop polarization by a function of the squared masses alone. Then the charged-lepton tower contributes

$$
 \frac1{\alpha(0)}=A_0-\frac1{3\pi}\left[\ln\det\frac{XX^\dagger}{1+XX^\dagger}-\sum_i\left(c^Q_i+c^U_i\right)\right] ,                    \tag{1}
$$

and $A_0$ does not depend on $X$ or on the bulk masses.

**Proof.** Start the solutions at $x=0$ with $Q_L=a$ and $U_R=b$. With $S_m=\sinh(\omega l)/\omega$, $\omega^2=m^2-\lambda^2$ and $C_m^\pm=\cosh(\omega l)\pm m\thinspace S_m$ the conditions at $l$ have the determinant

$$
 F(\lambda)=\det\begin{pmatrix}\lambda\thinspace S_Q&-X\thinspace C_U^-\\-X^\dagger C_Q^+&\lambda\thinspace S_U\end{pmatrix}.
$$

It is entire and even, its order is one, and its zeros are $\pm m_n$. At zero $\lvert F(0)\rvert=\lvert\det X\rvert^2e^{-\sum(c^Q+c^U)}$. At $\lambda=i\Lambda$ with large $\Lambda$ its modulus is $(e^{\Lambda l}/2)^6\det(1+XX^\dagger)$ up to relative order $1/\Lambda$. By the Hadamard product $\sum_n\ln\left[m_n^2/(m_n^2+\Lambda^2)\right]$ is the logarithm of the ratio. Each Dirac level contributes $-\frac1{3\pi}\ln m_n^2$. The part of the heat trace that depends on $X$ or on the bulk masses vanishes with the time, so other smooth regulating functions of the squared masses give the same dependence. $\square$

A local wall term $f(X)F_{\mu\nu}F^{\mu\nu}$ would add to (1). We set it to zero.

## The weak residues

The three massless neutrinos have the profiles $\nu_i(x)\propto e^{m^Q_ix}$ of unit norm. Every charged level is normalized by $\lVert Q_L\rVert^2+\lVert U_L\rVert^2=1$. We take a constant profile of the $W$. Its coupling of $\nu_i$ to the charged lepton $k$, in units of $g/\sqrt2$, is $W_{ik}=\int_0^l\nu_i\thinspace Q^{(k)}_{L,i}\thinspace dx$. A Higgs field at the wall bends the $W$ profile and corrects the coefficients below by relative order $M_W^2l^2$.

**Proposition 118.3.** For all bulk masses

$$
 m_k\thinspace W_{ik}=\nu_i(l)\thinspace Q^{(k)}_{R,i}(l) .                                                          \tag{2}
$$

For vanishing bulk masses $m_k=\theta_k/l$ with $\tan\theta_k=\sigma_k(X)$, and the residues are

$$
 r_k=\sum_i\lvert W_{ik}\rvert^2=\left(\frac{\sin\theta_k}{\theta_k}\right)^2 .                                         \tag{3}
$$

The levels at $(n\pi\pm\theta_k)/l$ have the residues $\sin^2\theta_k/(n\pi\pm\theta_k)^2$, and the sum over the tower is one.

**Proof.** The first equation of the operator is $Q_R'+m^QQ_R=m_kQ_L$. Multiply by $\nu_i$, integrate and use $\nu_i'=m^Q_i\nu_i$ and $Q_R(0)=0$. This is (2). Without bulk masses the singular value decomposition of $X$ separates three copies of Example 12.5 with $Q_L\propto\cos(\theta x/l)$. The singlet and the doublet have equal amplitudes, so the left-handed norm is $l$ times their square. The overlap with the constant neutrino gives (3). The sum is $\sum_{n\in\mathbb Z}(\theta+n\pi)^{-2}=\sin^{-2}\theta$. $\square$

**Corollary 118.4.** Without bulk masses

$$
 \frac1{\alpha(0)}=A_0'-\frac1{3\pi}\ln\prod_{k=1}^3m_k^2\thinspace r_k .                                                   \tag{4}
$$

The heavy levels bring their dependence on $X$ into the electric charge only through the weak residues of the three light leptons. Indeed $\det\left[XX^\dagger/(1+XX^\dagger)\right]=\prod\sin^2\theta_k$.

## What fixes the third moment

Write $S=\sum m_k^2$, $T=\sum m_k^4$ and $P=\prod m_k^2$. From (3) and (4)

$$
 \begin{aligned}
 \sum_kr_k&=3-\frac{l^2S}3+\frac{2\thinspace l^4T}{45}-\frac{l^6p_3}{315}+O(l^8),\\
 \sum_k\ln r_k&=-\frac{l^2S}3-\frac{l^4T}{90}-\frac{2\thinspace l^6p_3}{2835}+O(l^8).
 \end{aligned}
$$

At fixed $S$ and $T$ the Newton relation gives $dp_3=3\thinspace dP$. Hence

$$
 d\sum_kr_k=-\frac{l^6}{315}\thinspace dp_3\left[1+O(l^2)\right],\qquad
 d\thinspace\frac1{\alpha(0)}=-\frac{dp_3}{9\pi P}\left[1+O(l^6P)\right] .                                                 \tag{5}
$$

These are the requested relations between the variation of the third moment and current residues.

**The input that can be removed** is the length. The function (3) decreases on $0\lt\theta\le\pi/2$. If the weak coupling $g$ is known independently, three residues give the three angles, and with them the normalized moments $T/S^2$ and $p_3/S^3$ without any mass. From weak decays alone only the two ratios $r_e/r_\tau$ and $r_\mu/r_\tau$ are observable. With known masses one ratio gives $l$ and the other one is a prediction. No condition of this background relates the three singular values of $X$. So the value of $p_3$ stays free.

**Sizes.** The term with $p_3$ in the residues is $(m_\tau l)^6/315$. Lepton universality is tested at the permille level. The term with $S$ alone then requires $1/l$ above about $20$ GeV, and the term with $p_3$ is below $10^{-8}$. The Thomson charge reads the small masses: a change of $P$ by one percent moves $1/\alpha(0)$ by $0.001$. At fixed $S$ and $T$ the way from the observed masses to the double root of result 25, with two leptons of $75$ MeV, lowers $1/\alpha(0)$ by $0.98$. This needs the charge at a high scale as an input.

## A dynamical wall does not give three masses

Let $X$ be a field on the wall instead of a given matrix. One loop of the lepton tower then gives it a potential. We take equal bulk masses for the three families. The statement tests whether the tower, or a renormalizable potential of the wall, can fix three different singular values.

**Proposition 118.5.**

1. Let the potential of $X$ be a sum $\sum_kv(\sigma_k)$ over the singular values, with any function $v$. At a global minimum every $\sigma_k$ is a global minimum of $v$. If $v$ has one global minimum, the three masses are equal.
2. For vanishing bulk masses, and with the local wall term removed, the lepton tower gives such a potential. With a constant $C>0$

$$
 V(X)=-\frac C{l^4}\sum_kF(\sin^2\theta_k),\qquad F(t)=\int_0^\infty x^3\ln\left(1+\frac t{\sinh^2x}\right)dx .
$$

This falls monotonically in every $\theta_k$ up to $\pi/2$. Without a wall potential the loop drives all masses to $\pi/2l$. At a fixed value of $\sum_k\sigma_k^2$ it has its minimum at three equal singular values.

3. Let the potential be the general renormalizable one for a wall field in $(3,\bar3)$ of two family groups $SU(3)$,

$$
 V=-\mu^2\operatorname{tr}X^\dagger X+a\left(\operatorname{tr}X^\dagger X\right)^2+b\operatorname{tr}\left(X^\dagger X\right)^2+c\left(\det X+\text{h.c.}\right),\qquad b\ne0 .
$$

At every stationary point the three numbers $\sigma_k^2$ take at most two different values.

**Proof.** The first part holds because the terms can be minimized one by one. For the second part take $\lambda=ip$ in $F(\lambda)$ of Proposition 118.2 with zero bulk masses. One family gives $\sinh^2pl+\sigma^2\cosh^2pl=(1+\sigma^2)(\sinh^2pl+\sin^2\theta)$. The factor $1+\sigma^2$ is local on the wall. The rest is the integral, with the sign of a fermion loop, as in [Lemma 31, Proposition 1.4](../lemmas/31_interval_as_antiperiodic_circle.md#proposition-14-the-angle-dependent-one-loop-term-at-the-vacuum-angle). $F$ is increasing and concave in $t$. As a function of $s=\sigma^2$ the argument $t=s/(1+s)$ is increasing and concave, so $-F$ is convex in $s$. A sum of equal convex functions at a fixed sum of the arguments is smallest at equal arguments. For the third part let $X$ be diagonal with the phase $\varphi$ of its determinant. Multiply the condition for $\sigma_k$ by $\sigma_k$. The result is the same quadratic equation $2b\thinspace\sigma_k^4+(2a\sum_j\sigma_j^2-\mu^2)\thinspace\sigma_k^2+c\cos\varphi\thinspace\sigma_1\sigma_2\sigma_3=0$ for all $k$. $\square$

The loop of the leptons thus favours equal masses, and the observed hierarchy costs energy in it. A renormalizable wall potential alone leaves at least two leptons with equal masses. Three different masses at a stable wall need family-dependent bulk masses, both potentials together, or bulk fields that couple the singular values, such as family gauge fields with adjoint matter. Each of these is a further input. [Alonso, Gavela, Merlo and Rigolin](https://arxiv.org/abs/1103.2915) (abstract) study the renormalizable potentials of such fields and find that the observed hierarchies need fine tuning.

## The relation on a compact member

The relations (5) do not depend on the interval. Let $K$ be a compact internal space. The charged component of the doublet and the singlet have internal Dirac operators on $K$, the same for the three families. Without the link the doublet has one left-handed zero mode $e_0$, the partner of the massless neutrino under the $W$, and the singlet has one right-handed zero mode $u_0$. The families meet in the link $h\otimes X$ alone, with a function or section $h$ on $K$ and a family matrix $X$, and $\langle e_0\vert h\thinspace u_0\rangle\ne0$. A second structure $h'\otimes X'$ with another profile, which the charges allow ([125.3](125_lock_units_of_the_lepton_members.md)), is excluded: with it the residues depend on more than the masses. The $W$ has a profile that is the same for the three families. Regulate the tower as in 118.2.

**Proposition 118.6.**

1. There are functions $\rho$ and $\tau$, analytic near zero with $\rho(0)=1$, that do not depend on $X$. They depend on $K$ and $h$, and $\tau$ also on the subtraction of local terms. For every $X$ with small singular values the light leptons have

$$
 r_k=\rho(m_k^2),\qquad \frac1{\alpha(0)}=A_0-\frac1{3\pi}\sum_{k=1}^3\left[\ln m_k^2+\tau(m_k^2)\right] .                              \tag{6}
$$

2. At fixed $S$ and $T$

$$
 d\sum_kr_k=\frac{\rho'''(\xi)}6\thinspace dp_3,\qquad
 d\thinspace\frac1{\alpha(0)}=-\frac{dp_3}{9\pi}\left[\frac1P+\frac{\tau'''(\xi')}2\right] ,                                      \tag{7}
$$

with points $\xi,\xi'$ between the smallest and the largest squared mass.

3. The currents give no condition on the masses. The residues and the charge follow from the three masses for every $X$.

**Proof.** Unitary rotations of the three doublets and of the three singlets commute with the internal operators and with the $W$. They make $X$ diagonal with the singular values $\sigma_k$. So the mass operator is a sum of three copies of one operator $\mathcal M_0+\sigma\mathcal M_1$. A change of sign of the singlet takes $\sigma$ to $-\sigma$. The lowest singular value is simple for small $\sigma$, so $m^2$ and the squared overlap of the light left-handed state with $e_0$ are analytic in $\sigma^2$, and so is the regulated product of the other levels. Since $m^2=\sigma^2\lvert\langle e_0\vert h\thinspace u_0\rangle\rvert^2+O(\sigma^4)$, they are analytic functions of $m^2$. This is item 1, and item 3 repeats it. For item 2 let $x_k=m_k^2$ be the roots of $x^3-Sx^2+e_2x-P$. At fixed $S$ and $e_2$ one has $dx_k=dP/\prod_{j\ne k}(x_k-x_j)$ and $dp_3=3\thinspace dP$. The sum of $\rho'(x_k)/\prod_{j\ne k}(x_k-x_j)$ is the second divided difference of $\rho'$, which is $\frac12\rho'''(\xi)$. The same holds for $\tau$, and $\sum\ln x_k=\ln P$. $\square$

If $K$ has two dimensions or more, the local terms $\sum_k\sigma_k^{2n}$ with $n\le\frac12\dim K$ have to be subtracted, and their finite parts are free inputs in $\tau$. The term with $1/P$ in (7) is free of them.

**The weak sphere.** In the parent of 94 the doublet has vortex charge two and the singlet charge one. At the round member the root is the lowest section of charge one on the weak sphere of radius $a$ ([78](78_finite_weak_pole_and_current_match.md)). The polar deformation is not computed, and the neutrino link is zero. For the light states and the weak tower the colour base carries the family label only, since the link is colour invariant and maps harmonic forms to harmonic forms ([124.2](124_lepton_families_as_form_kernels.md)). The bending of the $W$ profile by the root corrects the residues at relative order $M_W^2a^2$.

**Proposition 118.7.** There the light right-handed lepton is a rigid rotor in a constant field,

$$
 \left[-\nabla^2+g\thinspace(1+\cos\theta)\right]u=x\thinspace u,\qquad x=m^2a^2,\qquad g=\frac{\sigma^2a^2}{4\pi} ,             \tag{8}
$$

and its residue is $r=c_0^2\thinspace x/g$ with the weight $c_0^2$ of the constant function in $u$. The expansion has rational coefficients,

$$
 \rho=1-\frac x6-\frac{x^2}9-\frac{7\thinspace x^3}{540}+\frac{2\thinspace x^4}{135}+\ldots,\qquad
 d\sum_kr_k=-\frac{7\thinspace a^6}{540}\thinspace dp_3\left[1+O(m_\tau^2a^2)\right] .                                         \tag{9}
$$

**Proof.** Use sections of spin weight $q$ on the unit sphere. The left-handed doublet has $q=\frac12$ and the right-handed one $q=\frac32$, the right-handed singlet $q=0$ and the left-handed one $q=1$. The Dirac operators are the raising operator $K_+$ of $q$ and its adjoint, and $K_+$ is a derivation. The normalized root $h$ has $q=j=\frac12$, so $K_+h=0$. In $\mathcal M^\dagger\mathcal M$ the block between the right-handed doublet and the right-handed singlet is $\sigma K_+h=0$. On the singlet remains $-\nabla^2+\sigma^2a^2\lvert h\rvert^2$ with $\lvert h\rvert^2=(1+\cos\theta)/4\pi$. This is (8). The left-handed doublet component of the light state is $\sigma a\thinspace h\thinspace u/\sqrt x$, and $e_0$ is the same section as $h$. So $r=\frac{g}{x}\langle1+\cos\theta\rangle_{0u}^2$, where the bracket is the matrix element between the normalized constant and $u$. The projection of (8) on the constant gives $g\langle1+\cos\theta\rangle_{0u}=x\thinspace c_0$. Perturbation theory for the rotor, $x=g-\frac{g^2}6+\frac{11\thinspace g^4}{1080}+\ldots$ and $c_0^2=1-\frac{g^2}{12}+\ldots$, gives (9). $\square$

So the relation between the variation of the third moment and a current residue holds for the weak residues at the round member. For the Thomson charge it holds at leading order in the small masses. In this parent the towers of the colour base see $X$ entry by entry ([126.2](126_thresholds_and_a_field_for_the_lepton_matrix.md)) and add a term beyond the masses, of relative order $m^2B^2$ with the colour radius $B$. It is not computed here.

The relation is measurable in principle. At fixed $S$, $T$ and a fixed charge at the high scale the Thomson charge responds with $-dp_3/9\pi P$, the ordinary threshold of $\ln(m_em_\mu m_\tau)$. In the weak residues the term with $p_3$ is of order $(m_\tau a)^6$ and beyond every experiment for $1/a$ at the scale of 94.

## The response of the root angle

Write $\sqrt{m_k}=\mu\thinspace[1+\rho\cos\varphi_k]$ with $\varphi_k=\delta+2\pi k/3$. Small relative changes $\varepsilon_k$ of the masses turn the angle by

$$
 d\delta=-\frac1{3\rho}\sum_k\varepsilon_k\left(1+\rho\cos\varphi_k\right)\sin\varphi_k .
$$

* **Running.** One-loop electrodynamics gives $\varepsilon_k=\frac{3\alpha}{2\pi}\ln m_k$ between pole masses and masses at any common scale. The angle moves from $0.22222$ to $0.22114$ and the quotient $\sum m/(\sum\sqrt m)^2$ from $0.66666$ to $0.66781$. A relation for the matrix $X$ has to be compared with the second pair.
* **Tower.** The masses are $\arctan(\sigma_k)/l$. Relative to the shape of the singular values this gives $\varepsilon_k=-m_k^2l^2/3$ and $d\delta=0.041\thinspace(m_\tau l)^2$.

**Family currents.** For equal bulk masses of the three doublets and of the three singlets every neutral current is diagonal in the mass basis, and $W^\dagger W$ is a function of the squared mass matrix. The background supplies no separate family projector, and the [alignment test](https://github.com/arivero/physres2/blob/792dd2d546d278e4fee17b8cd69cafa67c77da15/results/porter-currents/README.md) gives no signal. For unequal bulk masses $W^\dagger W$ has off-diagonal entries in the mass basis generically, and the test applies.

## Inverting the wall from two weak-current moments

This calculation for [question 44](https://github.com/arivero/conneskk/issues/44) allows unequal singlet localization in the interval of [Lemma 12](../lemmas/12_boundary_yukawa_interval.md). The measured charged masses alone can absorb a change of the wall into the profiles. We ask whether independent current data remove that freedom. The input to determine is the wall Gram matrix $XX^\dagger$, before any localization factors.

Keep $l$ known, use the unit coordinate $v=x/l$, set $M_Q=0$, and use the square invertible wall $X$ and a constant Hermitian singlet bulk matrix $C=lM_U$. A unitary change of the right basis makes $C$ diagonal. There are no further kinetic terms, bulk mixings or boundary interactions. With normalized flat neutrino and $W$ profiles as in 118.3, the charged current of each charged Dirac level in units of $g/\sqrt2$ is the column $w_n=\int_0^1 Q_{L,n}(v)\,dv$. Here each chirality has total norm one in the unit coordinate. Write $u_n=m_n l>0$, summing each Dirac level once, including all heavy levels and multiplicities. Equivalently one can use an independently calibrated constant doublet probe in the same Hilbert space.

**Theorem 118.8.** The two Hermitian matrices
$$
 A=\sum_n \frac{w_nw_n^\dagger}{u_n^2},\qquad
 B=\sum_n \frac{w_nw_n^\dagger}{u_n^4}
$$
determine $C,X$ uniquely up to a change of the right family basis. No alignment of $X^\dagger X$ and $C$ is required. The exact range of $(A,B)$ in this model is
$$
 K_0=A-I/3>0,\qquad K_1=B-A^2-I/45>0 .
$$
Thus the third **inverse** moment and the tower term of the Thomson charge in 118.2 are fixed by these two matrices. This third inverse moment differs from the positive light-mass moment $p_3$ of 118.1.

**Proof.** Put $g(x)=\sqrt{x}\coth\sqrt{x}$ with $g(0)=1$. For real $x<0$ above $-\pi^2$ use $\sqrt{-x}\cot\sqrt{-x}$. Let
$$
 b(c,y)=g(c^2-y)-c=b_0(c)-y b_1(c)-y^2 b_2(c)+O(y^3),
 \qquad h(c)=b_1(c)/b_0(c).
$$
Here $b_0(c)=2c/(e^{2c}-1)$, $b_1(c)=g'(c^2)$ and $b_2(c)=-g''(c^2)/2$. The values at zero are $1,1/3,1/45$ respectively.

Consider the right-handed square of the dimensionless interval operator. By 118.3, $Q_{R,n}(1)=u_n w_n$. Its Green matrix at the coupled wall, on the $Q_R$ entries, is
$$
 \mathcal G(y)=\sum_n\frac{u_n^2 w_n w_n^\dagger}{u_n^2-y}.
$$
Completeness on the left gives $\sum_n w_nw_n^\dagger=I$, so this is analytic near zero with absolutely converging moments. Invertibility of $X$ excludes a zero by 12.2.

For a prescribed boundary value $q=Q_R(1)$, the right-handed singlet has $U_R(1)=X^{-1}q$. At the free end $Q_R(0)=0$ and $(\partial_v+C)U_R(0)=0$. The normal derivative at 1 for the doublet is $\sqrt y\cot\sqrt y\,q$. On an eigenline of $C$ the singlet solution is proportional to $\cosh(zv)-c\sinh(zv)/z$ with $z^2=c^2-y$. The value of $(\partial_v+c)U_R$ at 1 is $-y U_R(1)/b(c,y)$. The boundary term of the squared form, paired with a test value $\delta q$, is the doublet derivative plus the singlet derivative multiplied by $X^{-\dagger}=(X^\dagger)^{-1}$. Inverting this boundary relation therefore gives
$$
 \mathcal G(y)^{-1}=\sqrt y\cot\sqrt y\,I
                   -y X^{-\dagger} b(C,y)^{-1}X^{-1}.            \tag{10}
$$
This is the graph version of a Dirichlet-to-Neumann calculation. See [Clark et al., §4](https://arxiv.org/abs/1204.3314) for boundary data maps and [Puyda, Theorems 3.2–3.3](https://arxiv.org/pdf/1307.7491#page=8) for recovery using a complete Dirac spectral sequence. Here the coefficients of the bulk equations are constant and the family of boundary conditions is specified. The two-moment assertion uses those restrictions. Equation (10) holds at regular points and elsewhere by meromorphic continuation.

Use $\sqrt y\cot\sqrt y=1-y/3-y^2/45-2y^3/945+O(y^4)$ and $\mathcal G=I+yA+y^2 B+y^3 D+\cdots$. Comparing powers in (10) gives
$$
 \begin{aligned}
 K_0 &= X^{-\dagger} b_0(C)^{-1} X^{-1},\\
 K_1 &= X^{-\dagger} b_0(C)^{-1} h(C) X^{-1},\\
 K_2 &= D-AB-BA+A^3-2I/945\\
     &= X^{-\dagger} b_0(C)^{-1}
                  [h(C)^2+b_2(C)/b_0(C)] X^{-1}.
 \end{aligned}                                                    \tag{11}
$$
Both product orders matter.

The map $h$ is strictly increasing from zero to infinity. In fact $b_1=\int_0^1[\sinh(cv)/\sinh c]^2\,dv$ by direct integration. For $c<0$ it increases while $b_0$ decreases, by the partial-fraction expansion of $g$ in 12.4. For $c>0$ the logarithmic derivative of the integrand is $2[v\coth(cv)-\coth c]\ge2[1/c-\coth c]$. Subtracting $(\log b_0)'=1/c-1-\coth c$ leaves at least $1+1/c-\coth c>0$. At zero use the continuous series. The limits follow from $b_1\sim1/(2|c|)$ at either end and the formula for $b_0$.

Diagonalize the positive matrix $H=K_0^{-1/2}K_1K_0^{-1/2}=V\operatorname{diag}(h_i)V^\dagger$. Then
$$
 c_i=h^{-1}(h_i),\qquad C=\operatorname{diag}(c_i),\qquad
 X=K_0^{-1/2}V b_0(C)^{-1/2}.                                   \tag{12}
$$
Indeed $K_0^{-1/2}X^{-\dagger}b_0(C)^{-1/2}$ is unitary by (11), and diagonalizes $H$. Column phases, permutations and changes of frame in a repeated eigenspace give the right basis freedom. Conversely (12) supplies an admissible interval for every positive $K_0,K_1$ and reproduces the input by (11). The last line of (11) then gives the held-out matrix $D$. $\square$

**A check on a mixed wall.** The [frozen calibration](https://github.com/arivero/conneskk/blob/96629673fb427381621ebf392ae2797a651117a0/STRATEGY.md#registered-predictions) used $C=\operatorname{diag}(-1,0,3/2)$ and
$$
 X=\begin{pmatrix}1&i/3&0\\0&2/3&1/4\\1/5&0&3/4\end{pmatrix}.
$$
For an independent position-space calculation apply the inverse Dirac operator successively to the constant source $(I,0)$ on the left. The Gram matrices of the first, second and third iterates give $A,B,D$. For the first iterate one has $Q_R(v)=vI$, $U_R(v)=e^{C(1-v)}X^{-1}$. For a right source $(q,u)$ the next left solution has
$$
 U_L(v)=-\int_0^v e^{C(v-z)}u(z)\,dz,\qquad
 Q_L(v)=-X^{-\dagger}U_L(1)+\int_v^1 q(z)\,dz .
$$
For a left source $(q,u)$ the right solution has $Q_R(v)=\int_0^v q(z)\,dz$ and
$$
 U_R(v)=e^{C(1-v)}X^{-1} Q_R(1)-\int_v^1 e^{C(z-v)}u(z)\,dz.
$$
The [Python calculation](../paper/interval_current_inverse.py) uses 32-point Gauss–Legendre integration for the two inputs. The inverse predicts $\operatorname{tr}D=2539.20141612$. The subsequent evaluation of the third iterate at 48 points gave $2539.201416119803$, with relative Frobenius error $6.8\times10^{-15}$ for the whole matrix against the registered tolerance $10^{-9}$. This is an internal check in the interval, with no experimental data. OpenAI Codex derived the inverse on 1 January 2027. GPT-6.1 Terra checked the boundary graph, coefficients and monotonicity independently and ran the comparison.

**Visibility.** These are two matrix moments of the complete current with known absolute normalization. Three light masses or an uncalibrated sum of rates do not provide them. A constant unitary change of doublet frame conjugates the whole reconstruction. An uncoupled singlet can be invisible when the wall is singular. Extra boundary kinetic terms would change (10). The conclusion fixes the singular spectrum of $X$ and all visible residues. The signs of a putative charged root still need a phase reference as in [44.1](issues/44.md#the-charged-trace-and-the-allowed-fields). The case of only one accessible flat neutral direction is treated in [44.15](issues/44.md#an-interval-test-with-one-flat-neutral-line).

**Proposition 118.9 (reading the wall in the excited poles).** In the same interval, even for noncommuting $C$ and $X^\dagger X$, let $\sigma_i>0$ denote the singular values of $X$. The high-frequency groups of charged poles in units of $1/l$ are
$$
 u_{n,i,\pm}=n\pi\pm\theta_i+O(1/n),\qquad \tan\theta_i=\sigma_i .
                                                               \tag{13}
$$
A finite bound uses $c_*=\|C\|$, $k=\sqrt{u^2-c_*^2}$ for $u>c_*$. Every such pole satisfies
$$
 \min_i\left|\sin^2 u-\frac{\sigma_i^2}{1+\sigma_i^2}\right|
 \le\sqrt{\epsilon_S^2+\epsilon_Y^2},\qquad
 \epsilon_S=\frac{c_*^2}{u+k}\left(1+\frac1k\right),\quad
 \epsilon_Y=\frac{c_*^2}{u+k}+\frac{c_*}{k}.
$$

**Proof.** Write $Z^2=C^2-u^2I$, $S(v)=\sinh(Zv)/Z$, $Y(v)=\cosh(Zv)-CS(v)$. The free-end solutions have components $(Q_L,Q_R)=(a\cos(uv),a\sin(uv))$ and $(U_L,U_R)=(u S(v)b,-Y(v)b)$ for constant columns $a,b$. The coupled boundary equations give
$$
 \det\left[u\sin u\,S(1)-\cos u\,X^\dagger X Y(1)\right]=0 .
$$
Eliminate $a$ where $\sin u\ne0$ and use the analytic identity of determinants elsewhere. In particular no commutation of $X^\dagger X$ and $Y$ was used. Each bulk wave number $k_i=\sqrt{u^2-c_i^2}$ differs from $u$ by at most $c_*^2/(u+k)$. The sine and cosine estimates therefore bound $\|uS(1)-I\sin u\|$ and $\|Y(1)-I\cos u\|$ by the two errors above. Multiply the characteristic matrix on the left by $(I+X^\dagger X)^{-1}$. Its leading term is
$$
 \sin^2u\,I-X^\dagger X(I+X^\dagger X)^{-1}.
$$
Each of the two left multipliers on the errors is a contraction. The triangle inequality and Cauchy–Schwarz bound the error by the displayed square root. A null vector of the full matrix now gives the bound.

For $u=n\pi+v$ on a compact complex $v$-set the same leading matrix has error $O(1/n)$ by expanding $k_i$ uniformly. On disjoint small circles around the distinct limiting phases the leading matrix is invertible. The argument principle applied to the determinant gives the same number of roots with multiplicity inside each circle for large $n$. These boundary roots are real by self-adjointness, and the real bound gives $O(1/n)$ in the phase since $\sin(2\theta_i)\ne0$. At zero bulk masses (13) is exact as in 118.3. $\square$

## A calibrated nonconstant probe

**Corollary 118.10.** Replace the constant current in 118.8 by any known nonzero real profile $f\in L^2[0,1]$ common to the three sources. Let $A_f,B_f$ be the first two inverse moments with $w_n(f)=\int_0^1 f Q_{L,n}\,dv$. Write
$$
 F(v)=\int_0^v f(s)\,ds,\qquad d=F(1),\qquad J(v)=\int_v^1 F(s)\,ds .
$$
For $d\ne0$ the same wall and localization inverse applies, using
$$
 \begin{aligned}
 A_f &= I\int_0^1 F^2\,dv+d^2 K_0,\\
 B_f &= I\int_0^1 J^2\,dv+2d K_0\int_0^1 J\,dv+d^2(K_0^2+K_1).
 \end{aligned}                                                    \tag{14}
$$

**Proof.** The first right iterate in the position-space calculation above is $(F(v)I,d e^{C(1-v)}X^{-1})$. The second left iterate is
$$
 \left(J(v)I+d K_0,\ -d e^C\frac{\sinh(Cv)}{C}X^{-1}\right).
$$
The continuous value of the quotient at zero is $v$. The squared singlet norm in the second iterate is $d^2 K_1$ by the integral for $b_1$. Taking the two Gram matrices proves (14).

If $d=0$ the first two moments depend only on $f$. In this case the inverse square maps $(fI,0)$ to $((Tf)I,0)$ for $T=(-\partial_v^2)^{-1}$ with Neumann condition at 0 and Dirichlet at 1, since $Tf=J$. Hence the moment of order $n+2$ on $f$ equals that of order $n$ on $Tf$. Take the first $j$ with $\int T^j f\ne0$. Such $j$ exists since $T$ is self-adjoint and $T^j 1$ is a polynomial of degree $j$ in $v^2$ with leading coefficient $(-1)^j/(2j)!$. These polynomials span a dense subspace. Orders $2j+1$ and $2j+2$ on the original probe now give (14) for the known unnormalized $T^j f$. $\square$

**Finite resolution.** For a normalized probe and a measured list, let $D_{\rm miss}=I-\sum_{\rm list} w_n(f)w_n(f)^\dagger$. If every omitted $u_n\ge U>0$, the unmeasured contribution to the inverse moment of order $k$ lies between zero and $D_{\rm miss}/U^{2k}$ in positive matrix order. This follows term by term. The total for an unnormalized probe starts at $\|f\|^2 I$. These bounds apply before inversion. Small mean and a nearly singular $K_0$ amplify errors.

For the broken generator with [boundary conditions of 22.8](../lemmas/22_dirac_operator_as_boundary_condition.md#the-gauge-sector-and-the-10---9-family), let $k_j=(j+1/2)\pi$ and $f_j(v)=\sqrt2\cos(k_jv)$. Direct integration in (14) gives
$$
 k_j^2 A_{f_j}=I+2K_0,\qquad
 k_j^2 B_{f_j}=2(K_0^2+K_1)+(I+4K_0)/k_j^2 .
$$
Thus the first inverse moment of the first excited weak probe is one ninth of the ground probe's, for every singlet localization and invertible wall in 118.8. The projected identity survives with just one common flat neutral line. A [partial-width test on that line](issues/44.md#two-charged-vector-poles) needs no sum over the charged tower.

## Two spacelike current measurements

We can replace the complete spectral sums by two values of a matrix response. The inputs needed in this version are the calibrated sources and the doublet bulk operator. Keep the boundary conditions, length and kinetic terms of [12.1](../lemmas/12_boundary_yukawa_interval.md). Allow even a known continuously differentiable Hermitian doublet mass $M(v)$ in interval units. Such a bounded addition to the Dirac operator leaves its self-adjoint domain unchanged. Vary the constant Hermitian singlet mass $C$ and the wall $X$. There is no Majorana term on the probed links.

Write $\Phi(v)$ for three known doublet sources in columns, with zero singlet component. At positive $t=-l^2p^2$ the observable is the coefficient of the chiral momentum numerator in tree exchange, in dimensionless units,
$$
 \Pi(t)=\Phi^\dagger[(lD_X)^2_L+t]^{-1}\Phi
       =\sum_n\frac{w_n w_n^\dagger}{u_n^2+t},\qquad
 w_n=\int_0^1\Phi(v)^\dagger Q_{L,n}(v)\,dv .
$$
Here the square is restricted to the left sector and the operator notation includes integration. Each normalized left mode enters once, including any left zero. The transfer requires absolute matrix amplitudes, including their interference, with contact and other exchange terms separated. An inclusive rate need not give this information.

Set $L=\partial_v-M(v)$ and let $D_t$ solve
$$
 (L^\dagger L+t)D_t=0,\qquad (LD_t)(0)=0,\qquad D_t(1)=I .
$$
Use the known matrices $P_t=(LD_t)(1)$ and $K_t=\int_0^1D_t^\dagger\Phi\,dv$. Write $\Pi_D(t)$ for the response of the doublet alone with $(LQ)(0)=0$ and $Q(1)=0$. These three calibrations are independent of $C,X$. For $M=0$, $D_t(v)=I\cosh(\sqrt t\,v)/\cosh\sqrt t$ and $P_t=\sqrt t\tanh\sqrt t\,I$.

**Theorem 118.11.** Choose any $0<t_1<t_2$ with both $K_{t_j}$ invertible. Define
$$
 B_t=K_t[\Pi(t)-\Pi_D(t)]^{-1}K_t^\dagger-P_t .
$$
For an invertible three by three wall the two responses determine $C,X$ uniquely up to right basis and predict the entire response at a third transfer. The exact range is
$$
 \Pi(t_j)-\Pi_D(t_j)>0,\qquad
 0<B_{t_1}<B_{t_2}< (t_2/t_1)B_{t_1} .                    \tag{15}
$$
With a singular wall, one such transfer already recovers the left zero space. Two suffice on the coupled subspace if $C$ preserves $\ker X$.

**Proof.** This is a boundary resolvent calculation. Compare [Behrndt, Malamud and Neidhardt, (2.6)](https://arxiv.org/pdf/math-ph/0604013#page=6) for the extension formula. In the present graph, let $q$ denote the doublet value at 1. The left singlet solves the homogeneous equation with values zero at 0 and $-X^\dagger q$ at 1. Its outward derivative minus $C$ times its value at 1 is $-b_t(C)X^\dagger q$, where
$$
 b_t(c)=g(c^2+t)-c,\qquad g(z)=\sqrt z\coth\sqrt z .
$$
Applying the right boundary condition to the Dirac image gives $(LQ)(1)=-X b_t(C)X^\dagger q$. Write $Q=Q_D+D_t q$ with $Q_D$ the solution for source $\Phi$ and vanishing value at 1. Integration against $D_t$ gives $(LQ_D)(1)=-K_t$. Also $P_t$ is positive definite by integrating the homogeneous equation, with form $\int_0^1(|LD_t a|^2+t|D_t a|^2)\,dv$ on $a$. Consequently
$$
 \Pi(t)-\Pi_D(t)
 =K_t^\dagger[P_t+X b_t(C) X^\dagger]^{-1}K_t,\qquad
 B_t=X b_t(C)X^\dagger .                                    \tag{16}
$$

The ratio $r(c)=b_{t_2}(c)/b_{t_1}(c)$ increases strictly from $1$ to $t_2/t_1$ on the whole real axis. Indeed
$$
 b_t(c)=b_0(c)+\int_0^t g'(c^2+s)\,ds .
$$
For $c\le0$ the denominator decreases with $c$ while the difference $b_{t_2}-b_{t_1}$ is positive and nondecreasing. For $c>0$ the partial fractions in 12.4 give
$$
 g'(z)=2\sum_{n\ge1}\frac{n^2\pi^2}{(z+n^2\pi^2)^2}.
$$
Each summand is log convex in $z$, so the sum is log convex by Hölder's inequality. Thus $\partial_c\log g'(c^2+s)$ is nondecreasing in $s$. Even its initial value is strictly above $\partial_c\log b_0(c)$ by the logarithmic derivative estimate in 118.8. The derivative $\partial_c\log b_t$ is the weighted mean of these derivatives with the positive initial weight $b_0$ and density $g'(c^2+s)$. Extending the integration strictly raises that mean. Finally $b_t(c)\sim2|c|$ at negative infinity and $b_t(c)\sim t/(2c)$ at positive infinity for fixed $t>0$.

Write $B_1=B_{t_1}, B_2=B_{t_2}$. Diagonalize
$$
 B_1^{-1/2}B_2B_1^{-1/2}=V\operatorname{diag}(r_i)V^\dagger .
$$
In a singlet eigenbasis the inverse is
$$
 C=\operatorname{diag}(r^{-1}(r_i)),\qquad
 X=B_1^{1/2}V b_{t_1}(C)^{-1/2}.
$$
This follows since $B_1^{-1/2}X b_{t_1}(C)^{1/2}$ is unitary. The strict range of $r$ proves necessity and sufficiency of (15), also for repeated eigenvalues. Substitution in (16) gives the third response without a new coefficient.

For any rank, $\ker B_t=\ker X^\dagger$ since $b_t(C)>0$. The left zero modes are exactly $(D_0(v)a,0)$ with $a$ in this kernel. Indeed $LD_0=0$ and the singlet zero with vanishing initial value is identically zero. If $C$ preserves $\ker X$, restrict the two congruences to the orthogonal complements of the two kernels and apply the invertible result. The uncoupled singlet masses drop out. $\square$

For a one-dimensional kernel take any nonzero $a\in\ker B_t$. The physical projector is the outer product of $D_0a$ divided by its integrated squared norm. This supplies a direct test of the [reflected line in 44.3](issues/44.md#the-zero-and-the-reflected-line) in calibrated coordinates even for unequal doublet profiles. Only the singular data and the left frame of the wall are fixed. A right reference is still needed for a signed charged block. The test assumes three independent sources. With just one flat neutral line, [44.15](issues/44.md#an-interval-test-with-one-flat-neutral-line) instead uses a specified wall shape.

There is a concrete calibration when all three zero profiles of an auxiliary uncoupled doublet current are available. Let $G=\int_0^1D_0^\dagger D_0\,dv$ and take $\Phi=f D_0 G^{-1/2}$ with $f$ the positive ground vector profile in [44.16](issues/44.md#two-charged-vector-poles). Then $K_0 G^{1/2}=\int_0^1 f D_0^\dagger D_0\,dv>0$ because the first-order evolution $D_0$ is invertible pointwise. Two sufficiently small positive transfers work by continuity. In this paragraph $K_0$ denotes $K_t$ at zero. The physical single-zero problem by itself supplies only one of these directions.

## Calibration by the light neutral states

**Corollary 118.12.** The three sources in 118.11 can come from the physical weak vertices even with only one active zero. Take the flat doublet bulk of 118.8. On the same doublet use a neutral Dirac wall $N$ of rank two and a constant Hermitian neutral singlet mass $C_\nu$. Allow a sterile spectator if completely decoupled. There is no Majorana mixing in the coupled sector. These hypotheses implement the active mass pattern of [44.12](issues/44.md#light-dirac-pairs-and-the-higgs-fluctuation) on the interval. We assume known ground weak profiles $f_W,f_Z$ positive in the interior, as for the broken generators of [22.8](../lemmas/22_dirac_operator_as_boundary_condition.md#the-gauge-sector-and-the-10---9-family), canonical bulk vertices, and weakly neutral singlet neutrinos.

The three lowest active neutral masses and their normalized left neutral-current matrix determine the charged sources up to one common doublet basis. For every $t>0$ the calibration is invertible. Thus two charged exchange matrices in these external states determine an invertible charged wall and its constant singlet localization up to family bases. The charged pole masses can all be held out.

**Proof.** In units $1/l$ there is one active zero $n_0=0$ and exactly two positive neutral Dirac masses $n_1,n_2$ below $\pi/2$, counting multiplicity. Indeed their left doublet profiles are $a_i\cos(n_i v)$ and the equation at $y=n_i^2$ is
$$
 \left[N\{g(C_\nu^2-yI)-C_\nu\}N^\dagger
       -\sqrt y\tan\sqrt y\, I\right]a_i=0 .
$$
This follows by eliminating the singlet as in (16) at negative transfer, or by 12.4. The singlet Dirichlet solution is regular throughout the window. At zero this matrix is positive of rank two. It decreases strictly in matrix order and tends to negative infinity on every line. The positive roots have $a_i\in\operatorname{ran}N$, orthogonal to the pure active $a_0$. Distinct roots cannot share a line by strict decrease. At a repeated root a basis of the two-dimensional kernel works by 12.4. Hence $A=(a_0,a_1,a_2)$ is invertible.

Normalize each full left mode to one and strip the common neutral charge from the measured left vertex $Z_{ij}$. Then
$$
 (A^\dagger A)_{ij}
 =\frac{Z_{ij}}{\int_0^1 f_Z(v)\cos(n_i v)\cos(n_j v)\,dv}.
$$
Every denominator is positive. In particular $Z_{0i}=0$ for $i>0$ and $Z_{00}=\int_0^1 f_Z$. Equivalently a complete sum over the charged intermediate states gives the same Gram matrix by replacing $Z$ with the sum of charged residue matrices and $f_Z$ with $f_W^2$, by completeness. Choose $A$ to be the positive square root of the reconstructed Gram matrix. This fixes a permissible doublet basis since the doublet bulk mass vanishes.

Now $\Phi(v)=f_W(v)A\operatorname{diag}(\cos(n_i v))$. Thus $K_t$ is $A$ times a diagonal matrix with entries
$$
 \int_0^1\frac{\cosh(\sqrt t\,v)}{\cosh\sqrt t}
                f_W(v)\cos(n_i v)\,dv>0 .
$$
Apply 118.11 in this frame. $\square$

The inputs are coherent matrix elements in the same conventions for each external state. A sum over unresolved neutrinos loses those data. In this reconstruction one can compare the active projector $a_0a_0^\dagger$ to each recovered charged wall projector of $XX^\dagger$, as well as testing the [two singular-value ratios of 44.15](issues/44.md#an-interval-test-with-one-flat-neutral-line). Unequal singlet masses can change the charged pole projectors. The signs of a right-handed charged transition still require the independent reference of 44.1.

OpenAI Codex derived 118.9–12 on 1 January 2027. GPT-6.1 Terra independently checked the pole estimates, profile recursion, boundary signs, monotonicity, the singular-wall restriction and the neutral-state calibration.

## Novelty and exit

| Result | Novelty judgment |
|:--|:--|
| Spectrum and residues of one flavour with a boundary mass | **Known**, see the literature of lemma 12. |
| Tower sums from the determinant of the boundary conditions, and formula (1) | **Known method**, standard for Higgs couplings and thresholds in extra dimensions. We did not find this form and made no systematic search. |
| Identity (4) between the charge and the weak residues, relations (5) | **New here to our knowledge.** Elementary. |
| Residues and charge as functions of the masses on every compact member with equal families, Proposition 118.6 | **New here as a statement.** The argument is elementary. |
| The light lepton on the weak sphere as a rotor in a field, Proposition 118.7 | **New here to our knowledge.** The rotor in a field is textbook material. No search was made for the reduction. |
| A dynamical wall, Proposition 118.5 | **Known in substance** for renormalizable potentials, see the reference. The loop of the tower on the interval is that of [Lemma 31, Proposition 1.4](../lemmas/31_interval_as_antiperiodic_circle.md#proposition-14-the-angle-dependent-one-loop-term-at-the-vacuum-angle). |

## Answer to the ticket

Can a charged-lepton spectral moment be derived from the connector and the normalized weak currents?

* **Its value: no.** The connector drops out of the projected trace exactly (118.1). For equal families and one link the currents are functions of the three masses for every family matrix, so they read the moment and do not constrain it (118.6).
* **Its variation: yes.** At fixed lower moments the change of $p_3$ is tied to the weak residues and to the Thomson charge, by (5) on the interval, by (7) on every compact member with equal families, and by (9) with an exact coefficient on the round weak sphere.

The first statement concerns the original equal-family data and light observables. With unequal singlet localization and complete inverse spectral moments as additional inputs, 118.8 reconstructs the wall and the light masses. This inverse does not explain the values of those inputs.

**Exit:** reached. The relation between the variation of the third moment and a current residue is delivered, and the value is not derived.

**What stays open: an origin of the value.** Five mechanisms inside the parent were examined after this result. A dynamical wall gives at most two different masses (118.5), also with the loop of the lepton tower ([126.4](126_thresholds_and_a_field_for_the_lepton_matrix.md)). Zero modes of a form-valued field give the number three and leave $X$ free ([124](124_lepton_families_as_form_kernels.md)). The lock field orders the masses and predicts no ratio ([125](125_lock_units_of_the_lepton_members.md)). Thresholds of the vector towers on a matrix of rank one give no relation ([126](126_thresholds_and_a_field_for_the_lepton_matrix.md)). The next candidates need a further input: gauged family groups on the wall, or a symmetry on the member label. [STRATEGY](../STRATEGY.md) keeps the question under T13.

**Provenance.** Claude Opus 5.6, 23 December 2026, with [checks](../paper/lepton_third_moment.py). Claude Sonnet 5.6 rederived the propositions by hand and corrected the statement on observable residues and the assumption on the $W$ profile. The section on compact members was added the same day, with [its own checks](../paper/lepton_moment_weak_sphere.py). Claude Sonnet 5.6 rederived it, and Claude Fable 5.2 tested it with a second link. Both limited its scope.
