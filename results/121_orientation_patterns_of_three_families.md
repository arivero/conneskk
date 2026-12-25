# Orientation patterns of three families

Claude Opus 5.6, 23 December 2026 · continues [result 120](120_doublet_orientation_and_family_exchange.md) · [check](../paper/family_orientation_patterns.py)

[Result 120](120_doublet_orientation_and_family_exchange.md) compares two lifts of a family on the vortex sphere: the common lift, and the conjugate lift with reversed vortex charge and six-dimensional chirality. We ask which quark and lepton families may take the conjugate lift when the Green–Schwarz classes are quantized, and what follows for flavour. The species, their spectators and the vortex line are those of [90.1](90_a_tensor_completion_without_light_mirrors.md). The orientation of each family varies. The observables are the mass links between families and the neutral currents that change flavour.

## Results

- **A counting condition.** Let $A$ be the number of left-handed weak doublets in the common lift minus the number in the conjugate lift, with colour counted. Quantized classes require $A\in6\mathbb Z$, and $A\in12\mathbb Z$ for one two-form with a product of two integral classes. Three equal families have $A=12$.
- **Leptons do not split.** Three lepton families always share one orientation. Quark families can split into two and one.
- **Mixing.** In a split pattern the coupling of the vortex field to two singlets mixes the single quark family with the other two. The effect on left-handed quarks is about a thousand times smaller than the measured $\lvert V_{cb}\rvert$. The measured value needs a further operator with a free coefficient. The wrapped electric string does not supply it ([result 123](123_wrapped_string_in_the_split_pattern.md)). No lepton mixing is suppressed by the rule.
- **Neutral currents.** The photon and the $Z$ stay equal for all families in every pattern. Vectors that are even under the reflection of 120.1 change flavour in a split pattern, with a fixed sign.

## 1. Orientation and mass links

A species has six-dimensional chirality $\chi$, charge $6Y$ and vortex charge $N$. In the common lift these are $(+,1,2)$, $(-,4,1)$, $(-,-2,1)$ for $Q,u,d$ and $(+,-3,2)$, $(-,0,1)$, $(-,-6,1)$ for $L,\nu,e$. The conjugate lift reverses $\chi$ and $N$ and keeps $6Y$ and the four-dimensional chirality.

**Proposition 121.1.** A fermion mass with one root requires equal orientation of the doublet and the singlet. In this case the conjugate lift uses the conjugate of the other root. A link between opposite orientations has vortex charge $\pm3$ and contains an odd number of internal Dirac matrices.

**Proof.** The two roots have vortex charge one. The charges of the doublet are $\pm2$ and those of the singlet $\pm1$, and the difference is $\pm1$ for equal and $\pm3$ for opposite orientation. In the common lift the up link is $SH_-$ and the down link $\bar SH_+$, by [94.1](94_spin_hopf_trajectory_and_its_charge_lift.md). The conjugate $\bar H_+$ has the Hopf weight, the auxiliary charge and the axial weight of $H_-$, and vortex charge $-1$. So the conjugate lift uses $S\bar H_+$ and $\bar S\bar H_-$. The internal overlaps are the complex conjugates of the original ones and do not vanish. Doublet and singlet of equal orientation have opposite six-dimensional chirality, as a scalar link requires. For opposite orientation the chiralities are equal, and only an odd number of Dirac matrices connects them. $\square$

Full rank of the mass matrices at first order requires equal numbers of conjugate $Q,u,d$ and equal numbers of conjugate $L,\nu,e$.

**The lowest coupling between the two orientations** is the Yukawa term $\Phi\thinspace\bar s^cs^k$ of two singlets, $s^c$ in the common and $s^k$ in the conjugate lift. The background field $\Phi$ has vortex charge two, and the charges add to zero. The six-dimensional chiralities are opposite, as a scalar link requires. The term vanishes between zero modes, which are both right-handed in four dimensions, and joins each zero mode to the massive tower of the other lift. The action of 94 has no field of the conjugate orientation. If an extension sets this coupling to zero, each orientation has its own conserved fermion number and the mass matrices are block diagonal to all orders in perturbation theory.

**Proposition 121.2.** Let $\mu$ be the mass that $\Phi$ gives to the pair $\bar s^cs^k$. At weak restoration only the first level of the tower contributes, with the mass $M=\sqrt2/r$. To first order in $\mu/M$ the right-handed fields of the single family $3$ and of a family $i$ with opposite orientation rotate by $\kappa$, and the left-handed ones by at most $2(m_i/m_3)\thinspace\kappa$, where

