# A lower bound for the weak angle from the coordinates of the internal space

This is a kinematic result on gauge kinetic terms, for the normalization question of [T18](../STRATEGY.md). It continues [lemma 47](../lemmas/47_berger_sphere_coupling_normalization.md). Suppose that a weak doublet, or a colour triplet, of functions on an internal space serves as a coordinate on the orbits of the gauge group, in the sense defined below. Then the ratio of the couplings has a lower bound that depends only on the hypercharge of this multiplet. For the quantum numbers of the Higgs doublet the bound is $\sin^2\theta_W\ge\frac14$ at the scale of the space. It holds for every invariant metric and every invariant weight, as long as the kinetic terms are the norms of the Killing fields. The same bound holds for couplings induced by the states of a single rotor, with no reference to gravity.

## The bound

Let $M$ be a compact manifold on which $SU(N)\times U(1)$ acts by isometries. The second factor is hypercharge. Let $K_A$ be the Killing fields of generators with $\operatorname{tr}T_AT_B=\frac12\delta_{AB}$ in the fundamental representation, and $K_Y$ the field of hypercharge. Let $\mu\gt0$ be an invariant density. It contains the volume and possible warp factors. The [kinetic terms](../lemmas/47_berger_sphere_coupling_normalization.md#setting) are

$$
 \frac1{g_N^2}=c\int_M\mu\thinspace\lvert K_A\rvert^2,\qquad
 \frac1{g_Y^2}=c\int_M\mu\thinspace\lvert K_Y\rvert^2 .
$$

**Definition.** A multiplet of $N$ functions $z:M\to\mathbb C^N$ in the fundamental representation, with $\lvert z\rvert=1$ and hypercharge $Y_N\ne0$, *coordinatizes the orbits* if every generator of $su(N)\oplus u(1)$ that annihilates $z(x)$ vanishes as a vector at $x$. Every orbit is then a covering of $S^{2N-1}$ by the map $z$. This sphere is simply connected, so the orbit is the sphere itself.

**Theorem 119.1.** If such a multiplet exists, then

$$
 \frac{g_Y^2}{g_N^2}\ \ge\ \frac{1}{2N(N+1)\thinspace Y_N^2} .                                              \tag{1}
$$

Equality is approached only if, in the mean with weight $\mu$, the base $\mathbb{CP}^{N-1}$ of the orbits becomes small against the length of the fibre.

**Proof.** The field $K_Y$ has no zeros, since it changes the phase of $z$. Put $A=g(K_Y,\cdot)/\lvert K_Y\rvert^2$. This is an invariant one-form with $A(K_Y)=1$. The form $\alpha=\operatorname{Im}\bar z\cdot dz$ has $\alpha(K_T)=\bar z\thinspace Tz$ and $\alpha(K_Y)=Y_N$. Hence $\beta=A-\alpha/Y_N$ is invariant and $\beta(K_Y)=0$. At a point $x$ the map $T\mapsto\beta(K_T)$ is linear on $su(N)$ and invariant under the stabilizer of $x$, which contains the group $U(N-1)$ that fixes $z(x)$. The only invariant element of $su(N)$ is $Z=z\bar z^{\mathsf T}-\frac1N$, so $\beta(K_T)=b\operatorname{tr}(TZ)$. The generator $Z-(1-\frac1N)Y/Y_N$ annihilates $z$, so it vanishes at $x$. This gives $\beta(K_Z)=0$ and $b=0$. Therefore

$$
 A(K_T)=\frac{\bar z\thinspace Tz}{Y_N},\qquad
 \sum_A\lvert K_A\rvert^2\ \ge\ \lvert K_Y\rvert^2\sum_AA(K_A)^2
 =\frac{\lvert K_Y\rvert^2}{Y_N^2}\cdot\frac12\Big(1-\frac1N\Big),
$$

since $\sum_A(\operatorname{tr}T_AZ)^2=\frac12\operatorname{tr}Z^2$. Integrate and divide by the number $N^2-1$ of generators. The difference is the horizontal part of the fields $K_A$. $\square$

The inequality holds at every point of $M$. The metric may vary over the space of orbits, and the length of the hypercharge circle may vary too. On the Berger five-sphere (1) is the limit of a long fibre in Corollary 47.2.

**Corollary 119.2.** For a weak doublet of hypercharge $Y_D$ and a colour triplet of hypercharge $Y_T$

$$
 \tan^2\theta_W=\frac{g_Y^2}{g_2^2}\ge\frac1{12\thinspace Y_D^2},\qquad
 \frac{g_Y^2}{g_3^2}\ge\frac1{24\thinspace Y_T^2} .                                                             \tag{2}
$$

For $Y_D=\frac12$ this is $\sin^2\theta_W\ge\frac14$. The round $S^3$ has $\frac12$. The multiplet may carry further labels if each of its values is a product of a vector in $\mathbb C^N$ and a vector in the other space. The proof then applies to the first factor. This is the case for the functions $z_av_i$ on the [circle bundles of lemma 32](../lemmas/32_witten_spaces_hypercharge_quotient.md) over $\mathbb{CP}^2\times S^2$, which give both bounds with the hypercharge of $(\mathbf3,\mathbf2)$. For general values the bounds fail. On the group manifold $SU(3)$ the first two columns form a $(\mathbf3,\mathbf2)$ of functions, and invariant metrics exist with arbitrarily small $g_Y^2/g_2^2$.

**Two spheres.** Let $SU(2)\times SU(3)\times U(1)$ act on orbits $S^3\times S^5$ with coordinates of hypercharges $Y_D$ and $Y_T$. Now hypercharge rotates both spheres and (2) does not apply to each of them. The same argument for the two commuting phases gives

$$
 \frac1{g_Y}\ \le\ \frac{2\sqrt3\thinspace\lvert Y_D\rvert}{g_2}+\frac{2\sqrt6\thinspace\lvert Y_T\rvert}{g_3} .                   \tag{3}
$$

*Proof.* Let $\partial_D,\partial_T$ rotate the phases of the two multiplets, so $K_Y=Y_D\partial_D+Y_T\partial_T$ and $\lvert K_Y\rvert\le\lvert Y_D\rvert\lvert\partial_D\rvert+\lvert Y_T\rvert\lvert\partial_T\rvert$. Both fields commute with the group. For nonzero $Y_D$ and $Y_T$ every invariant metric on $S^3\times S^5$ is invariant under each phase separately, so they are Killing fields. The proof of the theorem applies to each group with its own phase rotation. It gives $c\int\mu\lvert\partial_D\rvert^2\le12/g_2^2$ and $c\int\mu\lvert\partial_T\rvert^2\le24/g_3^2$. The triangle inequality in the space of square-integrable functions finishes the argument. $\square$

## Couplings induced by heavy multiplets

A compact space is not needed for (1). Let heavy fields at some scale induce the gauge kinetic terms, $1/g_a^2=\sum_i\kappa_i\thinspace t_a^i$ with weights $\kappa_i\ge0$ and the trace $t_a^i$ of the squared generator in multiplet $i$. The states of one rotor at a lattice site are an example. They are functions on an orbit.

**Proposition 119.3.** Let every heavy multiplet with $\kappa_i\gt0$ and nonzero hypercharge transform as harmonic polynomials of bidegree $(p,q)$ in the coordinates $z,\bar z$ of $S^{2N-1}$, with hypercharge $(p-q)Y_N$. Then (1) holds, with strict inequality.

**Proof.** Such a multiplet has the quadratic Casimir $\frac12\big[p^2+q^2-(p-q)^2/N+(N-1)(p+q)\big]$. The ratio of the traces of $T_A^2$ and $Y^2$ is the Casimir divided by $(N^2-1)(p-q)^2Y_N^2$. Since $p^2+q^2\ge(p-q)^2$, the Casimir exceeds $\frac12(p-q)^2(1-\frac1N)$. This gives (1) for one multiplet, and for sums with positive weights. Neutral multiplets add to $1/g_N^2$ only. $\square$

Fields that are no functions of one set of coordinates can lower the ratio. A singlet of hypercharge one contributes to $1/g_Y^2$ alone. States of several sites lie outside the hypothesis as well. The antisymmetric product of two doublets at different sites is a weak singlet with charge, and it adds to $1/g_Y^2$ only.

## Comparison with the measured couplings

Take kinetic terms from the norms of the Killing fields alone. Exclude additional local terms, contributions of a flux that supports the geometry, and threshold corrections. Run the measured couplings with the one-loop coefficients of the Standard Model up to the scale of the space.

| Coordinates | Bound | The measured couplings satisfy it |
|:--|:--|:--|
| $(\mathbf1,\mathbf2)$, $Y=\frac12$ | $\sin^2\theta_W\ge\frac14$ | above $3.7$ TeV |
| $(\mathbf3,\mathbf1)$, $Y=\frac23$ | $g_Y^2/g_3^2\ge\frac3{32}$ | above $0.17$ TeV |
| $(\mathbf3,\mathbf1)$, $Y=\frac13$ | $g_Y^2/g_3^2\ge\frac38$ | above $1.2\times10^{10}$ GeV |
| products $(\mathbf3,\mathbf2)$, $Y=\frac16$ | $\sin^2\theta_W\ge\frac34$ | at no scale below the Planck mass |
| products $(\mathbf3,\mathbf2)$, $Y=\frac56$ | $\sin^2\theta_W\ge\frac3{28}$ and $g_Y^2/g_3^2\ge\frac3{50}$ | at all scales above $M_Z$ |

* **The Higgs doublet as a coordinate** requires, under these conditions, a scale above $3.7$ TeV. The running angle reaches $0.47$ at the Planck mass. Up to that mass it stays below the value $\frac12$ of the round sphere, so the base is smaller relative to the fibre than in the round metric.
* **Circle bundles over $\mathbb{CP}^2\times S^2$** whose functions of lowest charge have the hypercharge $\frac16$ of the quark doublet do not reproduce the measured couplings under these conditions. The hypercharge $\frac56$ is allowed.
* **The value of the angle** is not fixed by the bound. A model has to fix the ratio of the base to the fibre, or the scale at which the base collapses. The proximity of $3.7$ TeV to $4\pi v=3.1$ TeV is noted without an explanation.

The number $\frac14$ also follows from an $SU(3)$ that contains the electroweak group, broken at a [few TeV](https://arxiv.org/abs/hep-ph/0201148). There it is an exact relation of an embedding. Here it is the boundary of a region.

## Prior work and novelty

| Result | Novelty judgment |
|:--|:--|
| Couplings as norms of Killing fields, the deformed three-sphere | **Known.** [Weinberg](https://doi.org/10.1016/0370-2693(83)91281-9), not read for this note. [Hu and Shen](https://doi.org/10.1016/0370-2693(86)91396-1) and [Niemi and Slizovskiy](https://arxiv.org/abs/1004.0212), whose formula $(\xi^2+2)/(4\xi^2+2)$ tends to $\frac14$ for a long fibre. Ratios for homogeneous spaces: [Bailin and Love](https://doi.org/10.1016/0370-2693(84)91730-1), known here by title. |
| Theorem 119.1 for every invariant metric and weight, inequality (3), Proposition 119.3 | **New here to our knowledge.** The proof is elementary. The search was short. |
| The table of scales | **New application** of one-loop running, [computed here](../paper/weak_angle_floor.py). |

**What stays open.** A dynamical reason for a collapsed base at a few TeV, the contribution of other bulk fields to the kinetic terms, thresholds of the tower, and a chiral spectrum on a space with these coordinates.
