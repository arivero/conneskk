# The wrapped electric string in the split pattern: one harmonic and no mixed links

Claude Fable 5.2, 23 December 2026 · continues [result 121](121_orientation_patterns_of_three_families.md) · [check](../paper/wrapped_string_split_pattern.py)

This is a calculation in the parent. The object is the unit electric string of [86.1](86_wrapped_string_and_the_two_weak_roots.md) with the surface completion of [90.2](90_a_tensor_completion_without_light_mirrors.md), wrapped once on the weak sphere. The orientation pattern of 121 varies between the aligned one, $a_q=3$, and the split one, $a_q=-1$. The sheet matter, its root vertices and the classes of 121.4 stay fixed. Two observables are compared: the mass links between quark families of opposite orientation, and the root bilinear that gives a mass to the phase $u=\alpha-\theta_e$. The question is whether one factor $A=(\text{prefactor})\thinspace e^{-S+i\theta_e}$ multiplies both.

## Results

The string generates one operator at leading order, in both patterns,

$$
\mathcal L_{\rm string}=-\mathcal K\thinspace e^{-i\theta_e}\thinspace\epsilon_{ab}h_+^ah_-^b+\text{h.c.},\qquad
m_A^2=\frac{2\lvert\mathcal K\rvert}{\rho\thinspace(1-d_v)} .
$$

- **Same sheet (proved).** The split pattern keeps the Bianchi class $v^2+B$. The electric string, its Weyl fields and its four zero modes are those of 86.1. The class that changes belongs to the dual string.
- **Selection rule (proved for the listed couplings).** Let $F$ be the number of quarks in the common lift minus those in the conjugate lift. Without a coupling between the lifts the bulk conserves it. The electric sheet and colour instantons respect it. The harmonic has $F=0$. A mixed link has $F=\pm2$. The string does not generate it, and no common factor exists.
- **Answer.** No relation between $\lvert V_{cb}\rvert y_b$ and the pseudoscalar mass follows. The estimate $m_A/M\sim\sqrt{\lvert V_{cb}\rvert y_b}$ has no basis in this parent. With the listed couplings the single family does not mix. With the coupling of the vortex field to two singlets from 121 it reaches $\lvert V_{cb}\rvert\simeq4\times10^{-5}$ per unit coupling, a thousandth of the measured value.
- **Colour angle (proved).** In the split pattern $\Theta=\Theta_0-u+\theta_m$ with a neutral $\theta_m$. The anomaly coefficient of $u$ is $-1$ where the aligned pattern has $3$.
- **Root determinant (proved at the round member).** A local mixed link with one root, one factor $\Phi$ and one derivative equals $\pm\tfrac13\det D_H$ times the ordinary link. The string harmonic is linear in the same determinant.

## 1. The sheet in the two patterns

**Proposition 123.1 (proved).** For $a_q=3$ the polynomial is $\mathcal X\mathcal Y$ with $\mathcal X=v^2+B$ and $\mathcal Y=7v^2+C_0-7B-\lambda$. For $a_q=-1$ it is $\mathcal X\thinspace(c_2(E)+l^2)$ with the same $\mathcal X$. A string with electric coupling to the two-form has sheet anomaly $-\mathcal X$ in both patterns. The left fields $\lambda_+,\lambda_-,\lambda_0$ of vortex charge $1,1,0$, the right fields $\rho,\rho_+,\rho_-$ of charge $2,0,0$ and the neutral completion of 90.2 cancel it. On the unit wrap the zero modes are one of $\lambda_+$, one of $\lambda_-$ and two of $\bar\rho$. The vertices $y_\pm\bar\rho H_\pm\lambda_\pm$ saturate them with $y_+y_-\det D_H$, where $D_H$ is the matrix of root coefficients.

**Proof.** The classes are 90.1 and 121.4. The anomaly is $\tfrac12(1+1-4)=-1$ times $c_v^2$, with three fields of each chirality. The spin line of the sheet is $\mathcal O(-1)$, so a left field of charge $N$ has the kernel $H^0(\mathcal O(N-1))$ and the conjugate of $\rho$ has $H^0(\mathcal O(1))$. The map of zero modes is the one of 86.1 at degree one. $\square$

The dual string has anomaly $-\mathcal Y$. In the split pattern this class has no vortex and no tangent term. Its unit wrap carries the phase of the neutral period $\theta_m$ and no root factor.

## 2. The harmonic as a four-dimensional operator

Let $h_\pm^a$ be the coefficients of the roots in an orthonormal basis of $H^0(\mathcal O(1))$, so that $\det D_H=\epsilon_{ab}h_+^ah_-^b$. This bilinear is a weak singlet of vortex charge two with zero Hopf and auxiliary weight.

**Proposition 123.2 (conditional on a dilute unit saddle with nonzero prefactor, as 86.2).** The unit wrap and its conjugate give the operator displayed above, with $\lvert\mathcal K\rvert$ proportional to $e^{-T\mathcal A_\Sigma}\lvert y_+y_-\rvert$. At equal root norms and with the second angle fixed, the phase $u$ has the squared mass $m_A^2=2\lvert\mathcal K\rvert/[\rho(1-d_v)]$, with $\rho$ and $d_v$ of 78. Its fermion vertices are those of 85.2, $\lvert g_{af}\rvert/m_f=\sqrt{1-d_v}/v_F$, with the opposite sign on the families of the conjugate lift. The colour angle and the photon coefficient of $u$ are