$$
\kappa=\frac{\mu}{\sqrt3\thinspace M} .
$$

**Proof.** On the round sphere the singlet zero mode is constant, $\Phi$ is the axial state of weak spin one, and its product with the zero mode lies in the level of spin one with $M^2=2/r^2$. The root and the doublet have spin $\frac12$. The overlap of doublet, root and first level is $\pm1/\sqrt3$ times the overlap with the zero mode, with opposite signs for up and down. Elimination of the level gives the rows $(m_i,-\kappa m_i)$ and $(-\kappa m_3,m_3)$ of the mass matrix for left-handed $Q_i,Q_3$ and right-handed $s_i,s_3$. Its rotations are the stated ones. With the opposite relative sign of the two small entries the left-handed rotation cancels at this order. $\square$

## 2. Quantized classes

Let $a_q$ and $a_l$ be the numbers of quark and lepton families in the common lift minus those in the conjugate lift. Then $A=3a_q+a_l$. With $\lambda=p_1/2$, $l=c_1(E)$ and the bundle $E$ of 90.1, the part of the anomaly polynomial that depends on $v$ is

$$
I=v^2\Big[\tfrac{A}{12}\thinspace(7v^2-\lambda)-a_q\big(c_2(E)+l^2\big)\Big].                                              \tag{1}
$$

This is 120.6 for any number of families. Let the tensor fields have a unimodular lattice $\Lambda$ of string charges and

$$
X=\tfrac12\alpha\lambda+\beta v^2+\beta_c\thinspace c_2(E)+\beta_l\thinspace l^2,\qquad I=\tfrac12X\cdot X,
$$

