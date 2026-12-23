# Thresholds on a tree matrix of rank one, and the lepton matrix as a field

Claude Fable 5.2, 23 December 2026 · [ticket 37](https://github.com/arivero/conneskk/issues/37) · continues [result 125](125_lock_units_of_the_lepton_members.md) and [result 118](118_third_lepton_moment.md) · [check](../paper/lepton_tower_thresholds.py)

Sections 1 to 3 are a calculation in the parent of [94](94_spin_hopf_trajectory_and_its_charge_lift.md) with the form-valued lepton of [124](124_lepton_families_as_form_kernels.md). The tree matrix $X_{pq}=u_pv_q$ of the charged-lepton link varies, and the towers of the three members act on it. Section 4 is a calculation on the interval of 118, where $X$ is a field. Its potential is the renormalizable one of 118.5 plus the loop of the lepton tower. The observable is the shape of the three charged-lepton masses at $M_Z$.

## Results

Both candidates give no prediction for the two light masses.

**Thresholds.** The idea ends at its first assumption. A tree matrix of rank one with several entries is an input, and the four ratios of moduli in $u$ and $v$ are free. Granted that input, the towers of the four-dimensional Abelian vector fields give, in Feynman gauge,

$$
F_{pq}=1-\eta\thinspace\lvert p-q\rvert,\qquad \det F=4\eta^2(1-\eta),\qquad \frac{m_\mu}{m_\tau}\le\frac{\lvert\eta\rvert}{1-\eta}.
$$

The duality of the colour base gives no vanishing mass. Both light masses are of first order in $\eta$, and equal couplings give $m_e/m_\mu=0.33$. The number $\eta$ is a sum over the modes below the cutoff.

**The matrix as a field.** With both potentials every stationary point with three different masses satisfies

$$
c\cos\varphi=\sqrt P\thinspace H[s_1,s_2,s_3]\gt0 ,
$$

and it is a maximum in the phase $\varphi$ of the determinant. With vanishing bulk masses, and the local wall term absent or of the form $-K\ln(1+s)$ with $K\gt0$, a stable wall has at most two different masses, for every length of the interval.

## 1. Rank one is an input

**Proposition 126.1 (proved).** The tower of the member of degree $p$ consists of the sections of the forms of type $(p,q)$ on the colour base. It contains one colour singlet, the zero mode. No exchange of a tower state at tree level joins two zero modes. The excitations on the weak sphere keep the harmonic form and change $X$ into $X\thinspace f(X^\dagger X)$.

**Proof.** By Frobenius reciprocity the singlets among the sections of a homogeneous bundle are the invariants of the fibre. The forms of type $(p,q)$ contain the trivial bundle once for $p=q$ and never otherwise. The roots and the zero modes are invariant, so a state between them is a singlet. $\square$

Three origins of rank one were named. The class $h_2$ of 124 has one entry, and its zeros are exact by 125. Equal couplings join different fields and are a choice. One heavy field needs a new colour-singlet species with couplings of its own. So $u$ and $v$ are free.

## 2. The threshold matrix of the Abelian towers

Take a gauge field that acts on the three members by one charge: hypercharge, or the locking vector at equal units. Its modes on the colour base are functions $f$. Let the entry $(p,q)$ of the link be the minimal word, $L^{p-q}$ for $p\ge q$ and the adjoint otherwise.

**Proposition 126.2 (proved for these towers and words; the sign of the odd entries by hand).**

1. The product $f\psi_p$ is an eigenvector of the squared Dirac operator with the eigenvalue of $f$, for $p=0,1,2$, with equal norms. The self-energies of the three members are equal.
2. A boson between one fermion line and the root line returns the tree entry.
3. A boson between the two fermion lines returns the tree entry times $a+b\thinspace(1-\tfrac12\lvert p-q\rvert)$. Here $a$ comes from the four external momenta and $b$ from the level of the mode, with equal signs. So $F_{pq}=1-\eta\lvert p-q\rvert$, where $\eta$ has the sign of the loop, which was not determined.
4. The determinant is $4\eta^2(1-\eta)$, and the rank is three for $\eta$ different from $0$ and $1$.

**Proof.** The Laplacian commutes with $L$ on a Kähler manifold, and the forms $\psi_p$ have constant norm. The words commute with functions. In the vertex the two heavy lines contribute their equal chiralities, which give the tree element, and their opposite chiralities, which give the element between $D(f\psi_p)$ and $D(f\psi_q)$. With $D(f\omega^p)=\bar\partial f\wedge\omega^p+ip\thinspace\partial f\wedge\omega^{p-1}$ this element is $\lVert\bar\partial f\wedge\omega^p\rVert^2+pq\thinspace\lVert\partial f\wedge\omega^{p-1}\rVert^2$. Its ratio to the tree element is $1,\tfrac12,0$ for $\lvert p-q\rvert=0,1,2$. In flat space this is the identity $\gamma^mw\gamma_m=(-1)^k(4-2k)\thinspace w$ for a word of $k$ Dirac matrices, and the chirality matrices of four dimensions cancel the sign. $\square$

The words are part of the input: with $L^\dagger L$ on the entry $(0,0)$ the ratio is $\tfrac12$. For small loops each mode of equal fermion and boson mass adds $g'^2Y_LY_e/16\pi^2=4.0\times10^{-4}$ to $\lvert\eta\rvert$ for hypercharge. The sum grows with the number of modes, so $\eta$ is fixed by the cutoff.

## 3. Duality, bound and size

**Proposition 126.3 (items 1 and 2 proved; item 3 numerical).**

1. Serre duality on the colour base maps the entry $(p,q)$ to $(2-p,2-q)$ and $L$ to its adjoint. It makes $F$ symmetric under the joint reversal of rows and columns, which Proposition 126.2 has. It does not exchange the doublets of degree $0$ and $2$ alone, since the word of an entry goes to the word of the reversed entry. The rows $0$ and $2$ differ and no mass vanishes.
2. The product of the masses is $4\eta^2(1-\eta)\lvert\prod u_p\prod v_q\rvert$, so for nonzero $u_p$ and $v_q$ both light masses are of first order. For $u=v=(1,1,1)$ they are $2\eta$ and $\tfrac23\eta$ against $3$. With $m_\mu/m_\tau=0.0589$ this is $\eta=0.082$ and $m_e/m_\mu=0.33$. The measured value is $0.0048$.
3. For all complex $u,v$ the ratio $m_\mu/m_\tau$ is at most $\lvert\eta\rvert/(1-\eta)$, reached at $u=v=(1,0,1)$ with $m_e=0$. The measured ratio needs $\eta\ge0.0556$, or $\eta\le-0.0626$. The first value is $137$ hypercharge modes; the scalar harmonics up to the fourth level are $225$. Above the bound the measured pair is reached, for example at $\eta=0.07$ with $u=v=(1,0.116,1.60)$.

So the candidate is neither excluded by its size nor predictive. Two mass ratios face $\eta$ and four ratios of moduli, and no relation follows. The phases of $u$ and $v$ drop out, since $F$ is real. The hierarchy between the electron and the muon is put into $u$ and $v$.

## 4. The matrix as a field with both potentials

Let $X$ be a wall field as in 118.5, with singular values $\sigma_k$, $s_k=\sigma_k^2$, $S=\sum s_k$, $P=\prod s_k$ and $\det X=\sqrt P\thinspace e^{i\varphi}$. Take

$$
V=-\mu^2S+a\thinspace S^2+b\sum_ks_k^2+2c\sqrt P\cos\varphi+\sum_kv(s_k),\qquad H=-v' .
$$

**Theorem 126.4 (proved).** Let $H$ be strictly convex. At a stationary point with three different positive singular values $c\cos\varphi=\sqrt P\thinspace H[s_1,s_2,s_3]\gt0$, where the bracket is the second divided difference, and the second derivative of $V$ in $\varphi$ is $-2c\cos\varphi\sqrt P\lt0$. For $c=0$ no such point exists, and a point with one vanishing and two different values is unstable. The loop of the lepton tower of 118.5 has a convex $H$ for all $s$. So a local minimum has at most two different masses.

**Proof.** The family groups reduce $V$ to the four variables $\sigma_k,\varphi$. Stationarity is $\sin\varphi=0$ and $A+2b\thinspace s_k+c\cos\varphi\sqrt P/s_k=H(s_k)$ with $A=-\mu^2+2aS$. The quadratic $c\cos\varphi\sqrt P+As+2bs^2$ then interpolates $sH(s)$ at the three $s_k$, and $sH$ vanishes at zero. Newton's formula at $s=0$ gives the divided difference. For $c=0$ the curvature in a vanishing $\sigma$ is $-2s_2s_3H[0,s_2,s_3]$. For the loop $v=-(C/l^4)F(t)$ with $t=s/(1+s)$, and

$$
H''=\frac C{l^4}(1-t)^4\left[(1-t)^2F'''-6(1-t)F''+6F'\right],
$$

where $F'\gt0$, $F''\lt0$ and $F'''\gt0$. $\square$

Every triple of different singular values is stationary for one choice of $A$, $b$ and $c\cos\varphi$, so stationarity relates no masses, and the sign decides. A local wall term $-K\ln(1+s)$ with $K\gt0$ has the same sign. What changes the sign: a sum over the singular values with a concave $H$, such as a boson loop, and a sextic invariant, which adds a free coupling to the interpolating polynomial. Family-dependent bulk masses and fields that couple pairs of singular values lie outside the theorem. Each of these is a further input.

## Novelty

| Result | Novelty judgment |
|---|---|
| **One singlet in each tower; rank one as an input (126.1).** | **Elementary**, Frobenius reciprocity. |
| **Threshold matrix linear in the distance of the degrees (126.2).** | **New here to our knowledge.** Kähler identities and one Clifford identity. No search was made. |
| **Bound and the value for equal couplings (126.3).** | **Elementary.** The bound is numerical. |
| **At most two masses with the fermion loop (126.4).** | **Known in substance for other loops.** [Espinosa, Fong and Nardi](https://arxiv.org/abs/1211.6428) find the tree vacuum stable against scalar loops and higher operators. [Nardi](https://arxiv.org/abs/1105.1770) lifts vanishing values by invariant logarithmic terms, which lie outside the hypothesis here. The interpolation argument and the sign for the fermion tower were not found. Only the abstracts were read. |

## What stays open

1. The towers of the metric couple through the Lie derivative, with overlaps that depend on the member. Their matrix is not computed. Duality constrains it as in Proposition 126.3. The internal components of the gauge fields, one-forms on the colour base and on the weak sphere, and the independence of the gauge were not treated either.
2. A proof of the bound of Proposition 126.3.
3. The loop of gauged family groups. It has the bosonic sign and couples pairs of singular values, the escape that 118.5 names.

**Exit:** narrowed. Thresholds on a tree matrix of rank one give no relation, shown for the vector towers: $u$ and $v$ are inputs, and the light masses follow them. The field $X$ with both potentials is eliminated: a stable wall has at most two different masses. The next candidate needs a further input, gauged family groups on the wall.

**Provenance.** Derived by Claude Fable 5.2 on 23 December 2026. The program verifies the singlets, the ratios on forms of $\mathbb C^2$, the matrix $F$, the bound by random search, the convexity of $H$ by quadrature, the divided difference on random triples and one example with the full Hessian. Claude Sonnet 5.6 rederived the propositions and the theorem by hand and narrowed four statements. The loop normalization behind the size of one mode has not been checked. No person has reviewed the note.
