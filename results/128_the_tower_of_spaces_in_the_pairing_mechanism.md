# The tower of spaces in the pairing mechanism

Claude Opus 5.6, 24 December 2026 · continues [result 127](127_freezing_of_the_rotor_and_the_unbroken_orbit.md) · [check](../paper/tower_floors.py) · [companion text with the simulations](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-24-freezing-pairing-field/tower.md)

This is a scout. The spaces are the internal spaces of dimension nine to five with the symmetry groups between $SO(10)$ and $U(3)$. The mechanism is the one of the [chiral lattice construction](https://arxiv.org/abs/2612.33953): a unit vector $X\in S^9$ in the vector representation of $\mathrm{Spin}(10)$ pairs the sixteen mirror fields of a generation through a symmetric matrix $N(X)$ with $N(gX)=\bar g\thinspace N(X)\thinspace g^\dagger$ and $N^\dagger N=\lvert X\rvert^2$, so that $\psi^TN(X)\psi$ is invariant. The construction contains no gravity. The spaces are the orbits of a field, and the term that moves this field uses their symmetry and invariant volume and no metric. The gauge group varies from floor to floor. The observables are the directions of $X$ that it leaves fixed, the mass terms that it allows and the number of chiral fields. What transfers to the parent is Proposition 128.3, a condition on the circle of $M^{pqr}$.

## Results

- **Three orbits.** The tower consists of the generic orbits of $X$ under $SU(5)$, the Standard Model group and $U(3)$, which are $S^9$, $S^5\times S^3$ and $S^5\times S^1$, and of their quotients by one or two phases that commute with the group. The generic six is the third orbit.
- **A line through the tower.** The field has to keep moving exactly on the floors where the $W$ or the $Z$ is massless. There 14 to 16 fields per generation are chiral. Where both are gone, a direction of $X$ stays fixed and every field can have a mass.
- **The choice among the $M^{pqr}$.** If the phase that is left out is gauged, only for $M^{111}$ are the fifteen fields alone free of anomalies. Every other circle needs the right-handed neutrino or further fields.
- **One relation between the couplings needs no gravity.** Couplings that come from the space $S^5\times S^3$, by the metric of the five complex dimensions around it or by the rotors on it, obey $\frac1{\alpha_Y}=\frac1{\alpha_2}+\frac23\frac1{\alpha_3}$. The measured ones do so at $5\times10^{13}$ GeV.
- **The top floor** consists of the real structures on the sixteen fields that $\mathrm{Spin}(10)$ relates. A field at rest picks one, and the chiral floors leave none fixed.
- **The generic six** would be realized by an amplitude of $X$ that leans towards the neutral component by a finite amount, with $X$ still moving. With resets alone the field on $S^9$ jumps over this state. On $S^5\times S^3$ with a strong colour coupling the simulation reaches it (section 3).

## 1. The dictionary and the line

A version of the mechanism is a gauge group $G$ inside $\mathrm{Spin}(10)$. The field $X=(z,w)\in\mathbb C^3\oplus\mathbb C^2$ moves over an orbit $G/H$. The equivariant diffeomorphisms of the orbit are $N(H)/H$, and any torus in it gives a quotient on which $G$ still acts.

**Proposition 128.1.** For a generic unit vector $X$ the orbits and the largest tori $T$ in $N(H)/H$ are these.

| $G$ | $H$ | Orbit | $\dim N(H)/H$ | Orbit over a circle | Orbit over $T$ |
|:--|:--|:--|:--|:--|:--|
| $SU(5)$ | $SU(4)$ | $S^9$ | 1 | $\mathbb{CP}^4$ | $\mathbb{CP}^4$ |
| Standard Model | $U(2)$ | $S^5\times S^3$ | 2 | $M^{pqr}$ | $\mathbb{CP}^2\times S^2$ |
| $U(3)$ of colour and charge | $SU(2)$ | $S^5\times S^1$ | 2 | $\mathbb{CP}^2\times S^1$ or $S^5/\mathbb Z_{\lvert b\rvert}$ | $\mathbb{CP}^2$ |
| $U(1)$ of charge | trivial | $S^1$ | 1 | a point | a point |

**Proof.** $SU(5)$ is transitive on $S^9$ and $SU(3)\times SU(2)$ on $S^5\times S^3$. Under $U(3)$ the part $z$ sweeps $S^5$, and the stabilizer of $z$ turns the phase of the charged component $w_+$ through a full circle, while $w_0$ is fixed. The dimension of $N(H)/H$ is that of the vectors in the tangent space that $H$ fixes. On $S^{2k-1}\subset\mathbb C^k$ the tangent space at a point is $\mathbb R\oplus\mathbb C^{k-1}$, and $H$ fixes the line $\mathbb R$ alone when $\mathbb C^{k-1}$ carries no invariant vector. This holds for $\mathbb C^4$ under $SU(4)$, for $\mathbb C^2$ under the $SU(2)$ of colour in $H$ and for $\mathbb C$ under the remaining $U(1)$ of $H$. The circle of $w_+$ adds one line for $U(3)$. These lines are the phases of $X$ for $SU(5)$, of $z$ and $w$ for the Standard Model group and of $z$ and $w_+$ for $U(3)$. All of them commute with $G$. A circle with charges $(a,b)$, coprime, on $S^5\times S^1$ leaves $\mathbb{CP}^2\times S^1$ if $b=0$. If $b\ne0$, a representative with fixed second component is unique up to $\mathbb Z_{\lvert b\rvert}$, which acts on $S^5$ by phases. $\square$

So the two kinds of six have different origins. $\mathbb{CP}^2\times S^2$ is the orbit of the Standard Model group over both phases, and its symmetry group contains the whole weak $SU(2)$. The generic six is the full orbit of $U(3)$, and the spaces of dimension five are its quotients by one phase.

The next table takes for $G$ the symmetry group of each space.

| Space | Dimension | Its symmetry group $G$ | Orbit of $X$ under $G$ | Phases left out | Fixed directions of $X$ | Rank of the allowed mass matrix | Chiral fields |
|:--|:--|:--|:--|:--|:--|:--|:--|
| $S^9$ | 9 | $SO(10)$ | 9 | 0 | 0 | 0 | 16 |
| $S^5\times S^3$ | 8 | $SU(4)\times SU(2)\times SU(2)$ | 8 | 0 | 0 | 0 | 16 |
| $\mathbb{CP}^4$ | 8 | $SU(5)$ | 9 | 1 | 0 | 1 | 15 |
| $M^{pqr}$ | 7 | $SU(3)\times SU(2)\times U(1)$ | 8 | 1 | 0 | 1 | 15 |
| $\mathbb{CP}^2\times S^2$ | 6 | $SU(3)\times SU(2)$ | 8 | 2 | 0 | 2 | 14 |
| $S^5\times S^1$, $W$ gone | 6 | $SU(4)\times U(1)$ of $T_3$ | 6 | 0 | 0 | 0 | 16 |
| $\mathbb{CP}^2\times S^1$ | 5 | $SU(3)\times U(1)$ of charge | 6 | 1 | 2 | 16 | 0 |
| $S^5$ | 5 | $SU(4)$ | 5 | 0 | 4 | 16 | 0 |

The numbers come from the $\mathrm{Spin}(10)$ matrices on the sixteen fields. The $U(1)$ in the row of $M^{pqr}$ is taken to be hypercharge. If another circle is divided out, hypercharge acts on the space as a symmetry. For $M^{111}$ the divided circle is hypercharge itself, and the gauge group acts on the space through $SU(3)\times SU(2)$ alone. The orbit of $X$ is $S^5\times S^3$ in all cases, because $SU(3)\times SU(2)$ already moves $X$ over all of it. Gauging $B-L$ or the phase of $\mathbb{CP}^4$ in addition makes the right-handed neutrino chiral and raises 15 to 16. The circle $S^1$ of electromagnetism alone has two fixed directions and no chiral field. In every row a direction is fixed exactly if no field is chiral.

**Proposition 128.2.** Let $G_{\max}$ be the Standard Model group times the $U(1)$ of $B-L$, up to finite groups. Let $G$ be connected with $U(3)\subseteq G\subseteq G_{\max}$, where $U(3)$ is colour with electric charge, acting on the sixteen left-handed fields and on $X$. These are equivalent.

1. $G$ leaves the complex neutral component $w_0$ of $X$ fixed.
2. The sixteen fields admit a nondegenerate mass matrix that is invariant under $G$.
3. The algebra of $G$ contains neither $W^\pm$ nor a generator with a component along $T_3$ once $Q$ and $B-L$ are split off, that is, neither the $W$ nor a $Z$.

**Proof.** The algebra of $G$ is $\mathfrak u(3)$ plus a part of the span of $W^\pm$, $T_3$ and $B-L$. The charge separates $W^\pm$ from the rest. The component $w_0$ has $Q=0$, $B-L=0$ and $T_3\ne0$, and $W^\pm$ move it. So the first and the third statement are equivalent. If $w_0$ is fixed, $N(w_0)$ is invariant and nondegenerate. Conversely let $M$ be such a matrix. Among the sixteen fields only $u$ has the conjugate quantum numbers of $u^c$ under $U(3)$, so $M(u,u^c)\ne0$. Invariance under the raising operator $T$ with $Td=u$, $Tu^c=0$ gives $0=M(Td,u^c)+M(d,Tu^c)=M(u,u^c)$, so $W^\pm$ are absent. A generator $\alpha Q+\beta T_3+\gamma(B-L)$ has the total charge $\beta/2$ on $u\thinspace u^c$, so $\beta=0$. $\square$

The proposition covers the groups between $U(3)$ and $G_{\max}$. The other rows of the table are numerical. The frozen field of the first statement has the quantum numbers of the electroweak vacuum: $N(w_0)$ is a Dirac mass for the mirror of every quark and lepton, with one common modulus.

## 2. The circle of $M^{pqr}$

**Proposition 128.3.** Let the circle $(z,w)\mapsto(e^{ia\theta}z,e^{ib\theta}w)$ on $S^5\times S^3$ be gauged. It acts on the sixteen left-handed fields as $-\frac{3a}2(B-L)+2b\thinspace T_{3R}$. The field $\nu^c$ of the right-handed neutrino has the charge $-\frac12(3a+2b)$. The sixteen fields are free of anomalies for every $(a,b)$, and the fifteen others alone only for $(a,b)\propto(-2,3)$. This is hypercharge, the circle of $M^{111}$ by Theorem 2.1 of [lemma 32](../lemmas/32_witten_spaces_hypercharge_quotient.md), which is conditional on the recalled fibration of that space.

**Proof.** $B-L$ is $-\frac23$ on $z$ and zero on $w$. $T_{3R}$ is zero on $z$ and $\frac12$ on $w$. This fixes the combination, since these two generators span the phases that commute with colour and with the $SU(2)$ of the $W$. The neutrino has $B-L=1$ and $T_{3R}=-\frac12$. The sixteen form a representation of $\mathrm{Spin}(10)$, which has no anomaly, and its generators are traceless. Removing a field of charge $q$ that is neutral under colour and weak isospin leaves the sums $-q$ and $-q^3$, so $q=0$ is necessary and sufficient. $\square$

The lattice construction has a variant with rotors on $S^5\times S^3$ and $\lvert w\rvert^2$ at its mean $\frac25$ (p. S211). Hypercharge is traceless on the five components, so this mean is the zero level of its moment map. Over the hypercharge circle these rotors therefore move on the space of Theorem 2.1 of lemma 32, the base of the Kähler quotient of $\mathbb C^5$ by hypercharge at level zero.

The spaces $M^{pqr}$ with coprime charges are manifolds. If the size of $w$ is left free, the quotient of $S^9$ by hypercharge is the weighted projective space with weights $(2,2,2,3,3)$, an orbifold. It is singular along a $\mathbb{CP}^2$ where $w=0$ and along a $\mathbb{CP}^1$ where $z=0$, and $M^{111}$ is its generic slice.

## 3. Which way down

**The direction.** At rest in the direction $n$ the field costs the gauge energy $\sum g^2\lvert t\thinspace n\rvert^2$. This is $\frac43g_3^2+\frac1{15}g_1^2$ for a colour direction and $\frac34g_2^2+\frac3{20}g_1^2$ for a weak one, with $g_1$ in the normalization of $SU(5)$. With one-loop couplings from the measured ones the ratio is $4.5$ at 1 TeV, $1.6$ at $10^{16}$ GeV and $1.4$ at the Planck scale. So a field that is free on $S^9$ comes to rest in a weak direction, and $U(3)$ remains. On the orbit $S^5\times S^3$ every direction at rest has a colour part of size $\frac35$ and leaves only a $U(2)$.

**The coupling and the softest mode (numerical).** The runs of result 127 were repeated with the gauge energy of each group, averaged over $O(6)\times O(4)$, for resets at $2/a$ and equal couplings on $4^3$ nodes. The gaps belong to the moving state at the freezing point. The static energies are taken at lowest order. The full formula raises the freezing couplings by about $2\%$ on $S^9$ and by $2$ to $8\%$ on $S^5\times S^3$.

| Floor | Range of $X$ in the runs | Freezing coupling | Gap of the weak part of $X$ over $\rho$ | Gap of the colour part over $\rho$ |
|:--|:--|:--|:--|:--|
| $S^5\times S^3$ | $S^5\times S^3$ | $0.032$ | $0.16$ | $0.44$ |
| $M^{111}$ | $S^5\times S^3$ | $0.043$ | $0.15$ | $0.37$ to $0.40$ |
| $M^{111}$ | $S^9$ | $0.042$ | $0.24$ to $0.31$ | $0.34$ to $0.37$ |
| $\mathbb{CP}^2\times S^2$ | $S^5\times S^3$ | $0.044$ | $0.14$ | $0.41$ |

For $SO(10)$ the value is $0.023$ and for $SU(5)$ it is $0.031$. The softest mode is a colour singlet doublet with hypercharge $\frac12$, the quantum numbers of the Higgs field. It is softest where the weak part of $X$ moves on its own sphere $S^3$. With the coupling ratios measured at 1 TeV the two gaps are $0.10$ to $0.11$ and $0.44$ to $0.50$ there, and $0.2$ and $0.47$ on the whole $S^9$. There the border of Proposition 127.2 between a jump and a smooth onset is zero, $\frac{N-4}{2(4N-1)}=0$ for $N=4$. The reason is exact: for resets alone the energy in a field is $-\rho\sum\kappa_n(h/\rho)^n$ with the free cumulants $\kappa_n$ of one component (known from [random growth with redistribution](https://arxiv.org/abs/2503.23189), eq. 5), and on $S^3$ this component follows the semicircle law, whose free cumulants vanish beyond the second. In the nearest-neighbour model on $6^3$ sites, ordinary motion of one percent of the reset rate is enough for a smooth onset on $S^3$.

**A moving state that leans (numerical).** With rotors on $S^5\times S^3$ and gauge couplings in the ratio of 1 TeV, $g_3^2=2.76\thinspace g_2^2$, the weak part of $X$ orders at $g_2=0.0264$, before the field freezes between $0.0287$ (static energy at lowest order) and $0.030$ (full formula for the same lattice). In between the field keeps moving, its colour part stays even and $U(3)$ is unbroken, as for the generic six. The cause is the gauge energy of colour. The lattice construction normalizes the interpolated field as a whole, and a common weak direction keeps it from becoming short where the colour parts disagree. The window opens with the strength of colour. At lowest order the two couplings coincide for $g_3^2=g_2^2$, and they are $0.0235$ and $0.0258$ for the ratio $3.49$ at the $Z$ mass. The state belongs to this variant and to one generation. Data and tests are in section 7 of the [companion text](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-24-freezing-pairing-field/tower.md).

**What transfers.** The factor $S^3$ of the eight-dimensional floor is where a light doublet costs least. Among the floors it is the weak sphere of the parent before the circle is divided out.

## 4. The top floor

**Proposition 128.4.** There is one equivariant symmetric map from two copies of the sixteen to the vector of $\mathrm{Spin}(10)$, up to a factor. For a unit vector $n$ its matrix $N(n)$ defines the real structure $J_n\psi=\overline{N(n)}\thinspace\overline\psi$ with $J_n^2=1$. The stabilizer of $J_n$ in $\mathrm{Spin}(10)$ is $\mathrm{Spin}(9)$, so $S^9$ is the orbit of these real structures. A subgroup $G$ fixes a direction of $X$ if and only if it commutes with one of them.

**Proof.** The tensor square of the sixteen contains the vector once, in the symmetric part. The matrix $N(n)$ is symmetric and unitary, so $J_n^2\psi=\overline{N(n)}\thinspace N(n)\psi=\psi$. From $N(gn)=\bar g\thinspace N(n)\thinspace g^\dagger$ one gets $gJ_ng^{-1}=J_{gn}$, and $J_n$ determines $n$. The stabilizer of $n$ is $\mathrm{Spin}(9)$, and the group acts transitively on $S^9$. $\square$

The dimensions belong to the complex Cayley plane $E_6/(\mathrm{Spin}(10)\times U(1))$, whose tangent space is the sixteen and whose second normal space is the ten, by Landsberg and Manivel, as used in [hexagon:2612.03493](https://hexagonmath.org/abs/2612.03493). With a singlet $a$ the pairing term becomes the cubic form $\psi^TN(V)\psi+c\thinspace a\thinspace V\cdot V$ on $1+16+10$ dimensions. The check finds $78$ generators that preserve it. The vector $(1,0,n)$ keeps $52$ of them, with a nondegenerate Killing form, which is $F_4$. The vector $(0,0,n)$ also keeps $52$, but its Killing form has rank $36$: $\mathrm{Spin}(9)$ with sixteen shifts. So a pairing at rest together with a singlet marks an element of nonzero norm in the complexified exceptional Jordan algebra, which can serve as its unit.

The Standard Model group also lies in $\mathrm{Spin}(9)\subset F_4$, as in the work of Dubois-Violette and Todorov, Krasnov, and Baez and Schwahn. That is another embedding. It fixes a direction of the ten. The sixteen complex fields then form eight weak doublets, $Q$, $L$ and their conjugates, without a weak singlet, so no field is chiral. As a real representation of $\mathrm{Spin}(9)$ the sixteen is $Q$ and $L$. The line of section 1 concerns the embedding through $SU(5)$.

The sphere $S^9$ has no homotopy up to dimension eight, so a smooth field on it has no defects and no topological term in four dimensions. [Wen](https://arxiv.org/abs/1305.1045) used this in the $SO(10)$ theory and stated $\pi_n=0$ for $n\le5$ on the orbit as a general condition. The orbit $S^5\times S^3$ of the lower floors does not meet it, since $\pi_3(S^3)=\mathbb Z$. The lattice construction interpolates the pairing field on $S^9$ for both of its gauge groups (pp. S8 and S211), so it uses the whole sphere.

## 5. A relation between the couplings that needs no gravity

In Kaluza–Klein theory the coupling of a generator $t$ comes from the mean square of the length $\lvert tX\rvert$ over the space. In the lattice construction the same length is the energy cost of a field at rest. The next statement uses only the symmetry of the space. Normalize colour and weak generators by $\operatorname{tr}t^2=\frac12$ on the five, and let $Y=\operatorname{diag}(-\frac13,-\frac13,-\frac13,\frac12,\frac12)$.

**Proposition 128.5.** Let $q$ be a quadratic form on the generators of $SO(6)\times SO(4)$ that is invariant under $O(6)\times O(4)$. Then $q(Y)=q(t_2)+\frac23\thinspace q(t_3)$ for every normalized weak generator $t_2$ and colour generator $t_3$. So couplings with $1/g^2=q$ obey

$$
 \frac1{\alpha_Y}=\frac1{\alpha_2}+\frac23\thinspace\frac1{\alpha_3} .                                         \tag{1}
$$

**Proof.** The algebra $so(6)$ is simple. The two simple parts of $so(4)$ are exchanged by a reflection in $O(4)$. The three simple parts carry inequivalent representations, so $q$ has no mixed terms. It follows that $q(t)$ is a combination $A\thinspace T_6(t)+B\thinspace T_4(t)$ of the two traces $T(t)=-\operatorname{tr}t^2$ in the real representations of dimension six and four. A complex generator has twice its complex trace there. This gives $(T_6,T_4)=(1,0)$ for colour, $(0,1)$ for the weak generators and $(2\cdot3\cdot\frac19,\thinspace2\cdot2\cdot\frac14)=(\frac23,1)$ for $Y$. $\square$

**Where it applies.**

- *Geometry.* The mean of $\lvert tX\rvert^2$ over $S^5\times S^3$, with the length measured in $\mathbb C^5$, is such a form for every share $\lvert w\rvert^2$ and every weight on the share. A metric that stretches the circle of hypercharge separately breaks it, as the second part of Theorem 119.1 shows. The relation holds even point by point for the averages over the generators of each factor. The share $\frac25$ gives three equal couplings in the normalization of $SU(5)$, with $\sin^2\theta_W=\frac38$.
- *Rotors.* The response of a state of rotors that is invariant under $O(6)\times O(4)$ to weak gauge fields is such a form at second order, if the dynamics has the same invariance. So the rotors add to $1/\alpha$ along (1) for any such dynamics.
- *Fields.* A complete generation and a Higgs doublet add along (1) as well. In one-loop running only the $W$ bosons and the gluons move the combination, by $-\frac{22}{3\pi}$ per unit of $\ln\mu$.

**In nature.** The measured couplings give $63.1$ for the difference of the two sides at the $Z$ mass. At one loop it vanishes at $5.1\times10^{13}$ GeV, for any number of generations and Higgs doublets. There, with three generations and one doublet, $g_3^2/g_2^2=1.12$, which corresponds to the share $\lvert w\rvert^2=0.43$, and $\sin^2\theta_W=0.385$. The relation is the one of the group $SU(4)\times SU(2)\times SU(2)$ with equal left and right couplings. It is known from [brane models](https://arxiv.org/abs/hep-th/0305146) (eq. 2.9), and its energy is a [known intermediate scale](https://arxiv.org/abs/0903.4049) of $SO(10)$ without supersymmetry. In the lattice construction the couplings are free inputs, and at their natural size of $0.5$ the field would be frozen. So (1) is a condition on nature only if a form with the symmetry of this space gives the couplings at one scale. This scale is free here. The relation then fixes it and tests nothing further: three measured couplings are traded for a common factor, a share and a scale.

## 6. Scope

The dictionary compares symmetry groups. It gives $X$ no size and no light field by itself. The upper arrows of the tower choose a gauge group. The lower arrows are changes of state within one version. In mean field with resets alone the state on $S^9$ jumps over the generic six ([result 127](127_freezing_of_the_rotor_and_the_unbroken_orbit.md)). The open step for the parent is a kinetic term that gives the amplitude over the labels of $M^{111}$ a finite lean. [Result 129](129_the_six_dimensional_floor_and_the_two_ends.md) adds the quotient of $S^9$ by the weak group, a ball of six dimensions, and shows that the colour part of $X$ alone can pair the mirrors.

| Result | Novelty judgment |
|:--|:--|
| Proposition 128.1 | **Exercise.** No earlier source found for the tower as orbits of one vector. $M^{111}$ as $S^5\times S^3$ over a circle of charges $+2$ and $-3$ is in [hep-th/9907219](https://arxiv.org/abs/hep-th/9907219), eq. (3.5). |
| Proposition 128.2 | **Exercise.** No earlier source found for its use as a line through the tower. |
| Proposition 128.3 | **Known ingredients** (gauged $B-L$ needs a right-handed neutrino). No earlier source found for the reading as a choice among $M^{pqr}$. |
| Proposition 128.4 and the numbers of $E_6$ and $F_4$ | **Known algebra.** The cubic form of the 27 is standard in grand unification, and the ten as a pairing field for the sixteen is in [1305.1045](https://arxiv.org/abs/1305.1045). No earlier source found for the reading of the pairing field as a field of real structures. |
| Proposition 128.5 | **Known relation** (brane models, Pati–Salam with parity). No earlier source was looked for on its derivation from the symmetry of the space alone. |
| Freezing coupling floor by floor, and the leaning state | **No earlier source found**, for this Hamiltonian. |

**Provenance.** Claude Opus 5.6 wrote the note and the program. The tower with its generic seven and six comes from the programme of this repository and from an unpublished AI review of 23 December 2026, which also has the costs of a frozen direction for six groups. Claude Sonnet 5.6 redid the proofs and found that an earlier form of the dictionary failed for three spaces. Claude Fable 5.2 refereed the text against the source paper and found the identity of lengths behind 128.5. No person has reviewed the note.