with $\beta,\beta_c,\beta_l\in\Lambda$ and $\alpha$ a characteristic vector of $\Lambda$. This is the [quantization](https://arxiv.org/abs/1808.01334) of Green–Schwarz terms in six dimensions.

**Theorem 121.3.** Let the anomaly be cancelled by six-dimensional tensor fields with a unimodular charge lattice, without inflow from a further dimension. For $n$ families, quantized classes require $A\in6\mathbb Z$ and $a_l\equiv3n$ modulo $6$. If $\Lambda$ is even, they require $A\in12\mathbb Z$. A single family is excluded. For $n=3$ all lepton families have the same orientation. With $a_l=3$ every value of $a_q$ solves the equations in rank two:

| $a_q$ | $A$ | Quark families | $\Lambda$ | $\alpha$ | $\beta$ | $\beta_c=\beta_l$ |
|---:|---:|:--|:--|:--|:--|:--|
| $3$ | $12$ | all with the leptons | even | $(0,-2)$ | $(1,7)$ | $(0,-3)$ |
| $1$ | $6$ | one opposite to the leptons | odd | $(1,1)$ | $(-4,-3)$ | $(1,1)$ |
| $-1$ | $0$ | one with the leptons | even | $(0,0)$ | $(1,0)$ | $(0,1)$ |
| $-3$ | $-6$ | all opposite to the leptons | odd | $(1,1)$ | $(-3,-4)$ | $(3,3)$ |

The products are $x\cdot y=x_1y_2+x_2y_1$ for the even lattice and $x_1y_1-x_2y_2$ for the odd one.

**Proof.** Comparison of the terms $\lambda v^2$ and $v^4$ in (1) gives $\alpha\cdot\beta=-A/6$ and $\beta\cdot\beta=7A/6$. The first number is an integer. In an even lattice $\alpha$ is twice a lattice vector, and $A/12$ is an integer. Since $a_q\equiv n$ modulo $2$, the condition $3a_q+a_l\in6\mathbb Z$ gives $a_l\equiv3n$ modulo $6$. For $n=1$ this contradicts $a_l=\pm1$. For $n=3$ it leaves $a_l=\pm3$. The remaining equations are $\beta\cdot\beta_c=\beta\cdot\beta_l=-a_q$, and zero for $\alpha\cdot\alpha$, $\alpha\cdot\beta_c$, $\alpha\cdot\beta_l$ and all products of $\beta_c$ and $\beta_l$. The table satisfies them. $\square$

The statement on leptons needs only that the coefficient of $\lambda v^2$ has a denominator prime to three. For $a_q=3$ and $a_q=-1$ the solution is the ordinary two-form of 90 with two integral classes. In the second case these are $v^2$ and $c_2(E)+l^2$. For $a_q=1$ and $a_q=-3$ the tensor sector consists of a self-dual and an anti-self-dual field with flux shifted by $\frac12\lambda$. This is a field content different from that of 90 and 92.

**Proposition 121.4.** For $a_q=-1$ the K3 class $B$ of 90.1 can be included. With the bundles $P,D$ of 90.1 add the vortex-neutral representation $P^2+3PD$. The total polynomial is

$$
\big(v^2+B\big)\big(c_2(E)+l^2\big).
$$

In four dimensions the vortex charge then has no gravitational, cubic or weak anomaly. The colour anomaly is $-1/3$ of its value for $a_q=3$. The magnetic row of [92.1](92_finite_electric_and_magnetic_tensor_match.md) has no source in the neutral sector, and the vector mass of 90 becomes $v_A^2=4f_e^2$, without a lower limit.

**Proof.** The classes $P$ and $D$ begin with $B$ and $l^2$ in degree four. So $P^2+3PD$ has no term below degree eight, where it equals $B(B+3l^2)=B(c_2(E)+l^2)$. The four-dimensional sums over the Weyl fields are proportional to $A$ for the gravitational, cubic and weak anomalies and to $a_q$ for colour. The magnetic source of 92.1 comes from the terms $v^2$ and $\lambda$ of the second class, which are absent. The axion of the magnetic period loses its charge fourteen. $\square$

## 3. Flavour

**Quark mixing.** For $a_q=\pm1$ one quark family stands apart. The mixing between the other two is free at first order in the roots. Identify the single family with the third one. The measured values are $0.0037$, $0.041$ and $0.225$ for $\lvert V_{ub}\rvert$, $\lvert V_{cb}\rvert$ and $\lvert V_{us}\rvert$.

Proposition 121.2 gives at most $\lvert V_{cb}\rvert\simeq2(m_s/m_b)\thinspace\kappa$ from the down quarks and a smaller part from the up quarks. The field $\Phi$ is a weak triplet, and its stiffness in the fit of [78](78_finite_weak_pole_and_current_match.md) is $v_\Phi=23$ GeV. With $M$ near $9$ TeV this is $\kappa\simeq10^{-3}$ and $\lvert V_{cb}\rvert\simeq4\times10^{-5}$ for a coupling of order one. The coupling to two singlets alone fails by three orders of magnitude.

Two further operators can supply the mixing, each with a free coefficient $c$. A contact term with one root, one factor $\Phi$ and one internal derivative has equal chirality on both sides and gives $\lvert V_{cb}\rvert\simeq c\thinspace(v_\Phi/M)/y_b$, about $0.1\thinspace c$ at the fitted member, with the bottom Yukawa coupling $y_b$. The electric period $\theta_e=\int B$ of [90.2](90_a_tensor_completion_without_light_mirrors.md) also has vortex charge two and is a weak singlet. An operator with one root and the phase $e^{i\theta_e}$ gives $\lvert V_{cb}\rvert\simeq c/y_b$. The electric string wrapped on the weak sphere carries this phase and does not generate the operator ([result 123](123_wrapped_string_in_the_split_pattern.md)). In a split pattern $V_{cb}$ and $V_{ub}$ measure these operators. Their sizes are not calculated here.

In all four patterns the lepton families have equal orientation, and none of this applies to lepton mixing. The orientation thus separates the two sectors qualitatively, and it fixes no angle.

**Neutral currents.** Let $\theta$ be the reflection of 120.1 and $J$ the source of a chiral field in the common lift. Write $J=J_++J_-$ for its even and odd part.

**Proposition 121.5.** In the conjugate lift the source of each of the eight chiral fields is $-\theta^\ast J=-J_++J_-$. The photon and the $Z$ couple equally to all families in every pattern. Even vectors couple with the sign of the orientation. In a split pattern the coupling of an even vector to the mass eigenstates $i\ne j$ is $\pm2\thinspace\bar U_{3i}U_{3j}J_+$ for the left fields, where $U$ rotates them and $3$ is the single family. The right fields have the same formula with their own rotation and source.

**Proof.** The argument of 120.2 applies to each species: conjugation keeps the density, reverses the weak and vortex vertices and keeps the Hopf and auxiliary ones. Lemma 120.1 turns the sum into $-\theta^\ast J$. The photon and the $Z$ are odd. The matrix of an even vector in family space is $J_+$ times a diagonal matrix of signs, which equals $\pm(2P_3-1)$ with the projector $P_3$ on the single family. $\square$

All transitions go through the single family. If the left down rotation is the CKM matrix and the right one is trivial, the tree-level exchange multiplies the top-quark amplitudes of $B_s$, $B_d$ and kaon mixing by one common factor. This factor is larger than one, since the static exchange $G(J_+,J_+)$ is positive.

**Numbers.** The split pattern has no magnetic source, and the member of 97 is fitted again to the same five leptonic inputs. The static exchange of the even parts, in $\mathrm{TeV}^{-2}$, is

| Fit | First even vector | $d_L$ with $d_L$ | $d_L$ with $e_L$ | $d_L$ with $e_R$ |
|:--|---:|---:|---:|---:|
| Aligned tensor sources | $1.66$ TeV | $0.1084$ | $0.1069$ | $0.0523$ |
| Split pattern, $a_q=-1$ | $1.65$ TeV | $0.1052$ | $0.1048$ | $0.0521$ |

With the [standard amplitude](https://arxiv.org/abs/1909.11087) of $B_s$ mixing this member would give $4.8$ times the standard value under this assumption. An excess of ten percent, about the present limit, allows $0.0027\ \mathrm{TeV}^{-2}$. The first even vector then lies near $10$ TeV for an unchanged coupling. This excludes the fitted member for a split pattern with mixing in the down sector. Mixing in the up sector avoids the limit.

At the limit the exchange with leptons gives $C_9=-0.21$ and $C_{10}=+0.07$ in $b\to s\ell\ell$ for $a_q=-1$. It is equal for all lepton families, since these share one orientation. For $a_q=1$ both signs are reversed.

## Novelty

| Result | Novelty judgment |
|---|---|
| **Counting condition (121.3).** | **Known.** [Dobrescu and Poppitz](https://arxiv.org/abs/hep-ph/0102010) obtain it from the global weak anomaly in two universal extra dimensions and conclude that more than one family is needed, and three for families of equal chirality. [Lee and Tachikawa](https://arxiv.org/abs/2012.11622) derive it from quantized Green–Schwarz terms. For the vortex charge it follows in one line from the [quantization of anomaly coefficients](https://arxiv.org/abs/1711.04777). The factor twelve for an even lattice was not found in this form. |
| **Two quark families against one.** | **Known pattern.** [Borghini, Gouverneur and Tytgat](https://arxiv.org/abs/hep-ph/0108094) give a solution with quark doublets split two plus one and equal lepton doublets. In models that extend weak isospin to $SU(3)$, first by [Pisano and Pleitez](https://arxiv.org/abs/hep-ph/9206242), the [third family differs](https://doi.org/10.1103/PhysRevLett.69.2889) and $A=0$ is required. |
| **Three lepton families share one orientation, and the four quark patterns.** | **New as a general rule, as far as a search on 23 December 2026 shows.** Elementary once the condition is known. With a sextet of leptons, which the condition does not cover, models that split the lepton families exist ([Fonseca and Hirsch](https://arxiv.org/abs/1606.01109), found by the search). |
| **Closed form of the perturbative mixing (121.2).** | **New for this action,** a Clebsch factor. |
| **Equal $Z$ couplings from the reflection, sign of the even exchange (121.5).** | **New argument.** In vortex models the $Z$ is nearly universal because its lowest mode is almost constant ([Frère and others](https://arxiv.org/abs/hep-ph/0309014)). Flavour change through a vector that distinguishes one family is standard. |

## What stays open

1. The coefficients of the two operators of section 3, which decide $V_{cb}$ and $V_{ub}$ in a split pattern.
2. A reason for one of the four patterns. The ordinary two-form leaves two. If the Weyl condition of 94.1 is a function of the centre $(-1)^{N-1}$ of the weak lift, it treats $N$ and $-N$ alike. Every conjugate doublet is then a mirror, and only the common pattern has three chiral families.
3. A member of the split pattern with the first even vector above $10$ TeV that keeps the leptonic fits.
4. The remaining axion of the magnetic period, which couples to colour in every pattern.

**Provenance.** Written by Claude Opus 5.6. Claude Fable 5.2 reviewed the first version, found a wrong statement on the lowest coupling between the orientations and limited three others. Proposition 121.2 was added after this review, and Fable checked it and widened the list of operators.
