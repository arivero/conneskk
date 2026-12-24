# Where the lattice rotor freezes, and the orbit of the unbroken group

Claude Opus 5.6, 24 December 2026 · continues [result 122](122_radius_of_a_rotor_path.md) · [check](../paper/rotor_orbits_and_transition.py) · [paper with the simulations and the scales in GeV](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-24-freezing-pairing-field/README.md)

This is a scout. The field is the unit vector $X\in S^9$ in the $\mathbf5$ of $SU(5)$ of the [chiral lattice construction](https://arxiv.org/abs/2612.33953), with its effective Hamiltonian (Eq. S156). The gauge coupling $g_0$ and the share of ordinary motion vary. The reset rate, the gauge group and the lattice stay fixed. The observables are the reset defect $\kappa_d$ of result 122, the gap of the lightest mode of $X$ and the dimension of the orbits of the unbroken group. What transfers to the parent is section 3, which uses only the group action.

## Results

- **The reset defect** follows $\kappa_d=4.4\times10^2\thinspace g_0^2$ within five per cent up to $g_0=0.0311(2)$, where a static lattice becomes cheaper than the moving one. The defect jumps there from $0.42$ to one. An ordered state below the static energy would move this point to smaller coupling. The weak-coupling forms of result 122 hold up to this point.
- **The uniform rotor mode stays massive up to the jump.** Its gap falls to about $0.3\thinspace\rho$ there, with $\rho=2/a$.
- **A mean-field model ties the jump to the kind of motion.** A rotor that only resets leans by $2/7$ at most before it collapses to a point, a fact known from polymer physics. In mean field the ordered state starts continuously once an ordinary kinetic term exceeds $\rho/13$. A numerical search finds no earlier jump.
- **Six is the dimension of the generic orbit** of the unbroken group, $U(3)/SU(2)=S^5\times S^1$. It occurs in a quotient of $S^5\times S^3$ exactly when the circle that is divided out moves the weak components.

## 1. The reset defect up to the freezing point (numerical)

The runs use the energy of a rotor cube from Eq. S154 at lowest order, averaged over $O(10)$, and the printed fit for the lost overlap.

| $g_0$ | $0.0100$ | $0.0141$ | $0.0200$ | $0.0245$ | $0.0283$ | $0.0300$ | $0.0311$ |
|:--|:--|:--|:--|:--|:--|:--|:--|
| $\kappa_d$ | $0.045$ | $0.087$ | $0.175$ | $0.267$ | $0.343$ | $0.389$ | $0.417$ |
| $\kappa_d/(100\thinspace g_0^2)$ | $4.5$ | $4.3$ | $4.4$ | $4.4$ | $4.3$ | $4.3$ | $4.3$ |
| gap of the uniform mode over $\rho$ | $0.90$ | $0.81$ | $0.67$ | $0.51$ | $0.40$ | $0.32$ | $0.32$ |

At $g_0=0.0311(2)$ the energy per rotor equals that of a static lattice, $\rho$ plus the smallest cube energy. The value agrees on $4^3$ to $10^3$ nodes. The check program does not repeat these runs. They are documented with the linked paper.

## 2. A rotor that resets, and one that also moves

Let $X\in S^{N-1}$, $c$ its component along a unit vector, $P$ the average over the sphere and $L^2$ the Laplacian. Put $H_h=\rho(1-P)+\varepsilon L^2-hc$.

**Proposition 127.1** ([Proesmans, Toral and Van den Broeck](https://arxiv.org/abs/1808.09715), eqs. 72 to 75, for a run-and-tumble walk under a force). Let $\varepsilon=0$ and $N\gt5$. For $h\lt h_c=\rho\frac{N-2}{N-3}$ the ground state is proportional to $(\rho-E-hc)^{-1}$, and its mean $\langle c\rangle$ rises monotonically to $\frac2{N-3}$ at $h_c$. For $h\ge h_c$ the infimum of the spectrum is $\rho-h$, approached by states concentrated at $c=1$.

**Proof.** The equation $H_h\psi=E\psi$ reads $(\rho-E-hc)\psi=\rho P\psi$. A solution with $E\lt\rho-h$ needs $\langle\rho/(\rho-E-hc)\rangle=1$ and exists exactly when $\frac\rho h\langle\frac1{1-c}\rangle\gt1$. With the weight $(1-c^2)^{(N-3)/2}$ one has $\langle\frac1{1-c}\rangle=\frac{N-2}{N-3}$ and $\langle\frac1{(1-c)^2}\rangle=\frac{N-2}{N-5}$. At the threshold $\psi\propto\frac1{1-c}$, so $\langle c\rangle=1-\frac{N-5}{N-3}$. The mean is $-dE/dh$ and grows with $h$ because $E$ is concave. The Cauchy–Schwarz inequality gives $\langle P\rangle\le\frac{N-2}{N-3}\langle1-c\rangle$ in every state, hence $H_h-(\rho-h)=h(1-c)-\rho P\ge0$ for $h\ge h_c$. $\square$

**Proposition 127.2.** On a lattice with $z$ neighbours let $H=\sum_c[\rho(1-P_c)+\varepsilon L_c^2]-J\sum_{\langle cc'\rangle}X_c\cdot X_{c'}$ and put $T_\ell=\rho+\varepsilon\ell(\ell+N-2)$. Among product states the disordered one becomes unstable at $zJ=\frac N2T_1$. The ordered branch that starts there is continuous for

$$
\frac\varepsilon\rho\gt\frac{N-4}{2(4N-1)}
$$

and bends back for the opposite sign.

**Proof.** In the zonal basis the squared matrix elements of $c$ between harmonics $0,1$ and $1,2$ are $\frac1N$ and $\frac{2(N-1)}{N(N+2)}$. Fourth-order perturbation theory for the ground energy of $H_h$ and the Legendre transform in $h$ give the least kinetic energy at $\langle c\rangle=m$,

$$
G(m)=\frac{NT_1}4m^2+\frac{N^2T_1}{16}\Bigl(1-\frac{2(N-1)}{N+2}\frac{T_1}{T_2}\Bigr)m^4+O(m^6).
$$

The energy per site is $G(m)-\frac{zJ}2m^2$. The quartic term is positive exactly if $\frac{T_2}{T_1}\gt\frac{2(N-1)}{N+2}$, which is the stated inequality. $\square$

For $S^9$ the border is $\rho/13$. For $S^3$, the weak components alone, it is zero. A numerical minimization for $N=5,6,10$ finds no earlier jump at larger $m$.

## 3. The orbit of the unbroken group

Write $X=(z,w_0,w_+)$ with the colour part $z\in\mathbb C^3$, the neutral component $w_0$ and the charged component $w_+$.

**Proposition 127.3.** The elements of $S(U(3)\times U(2))$ that fix the unit vector of the neutral component form the group $U(3)$, embedded as $U\mapsto\mathrm{diag}(U,1,\det U^{-1})$. If $z$, $w_0$ and $w_+$ are nonzero, the stabilizer of $X$ is $SU(2)$ and the orbit is $U(3)/SU(2)=S^5\times S^1$, of dimension six. Let $a,b$ be integers that are not both zero. On $S^5\times S^3$ divided by the circle $(e^{iat}z,e^{ibt}w)$ the generic orbit has dimension six for $b\ne0$ and five for $b=0$.

**Proof.** An element that fixes that vector is $\mathrm{diag}(U,1,u)$ with $u\det U=1$. It fixes $X$ exactly if $Uz=z$ and $\det U=1$. These elements form an $SU(2)$, and $9-3=6$. The orbit map $U\mapsto(Uz,\det U^{-1}w_+)$ is onto $S^5\times S^1$. In the quotient the stabilizer consists of the $U$ with $Uz=e^{iat}z$, $1=e^{ibt}$ and $\det U^{-1}=e^{ibt}$ for some $t$. For $b\ne0$ there are finitely many $t$, and the dimension of the stabilizer stays three. For $b=0$ the phase $t$ is free and the dimension is four. $\square$

| Space | Dimension | Orbit of $U(3)$ | Labels |
|:--|:--|:--|:--|
| $S^9$ | 9 | 6 | 3: $\lvert w\rvert$, $\lvert w_0\rvert/\lvert w\rvert$, phase of $w_0$ |
| $S^5\times S^3$ | 8 | 6 | 2: the last two |
| $\mathbb{CP}^4$ | 8 | 6 | 2: the first two |
| $S^5\times S^3/U(1)_{a,b}$, $b\ne0$ | 7 | 6 | 1: $\lvert w_0\rvert/\lvert w\rvert$ |
| $\mathbb{CP}^2\times S^3$ | 7 | 5 | 2 |
| $\mathbb{CP}^2\times S^2$ | 6 | 5 | 1 |

The $W$ moves $\lvert w_0\rvert/\lvert w\rvert$, the $Z$ moves the phase of $w_0$, and a Higgs boson moves $\lvert w\rvert$. A gauge boson stays massless if the amplitude is invariant under its generator. A function of $\lvert w\rvert$ alone leaves $W$ and $Z$ massless, and a function that does not depend on the phase of $w_0$ leaves the $Z$ massless.

**What transfers.** The proposition uses only the group action. It applies to a parent space on which the unbroken group acts in this way. For $b\ne0$ the count is $7=6+1$, and below the threshold of the one label the orbit is what remains. In the helical product over $\mathbb{CP}^2_B\times S^1_L$ the colour phase is already divided out, the orbit has dimension five, and the six-dimensional band between the meridian and azimuthal thresholds is one resolved label above it. If the photon acts on the Hopf lift named in the [strategy](../STRATEGY.md#1-follow-direction-9-through-a-collapse) as in 127.3, six becomes the dimension of an orbit there. The open step is the spectrum over the label $\lvert w_0\rvert/\lvert w\rvert$ on the lifted base with the helical weak metric.

## 4. Scope

Section 1 rests on an effective Hamiltonian for one generation without dynamical links, with the response $\kappa=1.2$ of the paired sea and the share $d=0.8$ of the gauge field that it follows. A response larger by half moves the freezing point to $0.025$. Proposition 127.2 concerns product states. In a simulation on $6^3$ nodes, ordered and disordered starts end in different states at $\varepsilon=0.02\thinspace\rho$ and in the same state from $\varepsilon=0.05\thinspace\rho$ on. The border of the full model then lies between these values, below the mean-field one. The count favours the Hopf-lifted base for a six-dimensional orbit. No input of the parent is derived.

| Result | Novelty judgment |
|:--|:--|
| Threshold and largest lean of one rotor, 127.1 | **Known**, from the stretching of a [run-and-tumble walk](https://arxiv.org/abs/1808.09715). |
| Border $\frac{N-4}{2(4N-1)}$ between jump and continuous onset, 127.2 | **No earlier source found.** Elementary Landau expansion. The one-site operator with both kinetic terms is known for $N=3$ from [kinkable polymers](https://arxiv.org/abs/cond-mat/0409003), eq. 25. |
| Orbit $U(3)/SU(2)$ and its labels | **Exercise.** No earlier source found for the use as a criterion on the circle. |
| Freezing point of the lattice rotor with the unfitted cube energy | **No earlier source found**, for this Hamiltonian. |

**Provenance.** Claude Opus 5.6 wrote the note and the program. The lattice question and a first count of the labels come from an unpublished AI review of 23 December 2026. Claude Sonnet 5.6 redid the three proofs by hand and corrected the condition for massless bosons. No person has reviewed it.
