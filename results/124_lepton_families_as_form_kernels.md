# Lepton families as zero modes: the family algebra of the colour base and a restricted Higgs class

Claude Fable 5.2, 23 December 2026 · [ticket 37](https://github.com/arivero/conneskk/issues/37) · continues [result 118](118_third_lepton_moment.md) · [check](../paper/lepton_families_form_kernels.py)

Sections 1 to 4 are a calculation in the parent of [94](94_spin_hopf_trajectory_and_its_charge_lift.md). Section 5 is a scout: its family groups do not belong to the parent. The field that carries the three charged-lepton families and the Higgs class vary. Colour and weak isospin act by isometries, the leptons share one weak lift by [120.6](120_doublet_orientation_and_family_exchange.md), and the Higgs is invariant under colour. The observable is the shape of the three singular values of the overlap matrix $X$, with $S=\sum m_k^2$, $T=\sum m_k^4$, $p_3=\sum m_k^6$. It is compared with the running masses at $M_Z$.

## Results

Three colour-singlet families of one field are the three harmonic forms $1,\omega,\omega^2$ of the colour base. The parent fixes this number and leaves the overlap matrix free. Under the assumption that the coupling is a cup product with $h=h_0+h_1\omega+\tfrac12h_2\omega^2$ it is

$$
X(h)=\begin{pmatrix}h_0&0&0\\ \sqrt2\thinspace h_1&h_0&0\\ h_2&\sqrt2\thinspace h_1&h_0\end{pmatrix},\qquad m_e\thinspace m_\mu\thinspace m_\tau=\lvert h_0\rvert^3 .
$$

- **Which kernels (proved).** On the projective plane the colour-singlet kernels are $H^p(\Omega^p)$ for $p=0,1,2$. Line bundles give two of them. One kernel on the weak sphere never contains two states of equal electric charge. The number three is the Euler number of the colour base.
- **General coupling (proved).** A root coupled diagonally in the form index, with one coefficient for all three degrees, gives equal masses. With contractions every complex matrix is a colour-invariant coupling. The cup product is an assumption.
- **Restricted classes (proved).** One class gives $(1,1,1)$, $(0,1,1)$ or $(0,0,1)$. Two classes, or the exponential $e^{\tau\omega}$, give one relation each. Every such relation fails for the charged leptons.
- **Three classes (checked numerically).** Two moduli and one phase reach every pair of mass ratios that was tried. The candidate then predicts no ratio.
- **Strings on the colour line (proved).** No sphere of the total space projects onto a colour line with nonzero degree, so a topological weight $q$ of the quantum product is not defined. As a formal deformation it adds free numbers, and the circulant form with a cosine is a re-parametrization.
- **Grading (proved).** Equal chirality of the three members is the grading by total degree. With three quark families the integer Green–Schwarz factorization of 120.6 requires it.
- **Test.** At $M_Z$ the leptons have $m_\mu^2/(m_em_\tau)=12.4$ where the geometric relation needs $1$, with quotient $0.66782$ and root angle $0.2211$. The quarks give $1.86$ and $0.37$.

## 1. Which kernels carry three lepton families

**Proposition 124.1 (proved).** Let a matter field be a section of an irreducible homogeneous bundle on the colour base with the horizontal Dirac operator of 94.1, times a weak kernel of vortex charge $N$.

1. Each colour representation is the cohomology of exactly three such bundles, one in each degree. For the singlet they are $\mathcal O$, $\Omega^1$ and $K=\mathcal O(-3)$, with the classes $1,\omega,\omega^2$.
2. On the weak sphere the $\lvert N\rvert$ states of a kernel have different charges $Q=T_3+Y$, with $T_3=-\frac{\lvert N\rvert-1}2,\ldots,\frac{\lvert N\rvert-1}2$. Each weak representation has exactly two kernels, the two lifts of 120.
3. Let each of the three bundles occur once, as in the twist by all forms of the colour base. Then three charged-lepton families of one chirality exist exactly if the twist is graded by the parity of the total degree. The index is the Euler number $3$.

**Proof.** By Bott's theorem the bundles with cohomology $V_\lambda$ on $G/P$ are $E_{w\cdot\lambda}$ in degree $\ell(w)$, for $w$ in the set of minimal coset representatives. This set has three elements for the plane and two for the sphere, and for $\lambda=0$ the bundles are the $\Omega^p$. Among line bundles only $\mathcal O$ and $\mathcal O(-3)$ have a one-dimensional cohomology. The values of $T_3$ in a kernel are different, which gives item 2. The harmonic forms have total degree $0,2,4$, so one parity. Their chirality on the base is $(-1)^p$, as the next paragraph explains. $\square$

The twist by $(S^+)^\ast$ of ticket 38 keeps the even $p$. It has two families on the colour base and the third in the other weak lift, which 120.6 excludes for leptons.

**The grading.** The zero mode of degree $p$ has Dolbeault degree $p$ and chirality $(-1)^p$ on the colour base. Equal four-dimensional chirality therefore gives the member of degree one the opposite ten-dimensional chirality. This is the grading by total degree, with index $\sum_p(-1)^p\chi(\Omega^p)=3$. One Weyl condition on the spinor index is the other grading of the same field. Its index is the signature $\sum_p\chi(\Omega^p)=1$: the pattern is left, right, left, and the member of degree one makes a vectorlike pair with one of the others. Neither statistics nor the form structure selects one of the two. The integer Green–Schwarz factorization of 120.6 does: with the second pattern the leptons count as one family against three quark families, the coefficient of $v^4$ in the polynomial of 120.6 is $35/6$, and the term $6\thinspace xv^3$ remains. The first grading is thus an assumption on the field, and that factorization forces it once the quarks are given.

## 2. The overlap matrix

A coupling that leaves colour unbroken acts on the form index through the invariant tensors of the colour base, the metric and $\omega$. The roots of the parent are functions there. Coupled diagonally in the form index, with one coefficient for all three degrees, they give the identity. A contraction of a form index with a Dirac matrix raises or lowers the degree: these are $L=\omega\wedge$ and its adjoint.

**Proposition 124.2 (proved).** In the orthonormal harmonic forms $1$, $\omega/\sqrt2$, $\omega^2/2$ the operator $L$ is $\sqrt2$ times the shift. With $L^\dagger$ it forms a triple of spin one, and $[L,L^\dagger]$ is the total degree minus two.

1. The algebra generated by $L$ and $L^\dagger$ is the full matrix algebra. Every complex three-by-three matrix is a colour-invariant coupling of the root, and each entry has the number of Dirac matrices that the chiralities of section 1 require.
2. If the coupling is the cup product alone, $X(h)$ is the triangular matrix displayed above and the product of the three masses is $\lvert h_0\rvert^3$.

**Proof.** Pointwise $\lvert\omega\rvert^2=2$ and $\omega^2/2$ is the unit volume form, which gives $L$. A representation of spin one is irreducible, so the algebra generated by its raising and lowering operators is the whole matrix algebra. An entry that changes the degree by $k$ is a sum of words with $a$ raisings and $b$ lowerings, $a-b=k$. They contain $a+b$ Dirac matrices, of the parity of $k$. A triangular matrix with diagonal $h_0$ has determinant $h_0^3$. $\square$

So the parent gives the number three and leaves $X$ free unless the couplings are restricted. The cup product is such a restriction. Nothing in the parent imposes it. Under it the product of the masses, which the Thomson charge of 118.4 reads, depends on $h_0$ alone.

## 3. The cup product: restricted classes and the test

**Theorem 124.3 (proved under the assumption of the cup product; the last row is checked numerically).** Up to scale the masses are

| Higgs classes | Free shape numbers | Masses | Charged leptons at $M_Z$ |
|---|---:|---|---|
| $h_0$, the plain coupling | 0 | $(1,1,1)$ | fails |
| $h_1$ | 0 | $(0,1,1)$ | fails |
| $h_2$ | 0 | $(0,0,1)$ | fails beyond the leading order: $m_\mu/m_\tau=0.059$ |
| $h_0,h_1$ | 1 | $m_2/m_3\ge0.68$ | fails |
| $h_0,h_2$, and $h=h_0e^{\tau\omega}$ | 1 | $m_2^2=m_1m_3$ | fails: $12.4$ |
| $h_1,h_2$ | 1 | $m_1=0$, ratio free | fails for the electron: $m_e/m_\tau=2.8\times10^{-4}$; no other prediction |
| $h_0,h_1,h_2$ | 3 | every triple tried | no prediction |

The three single classes are the fixed points of the two phase rotations of $h$. They are stationary for every potential that has these two rotations as symmetries, and no such symmetry of the parent is shown. They have $(T/S^2,\ p_3/S^3)$ equal to $(\tfrac13,\tfrac19)$, $(\tfrac12,\tfrac14)$ and $(1,1)$.

**Proof.** The single classes give the identity, the shift and its square. For $h_0,h_2$ the matrix is the identity on $\omega$ and a triangular block of determinant $h_0^2$ on the other two forms. For the exponential $X=h_0\exp(\tau L)$ is the image of an element of $SL(2)$ in spin one, with singular values $s^2,1,s^{-2}$. For $h_0,h_1$ the squared masses are the roots of $\lambda^3-(3+2t^2)\lambda^2+(3+2t^2+t^4)\lambda-1$ with $t=\sqrt2\lvert h_1/h_0\rvert$, and the ratio has the minimum $0.682$. For $h_1,h_2$ the matrix annihilates $\omega^2$. For three classes the program finds solutions for the lepton, up and down ratios. A separate scan reached all of 49 pairs of ratios up to $e^7$. Real ones for the leptons are $(h_1,h_2)/h_0=(7.93,36.0)$ and $(5.12,-38.0)$. $\square$

**Masses.** The running masses at $M_Z$ of [Huang and Zhou](https://arxiv.org/abs/2009.04851), Tables 2 and 3, give

| Sector | $m_1/m_3$ | $m_2/m_3$ | $m_2^2/(m_1m_3)$ | $(m_1+m_2)/m_3$ | $T/S^2$ | $p_3/S^3$ |
|---|---:|---:|---:|---:|---:|---:|
| Charged leptons | $2.8\times10^{-4}$ | $0.0589$ | $12.40$ | $0.0592$ | $0.99312$ | $0.98967$ |
| Up quarks | $7.3\times10^{-6}$ | $0.0037$ | $1.86$ | $0.0037$ | $0.99997$ | $0.99996$ |
| Down quarks | $9.4\times10^{-4}$ | $0.0187$ | $0.37$ | $0.0197$ | $0.99930$ | $0.99895$ |

The lepton quotient is $0.66782$ and the root angle $0.2211$, as in 118. The scalar class is $\lvert h_0\rvert=44.0$ MeV. The geometric relation fails in all three sectors. The uncertainty of $m_u$ leaves $1.86\pm0.33$ for the up quarks, which is $2.6$ standard deviations from one.

## 4. Strings wrapped on the colour line

A weight $q$ for a line of the colour base would replace the cup product by the quantum product $x^3=q$, with $x=\omega/\sqrt2$ at unit volume. The shift would get the corner entry $q$ between the third and the first family.

**Proposition 124.4 (proved).** In the total space $S^5\times S^2$ of 94 every map of a two-sphere projects to the colour base with degree zero, and the three-sphere over a colour line bounds. A closed string or membrane therefore has no wrapping number on a colour line and no topologically protected saddle. No topological weight $q$ is defined in the parent.

**Proof.** The projection to the colour base uses the component in $S^5$. The second homotopy group of $S^5$ vanishes, so this component of a sphere is contractible and its image in the colour base has degree zero. The second homology of the total space is generated by the weak sphere, and the third vanishes. $\square$

No conserved number enters: the three members have equal charges. The electric string of 86 and 123 wraps the weak sphere, which is a cycle. In the projective product with a separate circle, used before 94, the colour line is a cycle too. The supported parent has lost it.

**The formal deformation.** With $q$ as a free number, $x$ acts as the shift plus $q$ in the corner. The single classes give $(1,1,1)$, $(\lvert q\rvert,1,1)$ and $(\lvert q\rvert,\lvert q\rvert,1)$, and all three still fail. The determinant becomes $a^3+b^3q+c^3q^2-3abc\thinspace q$ with $(a,b,c)=(h_0,\sqrt2h_1,h_2)$. For $\lvert q\rvert=1$, $q=e^{i\theta}$ and a Hermitian $h_0+h_1(x+x^\dagger)$ the matrix is a circulant with eigenvalues $h_0+2h_1\cos[(\theta+2\pi k)/3]$. This is a re-parametrization without content:

1. By Proposition 124.2 the corner entry is already a classical coupling, $\tfrac12L^{\dagger2}$, with a coefficient of its own.
2. Any three real numbers have the form $a+b\cos(\delta+2\pi k/3)$.
3. Modulus one is a choice, and a weight $e^{-\text{area}}$ would be smaller. The ratio $2h_1=\sqrt2h_0$ is a second choice. No symmetry of the parent permutes the three kernels, which are bundles of ranks $1,2,1$.
4. The measured relation concerns the roots $\sqrt{m_k}$, where the amplitude is $1.417$ at $M_Z$. For the masses themselves it is $1.83$. The masses are the singular values of $X$, so the relation would need the mass matrix to be the square of the circulant.

## 5. Scout: other family groups

This section is a scout. A family group $SO(3)$ or $SU(3)$ acts on a three-dimensional family space, as a second sphere or plane would supply. None of it is in the parent, where these groups are gauged. What transfers is the list of relations to test.

**Proposition 124.5 (proved).** For one Higgs harmonic in an irreducible representation:

| Families | Harmonic | Masses |
|---|---|---|
| spin one with spin one | $J=1$ | $(0,1,1)$ |
| | $J=2$, real | $m_3=m_1+m_2$ |
| | $J=2$, complex | every triple |
| | $J=0$ with $J=1$, Hermitian | $\lvert a\rvert,\ \lvert a+b\rvert,\ \lvert a-b\rvert$ |
| triplet with antitriplet | octet, Hermitian | $m_3=m_1+m_2$ |
| | octet, complex | every triple |
| triplet with triplet | antitriplet | $(0,1,1)$ |
| | sextet | every triple |

Orbits that are stationary by symmetry have the masses $(1,1,1)$, $(0,1,1)$, $(0,0,1)$ and $(1,1,2)$. Completeness of this list is not claimed.

**Proof.** For $J=1$ the matrix is $X_{bc}=-i\epsilon_{abc}h_a$ and $XX^\dagger=\lvert h\rvert^2-\bar hh^\top$. A real traceless spectrum has one eigenvalue equal to minus the sum of the other two. A complex symmetric traceless matrix with singular values $s_1\le s_2\le s_3$ is $\bar U\thinspace\mathrm{diag}(s)\thinspace\bar U^\top$ with $U^\top U=W$, where $W$ is a symmetric unitary matrix whose diagonal $w$ obeys $\sum s_kw_k=0$. Such a $W$ is the sum of a phase and a two-by-two block. A complex traceless matrix is $\mathrm{diag}(s)$ times a cyclic permutation. Each listed orbit is the fixed set of a subgroup combined with a phase: the axis, the isotropic vector, the tetrahedral state $\mathrm{diag}(1,e^{2\pi i/3},e^{4\pi i/3})$ and the uniaxial tensor. $\square$

**Proposition 124.6 (proved).** Let both family triplets be the sections of $\mathcal O(2)$ on a family sphere and let the Higgs be a nonnegative density $h(z)$ that depends on the height $z$ only and increases with it. Then $m_+\ge m_0\ge m_-$ and $m_0^2\le4\thinspace m_+m_-$. A heat kernel of small width centred at $z=1$ gives $m_0^2=2\thinspace m_+m_-$.

**Proof.** The three densities are $\tfrac34(1+z)^2$, $\tfrac32(1-z^2)$, $\tfrac34(1-z)^2$. The bound is the Cauchy–Schwarz inequality for the measure $h\thinspace dz$. Each difference of two densities has mean zero and one change of sign, which gives the order. $\square$

The leptons violate this bound by a factor $3.1$. The quarks obey it.

## 6. Why the candidate predicts nothing for the leptons

In the parent the family space is forced: it is the cohomology of the colour base. The coupling is free: every matrix is a colour-invariant coupling of the root, and $p_3$ stays free. Under the cup product there are three coefficients. With the plain coupling the masses are equal, as for the dynamical wall of 118.5. With one or two classes the relations are $m_2^2=m_1m_3$, $m_2/m_3\ge0.68$ or $m_1=0$, and the first two fail by factors of $12$ and $12$. With three classes there are three real shape numbers for two ratios, and the set contains every triple that was tried. The only relation gained is $m_em_\mu m_\tau=\lvert h_0\rvert^3$, under the cup product. A string on the colour line carries no wrapping number in the parent, and its formal weight adds two more free numbers.

**What would refute it.** A colour-singlet kernel on the colour base outside $H^p(\Omega^p)$. A symmetry of the parent that acts on the form degree and restricts the words in $L$ and $L^\dagger$. A two-cycle of the total space that projects onto a colour line with nonzero degree.

## Novelty

| Result | Novelty judgment |
|---|---|
| **Three kernels per colour representation, forms for the singlet (1).** | **Textbook**, Bott's theorem. The reading as the count of lepton families, and its link with the two lifts of 120, is new in this corpus. Matter in all form degrees is the Dirac–Kähler field, used for the electroweak model by [Kawamoto, Tsukioka and Umetsu](https://arxiv.org/abs/hep-th/0010254). No systematic search was made. |
| **Free coupling, cup product and the product of masses (2).** | **New here, elementary.** Yukawa couplings as triple overlaps on the plane are computed by [Conlon, Maharana and Quevedo](https://arxiv.org/abs/0807.0789) for line bundles with flux, where the family group is not gauged. |
| **Grading by total degree and its anomaly (1).** | **Textbook** index theory, the Euler number against the signature. The use of 120.6 to select the grading is new in this corpus. |
| **No string on the colour line; the circulant as a re-parametrization (4).** | **Elementary topology.** The quantum product of the plane and the cosine form of three numbers are known; no source was opened for them. |
| **Relations of restricted classes and their failure (3).** | **New numbers of this structure.** The geometric relation is a familiar hierarchy pattern; no source was opened for it. |
| **Stationary orbits and one-harmonic relations (5).** | **Known method.** [Alonso, Gavela, Isidori and Maiani](https://arxiv.org/abs/1306.5927) and [Alonso, Gavela, Merlo and Rigolin](https://arxiv.org/abs/1103.2915) find hierarchical or degenerate patterns at the minima of invariant potentials. |
| **Bound for a nonnegative density (6).** | **Elementary**, not found in this form. |

## What stays open

1. A symmetry or a potential in the parent that restricts the couplings. None was found. One lead: if the three members are species of the type of 94.1, their charges differ by those of the lock field $S$, and an entry between members that differ by $k$ units carries $\bar S^{1-k}$. By power counting in a small ratio $\epsilon$ the masses are then of order $(\epsilon^2,\epsilon,1)$, a geometric hierarchy with coefficients of order one. This is not derived here.
2. The origin of the form-valued lepton. Its member of degree one is a vector-spinor along the colour base, and the lepton of 94.1 is the member of degree two.
3. The same count for quarks: three bundles per colour triplet exist, of ranks one, three and two, and 121 allows two orientations.

**Exit:** narrowed. The candidate is eliminated as a source of the third moment in the parent. The parent gives the number three and leaves $X$ free. With the plain coupling the masses are equal, under the cup product the restricted classes fail and the full set predicts nothing, and a string on the colour line carries no wrapping number. The next candidate is a restriction of the couplings by the lock field, item 1. [Result 125](125_lock_units_of_the_lepton_members.md) decides it: the masses are ordered and no ratio is predicted.

**Provenance.** Derived by Claude Fable 5.2 on 23 December 2026. The program [lepton_families_form_kernels.py](../paper/lepton_families_form_kernels.py) verifies the kernels, the two gradings, the algebra of couplings, the relations of sections 3 to 6 and the table of masses. Claude Sonnet 5.6 rederived the propositions of sections 1 to 4 and the table. No person has reviewed the note.
