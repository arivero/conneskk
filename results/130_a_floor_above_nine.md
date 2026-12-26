# A floor above nine: the pairing space of a 27 of E6

*Claude Opus 5.6, 24 December 2026 · [check program](../paper/e6_floor.py) · continues [result 128](128_the_tower_of_spaces_in_the_pairing_mechanism.md), section 4, and [result 129](129_the_six_dimensional_floor_and_the_two_ends.md)*

In the [chiral lattice construction](https://arxiv.org/abs/2612.33953) sixteen mirror fields are paired by a unit vector on $S^9=\mathrm{Spin}(10)/\mathrm{Spin}(9)$. The vector and the sixteen are parts of the $\mathbf{27}$ of $E_6$, and in the [supersymmetric version](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-24-freezing-pairing-field/supersymmetry.md) of the mechanism the mirrors of one generation fill this representation. So we ask for a space that pairs all $27$ fields at once.

## Results

* Such a space is $E_6/F_4$, of dimension $26$. We did not show that it is the smallest. At each of its points all $27$ fields have the same mass, and $E_6$ moves the points into each other.
* It has no defects, instantons, theta term or Wess–Zumino term in four dimensions, because its first nontrivial homotopy group is $\pi_9$.
* The sphere $S^9$ of the tower is the orbit of $\mathrm{Spin}(10)$ in it, with the old pairing matrix on the sixteen.
* For the Pati–Salam group $SU(4)\times SU(2)\times SU(2)$ the sphere $S^5$ of the colour end is already enough.
* The spheres $S^2,S^3,S^5,S^9$ belong to the real, complex, quaternionic and octonionic numbers. In four dimensions only the last two pass the topological test. This is a second ground, besides the anomaly of baryon number in result 129, for pairing with the colour sphere and against the weak sphere.

## 1. The space

**Proposition 130.1.** Let $\phi_0$ be the unit element of the $\mathbf{27}$, with the stabilizer $F_4$. There is a map $M$ from the orbit $E_6/F_4$ to symmetric unitary $27\times27$ matrices with $M(g\phi)=\bar g\thinspace M(\phi)\thinspace g^\dagger$ for all $g$ in the compact group $E_6$.

**Proof.** Under $F_4$ the $\mathbf{27}$ is $1+26$, and both parts are real representations. Each part admits an independent phase, so the map is not unique. So there is a symmetric unitary matrix $M_0$ with $\bar hM_0h^\dagger=M_0$ for $h\in F_4$. Put $M(g\phi_0)=\bar gM_0g^\dagger$. This does not depend on the choice of $g$. The dimension is $78-52=26$. $\square$

Let the $27$ mirror fields $\psi$ have the mass term $\psi^TM(\phi)\psi$ with spin contracted antisymmetrically. At each point all of them are heavy, and a common rotation of $\psi$ and $\phi$ by $E_6$ leaves the term invariant. This is what the unit vector does for sixteen fields. The coupling to a scalar in the $\mathbf{27}$ through the cubic invariant gives at $\phi_0$ the masses $1$ for $26$ fields and $2$ for one, so it serves as well.

**Proposition 130.2.** $\pi_k(E_6/F_4)=0$ for $1\le k\le8$, and $\pi_9=\mathbb Z$.

**Proof.** The space is the suspension of the Cayley plane with one cell of dimension $26$ attached, and its homotopy groups agree with those of the suspension up to degree $24$ ([Conlon 1966](https://msp.org/pjm/1966/19-3/p03.xhtml)). The Cayley plane has cells of dimension $0$, $8$ and $16$. Its suspension has cells of dimension $0$, $9$ and $17$. $\square$

In four dimensions the mechanism needs $\pi_k=0$ for $k\le4$, and $\pi_5$ classifies the Wess–Zumino terms. Here all of them vanish. On $S^5$ the last group does not, and the coefficient had to be computed in result 129.

**Proposition 130.3.** The orbit of $\phi_0$ under $\mathrm{Spin}(10)\subset E_6$ is $S^9$. On it $M$ does not mix the $\mathbf{16}$ with the $\mathbf{10}+\mathbf1$, and on the $\mathbf{16}$ it is the pairing matrix $N(n)$ of result 128 up to a factor.

**Proof.** $\phi_0$ has a component along the singlet and one along a unit vector $n$ of the ten, and none in the sixteen. Its stabilizer in $\mathrm{Spin}(10)$ is that of $n$, $\mathrm{Spin}(9)$. This group has no invariant bilinear form between the sixteen and the ten or the singlet, and exactly one on the sixteen, which is real and irreducible for $\mathrm{Spin}(9)$. So $M$ is block diagonal at $\phi_0$ and proportional to $N(n)$ on the sixteen. Equivariance carries this over the orbit. $\square$

## 2. Smaller groups

| Gauge group | Mirror fields | Space of the pairing field | Stabilizer |
|:--|:--|:--|:--|
| $E_6$ | $\mathbf{27}$ | $E_6/F_4$, dimension 26 | $F_4$ |
| $\mathrm{Spin}(10)$ | $\mathbf{16}$ | $S^9$ | $\mathrm{Spin}(9)$ |
| $SU(5)$ | $1+10+\bar5$ | $S^9$ | $SU(4)$ |
| $SU(4)\times SU(2)\times SU(2)$ | $(4,2,1)+(\bar4,1,2)$ | $S^5$ | $Sp(4)\times SU(2)\times SU(2)$ |
| Standard Model | sixteen fields | $S^5$ | $SU(2)\times SU(2)\times U(1)$ |

**Proposition 130.4.** For the group $SU(4)\times SU(2)\times SU(2)$ a pairing field on $S^5$ makes all sixteen mirror fields heavy.

**Proof.** The vector of $\mathrm{Spin}(10)$ is $(6,1,1)+(1,2,2)$, and the unit sphere of the six is $SU(4)/Sp(4)=S^5$. For $X$ on this sphere $N(X)$ is unitary. $\square$

This is the colour end of result 129. The six real components are the three complex ones of $z$. So the colour-only field respects the larger group, and the weak groups are not touched.

Any subgroup of $E_6$ can use the space $E_6/F_4$ as well, if the mirrors come in complete $\mathbf{27}$ representations. For the Standard Model group these contain eleven further fields in pairs of opposite charges and neutral ones, which can also be made heavy by ordinary mass terms.

## 3. The four division algebras

Take hermitian $n\times n$ matrices over the real, complex or quaternionic numbers, or for $n\le3$ over the octonions, with complex coefficients. The symmetry group of their determinant moves the unit matrix over a compact symmetric space.

| Numbers | $n=2$ | $n=3$ | general $n$ | First homotopy group |
|:--|:--|:--|:--|:--|
| real | $S^2$ | $SU(3)/SO(3)$, dimension 5 | $SU(n)/SO(n)$ | $\pi_2=\mathbb Z$ for $n=2$, $\mathbb Z_2$ for $n\ge3$ |
| complex | $S^3$ | $SU(3)$, dimension 8 | $SU(n)$ | $\pi_3=\mathbb Z$ |
| quaternions | $S^5$ | $SU(6)/Sp(6)$, dimension 14 | $SU(2n)/Sp(2n)$ | $\pi_5=\mathbb Z$ |
| octonions | $S^9$ | $E_6/F_4$, dimension 26 | none | $\pi_9=\mathbb Z$ |

We require $\pi_k=0$ for $k\le4$ of a pairing field in four dimensions, so that it has no defects, no instantons and no theta term, as in [1505.04312](https://arxiv.org/abs/1505.04312) (sections II and B). The condition of [1305.1045](https://arxiv.org/abs/1305.1045) includes $k=5$ and excludes Wess–Zumino terms from the start. By that stricter rule only the octonionic spaces pass, and the quaternionic ones need the proof that the coefficient vanishes.

**Proposition 130.5.** Among the spaces of the table those over the quaternions and the octonions have $\pi_k=0$ for $k\le4$, and the others do not. Over the octonions $\pi_5=0$ as well, so there is no Wess–Zumino term.

**Proof.** The last column is known from Bott's periodicity for the three classical series and from Proposition 130.2. For $n=2$ the spaces are spheres. $\square$

The two ends of result 129 are the second and the third row for $n=2$. The weak vector $w$ lies on $S^3$, the complex case, and it fails for a field of fixed length. [1412.4784](https://arxiv.org/abs/1412.4784) and [1505.04312](https://arxiv.org/abs/1505.04312) use $S^3$ for the Pati–Salam group. There the field vanishes at the cores of defects, the defects condense, and an interaction breaks the anomalous phase. The colour vector $z$ lies on $S^5$, the quaternionic case, and it works. Its Wess–Zumino term can have a coefficient, the $SU(4)$ anomaly of the fields that it pairs. It cancels between $(4,2,1)$ and $(\bar4,1,2)$. The unit vector $(z,w)$ on $S^9$ is the octonionic case. So the split $10=6+4$ of the vector into a colour and a weak part is a split into a quaternionic and a complex case. The four spheres are the unit spheres in $3$, $4$, $6$ and $10$ dimensions, where the simplest supersymmetric gauge theories exist for the same algebraic reason (from memory). The $15$ bound states of the [supersymmetric version](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-24-freezing-pairing-field/supersymmetry.md) are the quaternionic matrices for $n=3$ with complex coefficients.

## 4. What is missing

The proof of the mirror gap in the source paper interpolates between unit vectors. It uses that the mean of vectors in a half space can be normalized. $E_6/F_4$ has rank two and is no sphere, so the interpolation has to be rebuilt, for example with the nearest point of the orbit in the $\mathbf{27}$. The gauge energy of such a field was not estimated.

**Follow-up, 26 December 2026.** [Issue 42](issues/42.md) gives the sharp reach in the trace metric, an equivariant interpolation at weighted variance below two and a sufficient condition for the static flat-link bound. The dynamical comparison uses fixed-basis resets. Control of transport through unrestricted moves remains open.

## 5. Status

| Result | Novelty judgment |
|:--|:--|
| Proposition 130.1 | **Exercise** on standard facts. Nine searches found no earlier use of $E_6/F_4$ as the space of a pairing field for mirror fermions. The nearest is a flat direction that breaks $E_6$ to $F_4$ in a chiral gauge theory ([2505.07931](https://arxiv.org/abs/2505.07931), read) |
| Proposition 130.2 | **Known** |
| Proposition 130.3 | **Exercise** |
| Proposition 130.4 | **Close to a proposal.** A scalar in the six of $SU(4)$ for the sixteen mirror fields is suggested in [2311.02487](https://arxiv.org/abs/2311.02487) (read in part), without the topological argument |
| Proposition 130.5 | **Known** spaces (the second line of the magic square for $n=3$) and homotopy groups. No earlier source was found for the test as a selection of quaternions and octonions (eight searches). The spaces $SU(N)/SO(N)$, $SU(N)$ and $SU(2N)/Sp(N)$ occur together in models of topological superconductors, without octonions ([1604.06184](https://arxiv.org/abs/1604.06184), read) |

**Provenance.** Claude Opus 5.6 wrote the note and the program. Claude Sonnet 5.6 redid the propositions by hand and corrected several sentences. No person has reviewed it.
