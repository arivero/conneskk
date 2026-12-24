# A lower bound for the weak angle from the coordinates of the internal space

This is a kinematic result on gauge kinetic terms, for the normalization question of [T18](../STRATEGY.md). It continues [lemma 47](../lemmas/47_berger_sphere_coupling_normalization.md). Suppose that at every point of an internal space the rotation of hypercharge can be undone by a rotation of the non-abelian gauge groups. Then the hypercharge coupling cannot be small against the others, for every invariant metric and every invariant weight. The bound depends only on the size of the compensating rotation. If a weak doublet with the quantum numbers of the Higgs field serves as the coordinate of the space, it is $\sin^2\theta_W\ge\frac14$ at the scale of the space. The kinetic terms have to be the norms of the Killing fields. The states of single rotors give the same bound with no reference to gravity.

## The bound

Let $M$ be a compact manifold on which a product of simple groups $G_f$ and a $U(1)$ act by isometries. The last factor is hypercharge. Let $K_A$ be the Killing fields of generators with $\operatorname{tr}T_AT_B=\frac12\delta_{AB}$ in the fundamental representation, and $K_Y$ the field of hypercharge. Let $\mu\gt0$ be an invariant density. It contains the volume and possible warp factors. The [kinetic terms](../lemmas/47_berger_sphere_coupling_normalization.md#setting) are

$$
 \frac1{g_f^2}=c\int_M\mu\thinspace\lvert K_A\rvert^2\quad(T_A\in G_f),\qquad
 \frac1{g_Y^2}=c\int_M\mu\thinspace\lvert K_Y\rvert^2 .
$$

**Theorem 119.1.** Suppose that at almost every point $x$

$$
 K_Y(x)=\sum_fK_{T_f(x)}(x)
$$

with generators $T_f(x)$ of $G_f$. Let $\tau_f$ be the supremum of $\operatorname{tr}T_f(x)^2$ and $d_f$ the dimension of $G_f$. Then

$$
 \frac1{g_Y}\ \le\ \sum_f\frac{\sqrt{2d_f\tau_f}}{g_f} .                                                        \tag{1}
$$

If $K_Y$ is linearly independent of the fields of the $G_f$ on an open set, there are invariant metrics with arbitrarily small $g_Y$ at fixed $\mu$ and $g_f$.

**Proof.** For $T=\sum t_AT_A$ in one factor $\sum t_A^2=2\operatorname{tr}T^2$, and Cauchy–Schwarz gives $\lvert K_T\rvert^2\le2\operatorname{tr}T^2\sum_A\lvert K_A\rvert^2$ at every point. The norm of $K_Y$ in the space of square-integrable fields with the weight $c\mu$ is $1/g_Y$. The integral of $\sum_A\lvert K_A\rvert^2$ over one factor is $d_f/g_f^2$. The triangle inequality in this space gives (1). For the second statement let $K$ be the component of $K_Y$ orthogonal to the orbits of the $G_f$, and $\theta=g(K,\cdot)/\lvert K\rvert^2$. This form is invariant, with $\theta(K_Y)=1$ and $\theta(K_A)=0$. Add a large multiple of $\chi\thinspace\theta\otimes\theta$ to the metric, with an invariant cutoff $\chi$. This changes no norm of a field $K_A$. $\square$

The inequality holds point by point before integration. The metric may vary over the space of orbits, and so may the length of the hypercharge circle.

**Corollary 119.2 (one multiplet of coordinates).** Let $N\ge2$ functions $z$ with $\lvert z\rvert=1$ and hypercharge $Y_N$ form the fundamental representation of $SU(N)$. Suppose that every generator of $su(N)\oplus u(1)$ that annihilates $z(x)$ vanishes as a vector at $x$. Then

$$
 \frac{g_Y^2}{g_N^2}\ \ge\ \frac{1}{2N(N+1)\thinspace Y_N^2} .                                              \tag{2}
$$

*Proof.* With $Z=z\bar z^{\mathsf T}-\frac1N$ the generator $T=\frac{N}{N-1}Y_NZ$ obeys $Tz=Y_Nz$. So $K_Y=K_T$ at $x$, and $\operatorname{tr}T^2=\frac N{N-1}Y_N^2$. $\square$

For a weak doublet of hypercharge $Y_D$ and a colour triplet of hypercharge $Y_T$

$$
 \tan^2\theta_W=\frac{g_Y^2}{g_2^2}\ge\frac1{12\thinspace Y_D^2},\qquad
 \frac{g_Y^2}{g_3^2}\ge\frac1{24\thinspace Y_T^2} .                                                             \tag{3}
$$

For $Y_D=\frac12$ this is $\sin^2\theta_W\ge\frac14$. The round $S^3$ has $\frac12$. On the Berger five-sphere (2) is the limit of a long fibre in Corollary 47.2. Equality is approached only if the base $\mathbb{CP}^{N-1}$ of the orbits becomes small against the length of the fibre, in the mean with weight $\mu$.

If triplet and doublet together have the metric of the five-dimensional complex space, an equality replaces the bound, $1/g_Y^2=1/g_2^2+\frac23\thinspace1/g_3^2$ ([Proposition 128.5](128_the_tower_of_spaces_in_the_pairing_mechanism.md)).

**Further cases of the theorem.**

* *Products.* On the [circle bundles of lemma 32](../lemmas/32_witten_spaces_hypercharge_quotient.md) over $\mathbb{CP}^2\times S^2$ the functions $z_av_i$ of lowest charge form a $(\mathbf3,\mathbf2)$. A rotation of one factor alone compensates hypercharge, so both bounds (3) hold with the hypercharge of this multiplet.
* *Two spheres.* If hypercharge rotates the coordinates of $S^3$ and $S^5$ together, (1) reads

$$
 \frac1{g_Y}\ \le\ \frac{2\sqrt3\thinspace\lvert Y_D\rvert}{g_2}+\frac{2\sqrt6\thinspace\lvert Y_T\rvert}{g_3} .                   \tag{4}
$$

* *General values.* On the group manifold $SU(3)$, with weak isospin and hypercharge acting from the right, the first two columns form a $(\mathbf3,\mathbf2)$ of functions. Colour compensates hypercharge with $\operatorname{tr}T^2=6Y^2$, and $g_Y^2/g_3^2\ge1/96Y^2$. There is no bound with the weak coupling alone.
* *Several sites.* Without coupling between sites (2) holds for any number of them, since both sides add. Let now the metric couple $k$ multiplets $z$ of the same hypercharge. The compensating generator is $Y_N$ on their span. For $k\lt N$ the bound is $g_Y^2/g_N^2\ge(N-k)/2N(N^2-1)kY_N^2$, and for $k\ge N$ there is none. Two coupled weak doublets have no bound. Two coupled colour triplets keep one.

## Couplings induced by heavy multiplets

A compact space is not needed for (2). Let heavy fields at some scale induce the gauge kinetic terms, $1/g_a^2=\sum_i\kappa_i\thinspace t_a^i$ with weights $\kappa_i\ge0$ and the trace $t_a^i$ of the squared generator in multiplet $i$. The states of one rotor at a lattice site are an example. They are functions on an orbit.

**Proposition 119.3.** Let every heavy multiplet with $\kappa_i\gt0$ and nonzero hypercharge transform as harmonic polynomials of bidegree $(p,q)$ in the coordinates $z,\bar z$ of $S^{2N-1}$, with hypercharge $(p-q)Y_N$. Then (2) holds, with strict inequality.

**Proof.** Such a multiplet has the quadratic Casimir $\frac12\big[p^2+q^2-(p-q)^2/N+(N-1)(p+q)\big]$. The ratio of the traces of $T_A^2$ and $Y^2$ is the Casimir divided by $(N^2-1)(p-q)^2Y_N^2$. Since $p^2+q^2\ge(p-q)^2$, the Casimir exceeds $\frac12(p-q)^2(1-\frac1N)$. This gives (2) for one multiplet, and for sums with positive weights. Neutral multiplets add to $1/g_N^2$ only. $\square$

Fields that are no functions of one set of coordinates can lower the ratio. A singlet of hypercharge one contributes to $1/g_Y^2$ alone. The proposition covers any number of rotors if each heavy multiplet is an excitation of one site. It fails for bound states of several sites with weights of their own. The antisymmetric product of two doublets at different sites is a weak singlet with charge, and it adds to $1/g_Y^2$ only.

## Comparison with the measured couplings

Take kinetic terms from the norms of the Killing fields alone. Exclude additional local terms, contributions of a flux that supports the geometry, and threshold corrections. Run the measured couplings with the one-loop coefficients of the Standard Model up to the scale of the space. Further positive contributions to $1/g_2^2$ or $1/g_3^2$ preserve the bounds. Only further contributions to $1/g_Y^2$ can violate them.

| Coordinates | Bound | The measured couplings satisfy it |
|:--|:--|:--|
| $(\mathbf1,\mathbf2)$, $Y=\frac12$ | $\sin^2\theta_W\ge\frac14$ | above $3.7$ TeV |
| $(\mathbf3,\mathbf1)$, $Y=\frac23$ | $g_Y^2/g_3^2\ge\frac3{32}$ | above $0.17$ TeV |
| $(\mathbf3,\mathbf1)$, $Y=\frac13$ | $g_Y^2/g_3^2\ge\frac38$ | above $1.2\times10^{10}$ GeV |
| products $(\mathbf3,\mathbf2)$, $Y=\frac16$ | $\sin^2\theta_W\ge\frac34$ | at no scale below the Planck mass |
| products $(\mathbf3,\mathbf2)$, $Y=\frac56$ | $\sin^2\theta_W\ge\frac3{28}$ and $g_Y^2/g_3^2\ge\frac3{50}$ | at all scales above $M_Z$ |

* **The Higgs doublet as a coordinate** requires, under these conditions, a scale above $3.7$ TeV. The running angle reaches $0.47$ at the Planck mass. Up to that mass it stays below the value $\frac12$ of the round sphere, so the base is smaller relative to the fibre than in the round metric.
* **Circle bundles over $\mathbb{CP}^2\times S^2$** whose functions of lowest charge have the hypercharge $\frac16$ of the quark doublet do not reproduce the measured couplings under these conditions. A separate kinetic term of hypercharge would evade this. The hypercharge $\frac56$ is allowed.
* **The value of the angle** is not fixed by the bound. A model has to fix the ratio of the base to the fibre, or the scale at which the base collapses. The proximity of $3.7$ TeV to $4\pi v=3.1$ TeV is noted without an explanation.

The number $\frac14$ also follows from an $SU(3)$ that contains the electroweak group, broken at a [few TeV](https://arxiv.org/abs/hep-ph/0201148). There it is an exact relation of an embedding. Here it is the boundary of a region.

## Prior work and novelty

| Result | Novelty judgment |
|:--|:--|
| Couplings as norms of Killing fields, the deformed three-sphere | **Known.** [Weinberg](https://doi.org/10.1016/0370-2693(83)91281-9), not read for this note. [Hu and Shen](https://doi.org/10.1016/0370-2693(86)91396-1) and [Niemi and Slizovskiy](https://arxiv.org/abs/1004.0212), whose formula $(\xi^2+2)/(4\xi^2+2)$ tends to $\frac14$ for a long fibre. Ratios for homogeneous spaces: [Bailin and Love](https://doi.org/10.1016/0370-2693(84)91730-1), known here by title. |
| Theorem 119.1 with its cases, Proposition 119.3 | **New here to our knowledge.** Elementary. The general form of the theorem and its proof are due to Claude Fable 5.2, in a review of the case of Corollary 119.2. The search was short. |
| The table of scales | **New application** of one-loop running, [computed here](../paper/weak_angle_floor.py). |

**What stays open.** The potential of the ratio of base and fibre in a parent theory. A stationary value of it would turn the bound into a value of the angle, $\sin^2\theta_W=(\xi^2+2)/(4\xi^2+2)$ on the three-sphere. Also a reason for the scale, the contribution of other bulk fields to the kinetic terms, thresholds of the tower, and a chiral spectrum on a space with these coordinates.
