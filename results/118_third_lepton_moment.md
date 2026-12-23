# The third charged-lepton moment and the currents that read it

This is a calculation on the interval of [lemma 12](../lemmas/12_boundary_yukawa_interval.md) with three copies of the [lepton module of result 52](52_lepton_line_connector_identifies_c.md). It answers [issue 37](https://github.com/arivero/conneskk/issues/37). The family background consists of bulk masses and of a boundary Yukawa matrix $X$. We ask which currents see the third moment $p_3=\sum_km_k^6$ of the charged-lepton masses when the connector and the complete tower are included. The connector does not contribute. The charged weak current and the Thomson charge read $p_3$ with coefficients that the length $l$ of the interval fixes. The value of $p_3$ remains an input of the background.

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

**Proof.** The first part holds because the terms can be minimized one by one. For the second part take $\lambda=ip$ in $F(\lambda)$ of Proposition 118.2 with zero bulk masses. One family gives $\sinh^2pl+\sigma^2\cosh^2pl=(1+\sigma^2)(\sinh^2pl+\sin^2\theta)$. The factor $1+\sigma^2$ is local on the wall. The rest is the integral, with the sign of a fermion loop, as in [result 31](31_one_loop_endpoint_value.md). $F$ is increasing and concave in $t$. As a function of $s=\sigma^2$ the argument $t=s/(1+s)$ is increasing and concave, so $-F$ is convex in $s$. A sum of equal convex functions at a fixed sum of the arguments is smallest at equal arguments. For the third part let $X$ be diagonal with the phase $\varphi$ of its determinant. Multiply the condition for $\sigma_k$ by $\sigma_k$. The result is the same quadratic equation $2b\thinspace\sigma_k^4+(2a\sum_j\sigma_j^2-\mu^2)\thinspace\sigma_k^2+c\cos\varphi\thinspace\sigma_1\sigma_2\sigma_3=0$ for all $k$. $\square$

The loop of the leptons thus favours equal masses, and the observed hierarchy costs energy in it. A renormalizable wall potential alone leaves at least two leptons with equal masses. Three different masses at a stable wall need family-dependent bulk masses, both potentials together, or bulk fields that couple the singular values, such as family gauge fields with adjoint matter. Each of these is a further input. [Alonso, Gavela, Merlo and Rigolin](https://arxiv.org/abs/1103.2915) (abstract) study the renormalizable potentials of such fields and find that the observed hierarchies need fine tuning.

## The response of the root angle

Write $\sqrt{m_k}=\mu\thinspace[1+\rho\cos\varphi_k]$ with $\varphi_k=\delta+2\pi k/3$. Small relative changes $\varepsilon_k$ of the masses turn the angle by

$$
 d\delta=-\frac1{3\rho}\sum_k\varepsilon_k\left(1+\rho\cos\varphi_k\right)\sin\varphi_k .
$$

* **Running.** One-loop electrodynamics gives $\varepsilon_k=\frac{3\alpha}{2\pi}\ln m_k$ between pole masses and masses at any common scale. The angle moves from $0.22222$ to $0.22114$ and the quotient $\sum m/(\sum\sqrt m)^2$ from $0.66666$ to $0.66781$. A relation for the matrix $X$ has to be compared with the second pair.
* **Tower.** The masses are $\arctan(\sigma_k)/l$. Relative to the shape of the singular values this gives $\varepsilon_k=-m_k^2l^2/3$ and $d\delta=0.041\thinspace(m_\tau l)^2$.

**Family currents.** For equal bulk masses of the three doublets and of the three singlets every neutral current is diagonal in the mass basis, and $W^\dagger W$ is a function of the squared mass matrix. The background supplies no separate family projector, and the [alignment test](https://github.com/arivero/physres2/blob/792dd2d546d278e4fee17b8cd69cafa67c77da15/results/porter-currents/README.md) gives no signal. For unequal bulk masses $W^\dagger W$ has off-diagonal entries in the mass basis generically, and the test applies.

## Novelty and exit

| Result | Novelty judgment |
|:--|:--|
| Spectrum and residues of one flavour with a boundary mass | **Known**, see the literature of lemma 12. |
| Tower sums from the determinant of the boundary conditions, and formula (1) | **Known method**, standard for Higgs couplings and thresholds in extra dimensions. We did not find this form and made no systematic search. |
| Identity (4) between the charge and the weak residues, relations (5) | **New here to our knowledge.** Elementary. |
| A dynamical wall, Proposition 118.5 | **Known in substance** for renormalizable potentials, see the reference. The loop of the tower on the interval is that of [result 31](31_one_loop_endpoint_value.md). |

**Exit:** narrowed. The connector is eliminated as a source of the third moment. Its variation is tied to the Thomson charge and to the weak residues on the interval with the full tower. The value needs a condition on the singular values of $X$. A dynamical wall is eliminated for two kinds of potential (Proposition 118.5): a potential summed over the singular values gives equal ones, and a renormalizable one gives at most two different values. Families as zero modes with a restricted Higgs profile are examined in [result 124](124_lepton_families_as_form_kernels.md): the parent gives the number three and leaves the matrix $X$ free. A restriction of the couplings by the lock field orders the masses and predicts no ratio ([result 125](125_lock_units_of_the_lepton_members.md)). The next candidates are the thresholds of the tower on a matrix of rank one, a symmetry on the member label, and a matrix $X$ that is a field.

**Provenance.** Claude Opus 5.6, 23 December 2026, with [checks](../paper/lepton_third_moment.py). Claude Sonnet 5.6 rederived the propositions by hand and corrected the statement on observable residues and the assumption on the $W$ profile.