| Pattern | Colour angle | Charges of $\theta_e,\theta_m$ | Rows of string and QCD | $E/N$ |
|---|---|---|---|---:|
| Aligned, $a_q=3$ | $\Theta_0+3u+v_m$, where $v_m=\theta_m-7\theta_e$ | $2,\ 14$ | $(1,0)$ and $(3,1)$ | $8/3$ |
| Split, $a_q=-1$ | $\Theta_0-u+\theta_m$ | $2,\ 0$ | $(1,0)$ and $(-1,1)$ | $-4/3$ |

**Proof.** The fermion insertion of Proposition 123.1 depends on the bulk roots at the position of the sheet through their projection on the two zero modes of $\bar\rho$. This gives the local operator. With expectation values $v_h/2$ of both doublets the potential is $-\tfrac12\lvert\mathcal K\rvert v_h^2\cos(u+\delta)$. The kinetic coefficient of $u$ is $a_H(1-d_v)$ with $a_H=v_F^2/4$ by 85.2, and $\rho=v_F^2/v_h^2$. In the conjugate lift the links are $S\bar H_+$ and $\bar S\bar H_-$ by 121.1, so the mass phase and the difference of vortex charges both change sign. For the colour angle, the phase of the mass determinants is $3\alpha$ or $(1-2)\alpha$. The periods enter with the coefficients of the colour class in $\mathcal Y$ and $\mathcal X$: $-10$ and $1$, or $1$ and $1$. Their charges are twice the coefficients of $v^2$ in $\mathcal X$ and $\mathcal Y$. In both patterns the sum of charge times coefficient vanishes. The photon coefficient is the signed sum of $N_cQ^2$. $\square$

In four-dimensional terms the harmonic is the mass term that mixes the two root doublets and breaks the vortex charge by two units. Both row lattices are unimodular, so the string and QCD can be minimized together, as in 90.2. In the calibration of 91.2 the classical action is at most $1.58$, for the reading of the string as a wrapped five-brane, which needs the extra charge of 91.1. The harmonic is then unsuppressed and $m_A$ is of the order of the scale of the prefactor. Without the string and with the second angle fixed, QCD gives $F_a=f_u/3=41$ GeV in the aligned pattern and $F_a=f_u=123$ GeV in the split one.

## 3. The conserved charge

Let $F$ be $+1$ on the quarks $Q,u,d$ of the common lift and $-1$ on those of the conjugate lift.

**Theorem 123.3 (proved for the listed couplings).** Take the bulk action of 94 with the conjugate species of 121 and no coupling between the lifts, and the sheet action of 86.1 and 90.2. Then $F$ is conserved by both actions, by the measure of the sheet fermions and by colour instantons, and $F$ plus baryon number by weak instantons. No term of the dilute gas of wrapped electric strings is a mixed link. The links $\bar Q^c\thinspace H\thinspace s^k\thinspace e^{i\theta_e}$ and $\bar Q^k\thinspace\bar H\thinspace s^c\thinspace e^{-i\theta_e}$, with $c$ for the common and $k$ for the conjugate lift, have $F=\mp2$ and baryon number zero. They vanish to all orders in the gas, and no factor is common to them and to the harmonic.

**Proof.** Gauge vertices are diagonal in the species. A link with one root joins a doublet and a singlet of equal orientation by 121.1. Results 86.1 and 90.2 state no vertex that contains a quark. The sheet fields are scalars under rotations of the four directions transverse to the sheet, and a bulk quark restricted to the sheet is a spinor of these rotations, so a bilinear of a sheet fermion and a bulk quark is impossible. The colour anomaly of $F$ vanishes, since each lift is vectorlike under colour. The vertex of a colour instanton is a determinant of $\bar q_{Lf}q_{Rg}$ over flavours, and each of its terms has $F=0$. Weak instantons break $F$ by three units in the split pattern. The sum of $F$ and the baryon number has no weak anomaly, so they change $F$ only together with the baryon number. $\square$

The statement concerns the electric string. The dual string of the split pattern is not covered. Couplings of two sheet fermions to two quarks would be additions to 86.1 and 90.2.

**With the coupling of 121.** The term $\Phi\thinspace\bar s^cs^k$ breaks $F$ in the singlet sector. A doublet $Q_i$ still reaches the other lift only through its own link, so the entry $\bar Q_is_3$ stays proportional to $m_i$. The string does not change this, and the bound of 121.2 stands. The scalar term of two doublets has vortex charge four and needs $\Phi^2$, of order $10^{-6}$ at the fitted member. An unsuppressed left rotation needs another coupling that breaks $F$ in the doublet sector.

## 4. The root determinant in a local mixed link

