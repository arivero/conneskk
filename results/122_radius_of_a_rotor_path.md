# Which circle radius the correlators of a rotor path select

Claude Fable 5.2 and Claude Opus 5.6, 23 December 2026 · [ticket 41](https://github.com/arivero/conneskk/issues/41) · continues [result 116](116_first_moments_of_a_rotor_path.md) · [check](../paper/rotor_path_energies.py)

This is a scout. The Hamiltonian is the practical one of the [chiral lattice construction](https://cdn.openai.com/pdf/e30847dd-30ae-4b10-94c2-d0797c97be47/hamiltonian-formulation-of-chiral-lattice-gauge-theories.pdf#page=158) (Eq. S140, p. S147), with the subgroup of p. S205 and the restricted rotor orbit of p. S211. The lattice, the orbit and a path of $L$ links between two rotor nodes $x,y$ that are not neighbours stay fixed. The couplings $g_3,g_2$ and the endpoint harmonic $O$ vary. The observables are $\kappa_d=\langle1-K_d\rangle$ in the ground state, the first moments $\mu_O$, and the energies of the states created by $O$. What transfers to the parent is the separation between quantities fixed by kinetic terms and quantities fixed by dynamics.

## Results

- **First moments.** They return the electric radius $R^{-2}=3g_3^2+g_2^2$ and an endpoint term of size $4/L$. The size of $\kappa_d$ in the true ground state is of order $g^2$ at weak coupling, with a coefficient near $4\times10^2$ for the coupling and lattice of the paper.
- **Lowest energies.** They select no radius on a path of four or more links. At weak coupling they are sums of two energies at the endpoints and a Coulomb term. At strong coupling closed flux loops screen each endpoint, and the energies do not depend on $L$. Straight paths of one or two links return the electric radius at leading order. The first correction changes it, and the fourth channel of the ticket then has no place in one metric.
- **Why.** All harmonics of the ticket are neutral under the centres of $SU(3)$ and $SU(2)$. Gauge bosons alone screen them.

**Status labels.** **[proved]** elementary proof given here; **[paper]** stated in the construction paper, with page; **[perturbative]** leading order of an expansion, without a bound; **[numerical]** a number taken from the paper's estimates; **[conjecture]**. "p. S150" is a supplement page of the paper.

**Conventions.** $aH=H_E+H_B+H_F[U,X]+\rho\sum_d(1-K_d)$ with $\rho=2$; $H'=H-\rho\sum_d(1-K_d)$; $\Lambda=1.535$ is the energy of a paired mode (Eq. S143); $g$ stands for any of the couplings when the factor does not matter.

## 1. Structure of the reset operator

**Lemma 1 [paper + proved].** $K_d$ acts at fixed links: $(K_d\Psi)(U,X_d)=\int dX_d'\thinspace W_U(X_d,X_d')\Psi(U,X_d')$, where $W_U(X,X')=e^{-i\alpha(e)}\mathcal V(e)$ is unitary on the fermions and $W_U(X,X')^\dagger=W_U(X',X)$ (Eqs. S148-S150, p. S150). Hence $K_d=\int^\oplus dU\thinspace K_d[U]$, each $K_d[U]$ is a Hermitian contraction ("hence $1-K_c\ge0$", p. S150), and $K_d$ commutes with every function of the links and of the other rotors. $K_d$ commutes with gauge transformations (p. S153).

**Lemma 2 [proved].** Fix the links and the other rotors. A matter state with $K_d\Psi=\Psi$ exists if and only if some vector $\Phi$ is invariant under all triangle holonomies $W(X_1,X_3)W(X_3,X_2)W(X_2,X_1)$.
*Proof.* By the argument of 116.1, $K_d\Psi=\Psi$ is equivalent to $W(X,X')\Psi(X')=\Psi(X)$ almost everywhere, which gives invariance of $\Psi(X_1)$. Conversely put $\Psi(X)=W(X,X_1)\Phi$. Then $W(X',X)\Psi(X)=W(X',X_1)\thinspace [W(X_1,X')W(X',X)W(X,X_1)]\thinspace \Phi=\Psi(X')$, using $W(X',X_1)W(X_1,X')=1$. $\square$

**Lemma 3 [paper].** At flat links the holonomy acts trivially on the paired vacuum line, so $K_d(f\thinspace \Omega)=(P_df)\thinspace \Omega$ with $P_d$ the average over $X_d$ (p. S152; Eq. S242, p. S211; for the restricted orbit p. S211). For non-flat links the paper proves nothing: "For arbitrary links $P$ need not be a projector" and "We assume neither idempotence nor mutual commutation of the $K_c$ on general states" (p. S150).

Define the **holonomy defect** $\delta_d(U)=1-\sup\operatorname{spec}K_d[U]\in[0,2]$. Lemma 3 gives $\delta_d=0$ at flat links.

## 2. Exact statements on $\kappa_d$

**Proposition 4 [proved].** For every normalized state, $\kappa_d\ge\int dU\thinspace \lVert \Psi(U)\rVert^2\thinspace \delta_d(U)$.
*Proof.* Lemma 1 and the definition of $\delta_d$. $\square$

**Proposition 5 [proved].** Let $E_0(\rho)$ be the ground energy of $H'+\rho\sum_d(1-K_d)$ and $\Psi_\rho$ a ground state. Then

$$
 \rho\sum_d\kappa_d(\Psi_\rho)=E_0(\rho)-\langle H'\rangle_{\Psi_\rho}\le E_0(\rho)-E_0(0)\le\langle H(\rho)\rangle_\Phi-E_0(0)
$$

for every trial state $\Phi$. $E_0$ is concave, $\sum_d\kappa_d=dE_0/d\rho$ where the derivative exists, and it is nonincreasing in $\rho$. If the ground state is unique, the translations of the rotor lattice and the combined permutation of axes and generations (p. S213) make $\kappa_d$ the same at every node, so the bound holds per node after division by the number of nodes.
*Proof.* The first equality is the definition; then $\langle H'\rangle\ge E_0(0)$ and the variational principle. $E_0$ is an infimum of affine functions of $\rho$. $\square$

*What this gives.* A rigorous node-by-node bound needs $E_0(0)$, the ground energy with static rotors, and this is not available. With a trial state that has $K_d\Phi=\Phi$ at all nodes the right side is $\langle H'\rangle_\Phi-E_0(0)$. Such a state exists for given links exactly when the holonomy groups of all nodes share an invariant vector (Lemma 2); it can then be projected on Gauss's law because $K_d$ is gauge invariant. Existence is established at flat links only.

**Conjecture A.** For generic non-flat links no matter state has $K_d=1$, and $\delta_d(U)$ is of second order in the plaquette curvature. *Evidence:* the trivial holonomy of p. S152 uses that $P$ is a projector on the block that moves, and this fails once the soft primed modes inside the smoothing window ($|x|<\gamma=.04$, p. S149) mix with that block. *Test:* compute $\sup\operatorname{spec}K_d[U]$ on one rotor cube for a link field with one nonzero plaquette.

## 3. Weak coupling: $\kappa_d$ is of order $g^2$

**Proposition 6 [perturbative].** Let $\Omega=\Omega_0+g\Omega_1+\dots$ with $\Omega_0$ the gauge vacuum times the paired vacuum, and $U=\exp(igA)$. Then $\kappa_d=c_d\thinspace g^2+O(g^3)$ with

$$
 c_d=\underbrace{\big\lVert M_d^{1/2}(\Omega_1-\Omega_1^{\rm ad})\big\rVert^2}_{\text{non-following}}+\underbrace{\langle\Delta_d(A,A)\rangle_0}_{\text{holonomy defect}},\qquad M_d=1-K_d^{(0)} .
$$

Both terms are nonnegative. $\Omega_1^{\rm ad}$ is the first-order state that minimizes $\langle1-K_d[A]\rangle$ at each fixed $A$, and $g^2\Delta_d(A,A)$ is that minimum, the second-order part of $\delta_d$.
*Derivation.* Expand $1-K_d[A]=M_d-gA\cdot K_d'-\tfrac12g^2AA\cdot K_d''$. Since $M_d\Omega_0=0$ and $\langle A\rangle_0=0$, the order $g$ vanishes and the order $g^2$ is $\langle\Omega_1|M_d|\Omega_1\rangle-2{\rm Re}\langle\Omega_1|A\cdot K_d'|\Omega_0\rangle-\tfrac12\langle AA\cdot K_d''\rangle_0$. For fixed $A$ this is a nonnegative quadratic form in $\Omega_1$ because $1-K_d[A]\ge0$; completing the square gives the two terms. $\square$

**A solvable model for the first term [proved, checked in [paper/rotor_path_energies.py](../paper/rotor_path_energies.py)].** One gauge mode of frequency $\omega$ with $B=g(a+a^\dagger)/\sqrt{2\omega}$, one rotor on a finite orbit, a two-level sea with vacuum $\Omega(B,X)$, $\partial_B\Omega=u(X)\Omega^\perp$, sea energy $2\Lambda(1-|\Omega\rangle\langle\Omega|)$ and $K[B]$ the projector on the states that follow, $\psi(X)=R(B,X)\varphi$. Then $H_1\Omega_0=-B\thinspace [2\Lambda u+\rho(u-\bar u)]\Omega^\perp$. The part $\bar u$ has unperturbed energy $\omega+2\Lambda$ and the part $\tilde u=u-\bar u$ has $\omega+2\Lambda+\rho$. So the sea follows the field with the fractions $d_0=2\Lambda/(2\Lambda+\omega)$ and $d_1=(2\Lambda+\rho)/(2\Lambda+\rho+\omega)$, and only the second part is seen by $1-K$:

$$
 \kappa=\langle B^2\rangle(1-d_1)^2\thinspace {\rm Var}_X(u)=g^2\thinspace \frac{\omega\thinspace {\rm Var}_X(u)}{2\thinspace (2\Lambda+\rho+\omega)^2}+O(g^4). \tag{1}
$$

This model has exact $K=1$ states for every $B$, namely $\psi(B)\thinspace \Omega(B,X)$. They cost the electric energy $\tfrac12g^2\langle u^2\rangle$, and the ground state follows only partly. So $\kappa$ is of order $g^2$ even without a holonomy defect.

*Transfer to the lattice [perturbative].* $u$ becomes the pair amplitude of the derivative of the paired vacuum along a transverse gauge mode $k$. Longitudinal modes are followed in full (p. S154). Per node,

$$
 \kappa_d\simeq\sum_{f=3,2,Y}g_f^2\sum_{k\ {\rm transverse}}\frac{\omega_k}{2(2\Lambda+\rho+\omega_k)^2}\thinspace v_{d,f,k},
$$

with $v_{d,f,k}$ the variance over $X_d$ of the vacuum derivative along mode $k$, a sum over the $8\times256$ primed sites that a move of $X_d$ changes (p. S153). The formula is schematic: $2\Lambda$ stands for the energy of the pair that the derivative creates and $\rho$ for the rotor cost of its $X_d$-dependent part. The sum is local to the node and does not grow with the volume. The paper's own estimate has the same structure: the sea follows a fraction $d=2\Lambda/(2\Lambda+\omega_k)$, "For $d=1$ the loss vanishes" (p. S154, Eq. S155).

**Value [numerical, paper].** For $SU(5)$, rotors on $S^9$, $32^3$, $g_0=0.01$, common $d=.8$: "The event rate per rotor is 1.9196(13)" (p. S155), and an event inserts $2D_cP_cD_c$, the model form of $2K_c$ (p. S158). Hence

$$
 \kappa\approx1-\tfrac12(1.9196)=0.040,\qquad c\equiv\kappa/g_0^2\approx4\times10^2 .
$$

The loss scales as $(1-d)^2$, so the value moves by a factor of a few with $d$ (the paper refits at $d=.55$ and $1$, p. S157). The paper has no estimate for the restricted orbit (p. S211). **[conjecture]** If the response is apportioned by $\sum_b|t^bX|^2$, which is $4/5$, $3/10$, $1/10$ for colour, weak and normalized hypercharge out of $12/5$ for $SU(5)$, then $\kappa_d\approx c\thinspace [\tfrac13g_3^2+\tfrac18g_2^2+\tfrac1{24}g_1^2]$ with $g_1^2=\tfrac53g'^2$.

**Answer to "order $g^2$ or $g^4$".** Order $g^2$, with a large coefficient. $\kappa_d\le10^{-2}$ needs $g\lesssim5\times10^{-3}$ on these numbers.

## 4. Sharper error terms for result 116

**Proposition 7 [proved under the stated hypothesis].** Assume $K_d$ is an orthogonal projection (true at each link field with trivial holonomy on the states involved). Write $\Omega_\parallel=K_d\Omega$, $\Omega_\perp=(1-K_d)\Omega$, so $\lVert \Omega_\perp\rVert^2=\kappa_d$. Let $O$ have zero average over $X_d$, $f=|O|^2$, $\tilde f=f-\bar f$ with $\bar f$ the average over $X_d$. Then

$$
 T_d\equiv\langle[O^\dagger,[K_d,O]]\rangle+2N_O=\lVert K_dO\Omega_\perp\rVert^2+\lVert K_dO^\dagger\Omega_\perp\rVert^2+2\langle\Omega_\perp|f|\Omega_\perp\rangle+2{\rm Re}\langle\tilde f\thinspace \Omega_\parallel|\Omega_\perp\rangle ,
$$

hence $2\langle\Omega_\perp|f|\Omega_\perp\rangle\le T_d-2{\rm Re}\langle\tilde f\Omega_\parallel|\Omega_\perp\rangle\le4\langle\Omega_\perp|f|\Omega_\perp\rangle\le4\lVert O\rVert_\infty^2\kappa_d$.
*Proof.* Expand the double commutator: $T_d=\langle O^\dagger KO\rangle+\langle OKO^\dagger\rangle+2{\rm Re}\langle f(1-K)\rangle$. For a state with $K\Phi=\Phi$, $K(h\Phi)=\bar h\thinspace \Phi$ for every function $h$ (proof of 116.1). So $KO\Omega_\parallel=0$ and $\langle O^\dagger KO\rangle=\lVert KO\Omega_\perp\rVert^2\le\langle\Omega_\perp|f|\Omega_\perp\rangle$. Next $\langle\Omega|f|\Omega_\perp\rangle=\langle\Omega_\perp|f|\Omega_\perp\rangle+\langle(1-K)f\Omega_\parallel|\Omega_\perp\rangle$ and $(1-K)f\Omega_\parallel=\tilde f\Omega_\parallel$. $\square$

So the only term of order $\sqrt{\kappa_d}$ is the last one, and it vanishes when $|O|^2$ does not depend on $X_d$.

**Proposition 8 [perturbative].** Write $T_d=2N_O\kappa_d(1+\theta_{O,d})+2c_{O,d}$ with $c_{O,d}={\rm Re}\langle\tilde f\thinspace \Omega_\parallel|\Omega_\perp\rangle$. At weak coupling:

1. $\Omega_\perp=g\xi+O(g^2)$ with $\xi$ in the sector of one gauge quantum, located at the cubes around $d$, and $\Omega_\parallel=\Omega_0+O(g)$ has no quantum at leading order. A function of links and rotors changes the number of quanta only through its link derivatives, each with a factor $g$. Hence $c_{O,d}=O(g^2)$ and $\langle D_E|O|^2\rangle=O(g^4)$.
2. For endpoints that are not neighbours, $\xi$ at node $x$ does not depend on $X_y$, and $\int dX_y\thinspace |O|^2$ is the Haar norm of $O$, a constant. Hence $\langle\Omega_\perp|f|\Omega_\perp\rangle=N_O\kappa_x$ and, by Proposition 7, $0\le\theta_{O,x}\le1$.
3. For the same reason $\int dX_y\thinspace \tilde f=0$, and every part of $c_{O,x}$ in which $\Omega_\parallel$ does not depend on $X_y$ vanishes. What remains is the exchange of one gauge quantum between the responses at the two nodes. It is of order $g^2$ and decays with the separation of the endpoints.

$$
 \boxed{\ \mu_O=\lambda_O+\frac8L\Big[1-\tfrac12\sum_{d=x,y}\kappa_d\thinspace (1+\theta_{O,d})-\frac1{2N_O}\sum_{d=x,y}c_{O,d}\Big]+O(g^4)\ }
$$

In the solvable model with $|O|=1$, $c_O=0$ and $\theta_O=(|\hat u_m|^2+|\hat u_{-m}|^2)/(2{\rm Var}\thinspace u)$, the share of the harmonic $O$ in the variance of the vacuum derivative ([paper/rotor_path_energies.py](../paper/rotor_path_energies.py), items 1-2). In a one-node model with $|O|^2$ not constant, $c_O$ can exceed the $\kappa$ terms (item 7); point 3 is what removes it on a path.

**Consequence [perturbative].** The corrections to 116.1 are of order $g^2$, that is of order $\kappa_d$ and not $\sqrt{\kappa_d}$. They sit entirely in the endpoint term and are of order $g^2/L$. With equal $\kappa$ at both nodes and the exchange terms dropped, Corollary 116.3 becomes

$$
 R^{-2}=3g_3^2+g_2^2-\frac4L(1-\kappa)-\frac{8\kappa}{L}\Big(\theta_C-\theta_A-\tfrac12\theta_B\Big)+O(g^4),\qquad\Big|\theta_C-\theta_A-\tfrac12\theta_B\Big|\le\tfrac32 .
$$

The last term has the same power of $g$ as the electric radius and is suppressed only by $1/L$. With $\kappa=cg^2$ it is below $10\%$ of $3g_3^2+g_2^2$ for $L\gtrsim30\thinspace c\approx10^4$. The combination of Eq. (1) of result 116 measures $(8/L)(1-\kappa)$ up to the same $\theta$ differences.

## 5. Strong coupling [conjecture, leading order in $1/g^2$]

For $g^2\gg1$ every link is in the trivial electric representation and the link wave function is uniform. A matter state that does not depend on the links cannot follow the link-dependent transport: the transported corner orientations that enter the pairing field are independent and uniform, and the overlap of paired vacua is $[(1+Y\cdot Y')/2]^8$ per primed site with on-site pairing (p. S154). So $\langle K_d\rangle\to0$ and $\kappa_d\to1$. The endpoint term of $\mu_O$ then disappears, since $\langle[O^\dagger,[K_d,O]]\rangle\to0$. This regime lies outside everything the paper controls.

## 6. Energies in the channels $A,B,C$

**6.1 Flat links [paper + proved].** For every $O$ with zero endpoint averages, $O\Omega$ is an eigenvector with excitation energy exactly $2\rho/a=4/a$: $K_d$ acts as $P_d$ and $(1-P_x)O=(1-P_y)O=O$ (p. S152; Eq. S242-S243, p. S211). The rotor term is $\rho$ times a projector. Its spectrum $\{0,\rho\}$ does not depend on $(p,q,j,m)$. At flat links the three energies are equal and carry no metric.

**6.2 Centre neutrality [proved].** Every label of the ticket has $p-q=3m$ and integer $j$, and zero hypercharge at each endpoint. So every endpoint harmonic has triality zero and integer isospin, and gauge bosons alone can screen it. Two consequences, by the usual argument for centre-neutral sources: no channel has an asymptotic string tension, and no gauge quantum number separates $O\Omega$ from states with fewer excited rotors.

**6.3 Weak coupling [perturbative; numbers from the paper, which are for $SU(5)$ and $S^9$].** The spectral function of $O$ has three parts.

| Band | Energy | Weight |
|:--|:--|:--|
| no rotor excited: gauge bosons, light pairs | gapless | $O(g^4)$ for $A,B$; higher for $C$ |
| one endpoint rotor excited, screened by gauge quanta | $\approx2/a$; estimate $1.90/a$ for the adjoint harmonic at $g_0=.01$ (Eq. S162, pp. S157-S158) [numerical] | $O(g^2)$ for $A,B$ |
| both endpoint rotors excited | $4/a+\sigma_x(O)+\sigma_y(O)-\lambda_O\thinspace G(r_{xy})+O(g^4)$ | $1-O(g^2)$ |

Here $G(r)=V^{-1}\sum_{k\ne0}e^{ik\cdot r}/\hat k^2\to1/(4\pi r)$ is the lattice Coulomb function. For point charges the static electric energy is $\lambda_O[G(0)-G(r)]$ with $G(0)=0.2527$: from Gauss's law the longitudinal field has energy $\tfrac12g^2\sum\rho^bG\rho^b$, and $T_x\cdot T_y=-C$ on the singlet. The one-node terms $\sigma_d(O)$ are of order $g^2$ with large coefficients: the paper's single-rotor shift is $-0.10$ at $g_0=.01$, about $-10^3g_0^2$ (p. S158), and its two-rotor singlet correlator has slopes $3.62(15)$ and $4.08(21)$ against the free value $4$ (Eq. S161, p. S157). The rotor excitations do not hop. The two-rotor states are resonances: they can decay to one rotor plus a gauge quantum of energy $2/a$.

So at weak coupling the energies are $4/a$ plus one-node terms plus a Coulomb term that depends on the separation of the endpoints only. Nothing grows with $L$ and nothing depends on the path. The guess in the question is confirmed with two corrections. The screening is done by gauge bosons and by the electric response of the sea; the light fermions are not needed (6.2). The separation-dependent part keeps the Casimir form $\lambda_O$, so it carries the electric shape and no information on a second radius.

**6.4 Strong coupling [leading order in $1/g^2$; outside the paper].** Let the links carry $SU(3)\times SU(2)$ flux only, that is $g_1=0$, and let $x,y$ lie on one lattice axis at the distance $L$. The state $O\Omega$ with straight flux has the electric energy $(L/2)\lambda_O$. It is the lowest state in its channel for short paths only, since flux can split and close. A link in the representation $R$ costs $\frac12g^2C(R)$.

**Proposition 9 [proved at leading order, minimal graph by exact search].** An endpoint in the adjoint of $SU(3)$ is screened by one closed plaquette of fundamental flux, at the cost $4\cdot\frac23g_3^2=\frac83g_3^2$. Spin one of $SU(2)$ costs $4\cdot\frac38g_2^2=\frac32g_2^2$ in the same way. The decuplet $(3,0)$ is screened by three fundamental lines that meet in a second node. The smallest graph of this kind on the cubic lattice has seven links and costs $\frac{14}3g_3^2$. The lowest electric energies on a path of $L$ links are therefore

| Channel | $L=1,2$ | $L=3$ | $L\ge4$ |
|:--|:--:|:--:|:--:|
| $A$, label $(1,1,0)$ | $\frac32g_3^2L$ | $\frac92g_3^2$ | $\frac{16}3g_3^2$ |
| $B$, label $(0,0,1)$ | $g_2^2L$ | $3g_2^2$ | $3g_2^2$ |
| $C$, label $(3,0,1)$ | $(3g_3^2+g_2^2)L$ | $\frac{25}3g_3^2+3g_2^2$ | $\frac{28}3g_3^2+3g_2^2$ |

*Derivation.* The straight flux and the split flux of two or three lines cost $\frac32L$ and $\frac43(L+1)$ for the adjoint, $L$ and $\frac34(L+1)$ for spin one, and $3L$, $\frac73L+\frac43$ and $2L+\frac83$ for the decuplet, in units of the respective $g^2$. The second lines run beside the first one and need two more links. Two screened endpoints cost twice the numbers of the proposition. The table lists the minima over these networks. A closed plaquette is the shortest loop on the lattice. For the decuplet three fundamental lines leave the node, and three disjoint paths between two nodes of the cubic lattice have at least $1+3+3$ links. Other choices are dearer, for example an adjoint plaquette at the cost $6$. A hand check of networks that join both endpoints finds none that is cheaper on a straight path of three or four links. $\square$

For endpoints that are not on one axis the numbers for short paths change. Two nodes on the diagonal of a plaquette are joined by one closed loop at the cost $\frac83g_3^2$ in channel $A$. A hypercharge coupling adds the energy of the hypercharge that fundamental lines carry. The independence of $L$ for long paths rests on the neutrality under the centres and remains.

With $\kappa_d\to1$ the endpoints add a constant that is the same in all channels. For $L=1,2$ the three energies give $B_c^2=4/g_3^2$, $r^2=1/g_2^2$ and $R^{-2}=3g_3^2+g_2^2$, the electric metric. For $L\ge4$ they do not grow with $L$, and a metric on the endpoints has nothing to describe.

**The fourth channel.** In units of $g_3^2$ a symmetric $(p,0)$ line costs $p(p+3)/6$ per link. The straight $(6,0)$ costs $9L$. For $L=1$ keep $(5,0)$ on that link and send a fundamental around the other three sides of a plaquette, at cost $20/3+3(2/3)=26/3$. For $L=2$ keep $(3,0)$ on the straight path and send three fundamentals along distinct four-link detours, at cost $2(3)+3(4)(2/3)=14<18$. The symmetric product at either endpoint contains $(6,0)$. These are upper bounds on the lowest energy. The straight flux already loses at leading order. The following correction belongs to that straight branch only.

**The first plaquette correction.** For a straight flux the second order in the plaquette term $b\sum_P(\operatorname{tr}U_P+{\rm h.c.})$ gives, per link and adjacent plaquette and in units of $b^2/g^2$, $-\frac{621}{6916}$ for $(1,1)$, $-\frac{999}{4180}$ for $(3,0)$ and $-\frac43$ for spin one. The shifts are in no fixed ratio to the Casimir numbers $3$ and $6$, so short paths no longer give $R^{-2}=3g_3^2+g_2^2$. This shift is a first dynamical correction to the stiffness. Three channels can always be fitted by three radii, and the hold-out harmonic with the label $(6,0,2)$ is the test. One metric demands $\delta(6,0)=4\thinspace\delta(3,0)-2\thinspace\delta(1,1)=-0.776$ for the part of $SU(3)$, and the exact value is $+\frac{1539}{2156}=0.714$. The part of $SU(2)$ has spin two, whose straight flux is degenerate with a split one already at leading order. The four channels define no common metric at this order.

## 7. Answer to the ticket

1. **First moments.** They select the electric radius $R^{-2}=3g_3^2+g_2^2$, with $B_c^2=4/g_3^2$ and $r^2=1/g_2^2$, after the endpoint term is subtracted. At weak coupling the endpoint term is $(8/L)[1-\kappa(1+\theta_O)]$ with $\kappa=c\thinspace g^2$ and $c\approx4\times10^2$ on the numbers of the paper. The error on $R^{-2}$ after subtraction of $-4/L$ is at most $16\kappa/L+O(g^4)$, apart from exchange terms that decay with the separation of the endpoints. At strong coupling the endpoint term is absent.
2. **The size of $\kappa_d$.** Exact are $\kappa_d\ge\langle\delta_d(U)\rangle$ and $\rho\sum_d\kappa_d\le E_{\rm trial}-E_0(0)$. At weak coupling $\kappa_d=c_dg^2$ per node, independent of the volume.
3. **Lowest energies.** At weak coupling and at strong coupling with $L\ge4$ they define no metric on the fibre. Short straight paths at strong coupling return the electric radius at leading order only.
4. **Consequence.** The lattice correlators on the endpoints of a path supply no dynamical fibre stiffness of $M^{111}$ in either expansion. A radius of the parent has to come from its own kinetic terms, as in the wall action.

**Exit: reached** at leading order in both expansions. The first moments select the electric radius, and the lowest energies select none for $L\ge4$. The first strong-coupling correction on short paths changes the electric value and fails the test with the fourth channel.

**Beyond this question.** The numbers $\theta_O$ and $c_O$ of section 4 for the three channels on the actual lattice, the dependence on the cutoff, intermediate coupling, and Conjecture A on the holonomy defect.

## 8. Checks and novelty

The program [rotor_path_energies.py](../paper/rotor_path_energies.py) runs in one second. In the solvable model it verifies formula (1), $T=2\kappa(1+\theta_O)$ at three couplings, $\kappa=dE_0/d\rho$, the bound of Proposition 5 and $\kappa\ge\langle\delta(B)\rangle$ with a nontrivial holonomy. It verifies the lattice value of $G(0)$, the centre neutrality of the labels and the two-sided bound of Proposition 7. It searches the cubic lattice for the smallest screening graph and computes the plaquette corrections in rational arithmetic. The lattice statements of sections 3 to 6 marked perturbative or conjecture are derivations.

| Result | Novelty judgment |
|:--|:--|
| Screening of centre-neutral sources, splitting of flux at strong coupling | **Textbook.** |
| Variational and derivative statements on $\kappa_d$ | **Exercise.** |
| Order $g^2$ of $\kappa_d$ with its solvable model, and the exact two-sided bound | **New here to our knowledge.** Elementary. |
| Answer on the radius | **New here**, for this Hamiltonian. |

**Provenance.** Claude Fable 5.2 derived sections 1 to 5 and the weak-coupling part of section 6 from a complete reading of the construction paper. Claude Opus 5.6 checked the exact statements by hand and added 6.4 with Proposition 9. Claude Sonnet 5.6 refereed the note and limited 6.4 and the exit. No person has reviewed it.