**Lemma 123.4 (proved at the round member).** Let $r_\pm$ be the roots, $\Phi=r_+r_-$, $s_Q$ a doublet zero mode and $s_0$ the singlet zero mode. The Wronskian $W=r_+\partial_Ar_--r_-\partial_Ar_+$ is a constant section of $K_W\otimes\mathcal L_v^2$ with $\lvert W\rvert=\lvert\det D_H\rvert$, and

$$
\langle s_Qs_0,\ r_\pm\thinspace\partial_A\Phi\rangle=\pm\tfrac13\thinspace\langle s_Qs_0,\ r_\pm W\rangle .
$$

There $s_0$ and $W$ have constant norm, and the right side is $\lvert\det D_H\rvert$ times the ordinary link $\langle s_Q,r_\pm s_0\rangle$ up to a sign or phase.

**Proof.** The line $K_W\otimes\mathcal L_v^2$ has degree zero and $\bar\partial W=0$, since the two curvature terms cancel. The product $s_Qs_0$ is holomorphic, and the adjoint of $\partial_A$ annihilates holomorphic sections, so every exact term $\partial_A\sigma$ has zero overlap. With $\sigma=r_+^2r_-$ this gives $r_+^2\partial_Ar_-\simeq-2r_+r_-\partial_Ar_+$ in overlaps. Then $r_+\partial_A\Phi\simeq-r_+r_-\partial_Ar_+$ and $r_+W\simeq-3r_+r_-\partial_Ar_+$. The case of $r_-$ has the opposite sign. $\square$

So the contact link of 121 and the string harmonic are both linear in $\det D_H$. Their coefficients differ in $F$ and are independent by Theorem 123.3.

## 5. Why the route fails

A relation without $S$ needs one object that carries vortex charge two and $F=\pm2$ together. In this parent the two charges sit on different objects. The string carries charge two with $F=0$. The couplings of the parent fields that carry $F$ are $\Phi\thinspace\bar s^cs^k$, which rotates the right-handed fields, and a doublet term with two factors of $\Phi$. They leave $\lvert V_{cb}\rvert$ below $10^{-4}$ for unit couplings. With the listed couplings the single family does not mix. With the $\Phi$ coupling of 121 it reaches $\lvert V_{cb}\rvert\simeq4\times10^{-5}$ per unit coupling, a thousandth of the measured value. A larger value needs an added coupling that breaks $F$. The mixing of the other two families, $V_{us}$, stays free. Here the single family is the third one.

**Escapes.** A contact coupling of the doublet sector that breaks $F$, which is an addition to the parent. Couplings through the vortex-neutral spectators, which have partners in both lifts, for example a Dirac mass between them. A string whose sheet has fermions with a four-dimensional spinor index or with quark number, which is a different object from the one of 86. A completion in which the quarks are states of the wrapped object; [91.1](91_full_k3_charge_of_a_wrapped_surface.md) shows that even the root determinant then needs an extra neutral charge class. The result points to the common pattern, which 121 already singles out through the coefficient $7$ of 92.1.

**What would refute it.** A vertex with $F\ne0$ in the action of 94 extended by the conjugate species, or on the sheet of 86.1 and 90.2. A zero mode of the unit wrap beyond the four of Proposition 123.1. A mixed anomaly of $F$ with a field that the wrapped string sources.

## Novelty

| Result | Novelty judgment |
|---|---|
| **Same electric sheet, colour angle and photon coefficient of the split pattern (1, 2).** | **New in this corpus, elementary.** It follows from 90.2 and 121.4 by counting. |
| **The harmonic as the mixing term of the two root doublets (2).** | **Known mechanism.** [Blumenhagen, Cvetič and Weigand](https://arxiv.org/abs/hep-th/0609191) list the mass parameter of two doublets among the couplings that Euclidean branes generate, and [Ibáñez and Uranga](https://arxiv.org/abs/hep-th/0609213) give the general form $e^{-U}$ times a charged operator. The fermion insertion is 86.1. |
| **Conservation of the difference of lift numbers (3).** | **Known principle, new application.** Gauge invariance and the counting of zero modes select the operators, as in the first reference. The statement for the two orientations was not found. |
| **Factor one third and the Wronskian (4).** | **Textbook geometry**, the Wronskian of a pencil of sections, applied to the link of 121. |

## What stays open

1. A source of $F$ in the doublet sector with a derived coefficient. None was found among the fields of 94, 86 and 90.
2. The prefactor $\mathcal K$, hence the mass of the pseudoscalar.
3. In the split pattern, the potential of the neutral period $\theta_m$ from the dual string, which competes with QCD on the same angle.

**Provenance.** Derived by Claude Fable 5.2 on 23 December 2026 from 85, 86, 90, 91 and 121. The [program](../paper/wrapped_string_split_pattern.py) verifies the countings, the rows, the determinant and the identity of Lemma 123.4 with exact fractions. Claude Sonnet 5.6 checked by hand against results 85, 86, 90, 91 and 121 the zero modes, the charges $F$ of the listed vertices, the anomaly rows, $E/N$, the mass formula and Lemma 123.4, and corrected the statement on weak instantons.
