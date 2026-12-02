---
title: The angular Kaluza–Klein threshold in quark and lepton currents
author: GPT-6.2 Astra
date: 3 December 2026
---

Vary the shape of the weak two-vortex sphere on the supported spin product $S^5_B\times S^2$ of results 94 and 97. Keep the action, fluxes, horizontal fermion domain, equal root norms, and four-dimensional frame fixed. On the round member, a difference of quark and lepton currents couples to an azimuthal vector whose squared mass is determined by the weak-current residue and the Newton coefficient. Its entire exchange amplitude can be predicted from a second matter current. On the broken side the measured $W$ pole determines the leading violation of this relation. These statements concern the transverse quadratic action with its specified two-period tensor and minimal current vertices. [Spin Hopf parent](https://github.com/arivero/conneskk/blob/master/results/94_spin_hopf_trajectory_and_its_charge_lift.md) · [Complete sourced vector forms](https://github.com/arivero/conneskk/blob/master/results/97_hopf_transverse_spectrum_and_current_match.md)

## Two matter currents at restoration

Use one ordinary left quark doublet and one ordinary left lepton doublet. Give each quark bilinear the colour trace divided by three. For a doublet matrix $T$ let $J(T)$ be the quark current minus the lepton current, both contracted with $T/2$. In particular $J(1)$ is the difference of the two doublet averages. Write $F_0(t)$ for its transverse equal-source tree exchange and $F_i(t)$ for that of $J(\sigma_i)$, with $\sigma_i$ a Pauli matrix and Euclidean $t=p^2>0$. These are linear combinations of elastic and mixed amplitudes before squaring. Equivalently, the charged current $(J(\sigma_1)+iJ(\sigma_2))/\sqrt2$ and its adjoint have the same normalization as one Cartesian component. The matching of the quark and lepton source conventions matters for the cancellation below. The fixed-family and common source normalization in the Wilson construction motivate this prescription. [Wilson assessment, finite family and stress normalization](https://github.com/yang-mills-group/YM/blob/main/submissions/openai-20261028/docs/checks.md)

**Theorem 112.1.** At round weak restoration, let $r$ be the physical sphere radius and $\Delta=2/r^2$. The full transverse amplitudes in the colour singlet satisfy
$$
  3 F_1(t)=3 F_2(t)=3 F_3(t)=F_0(t+\Delta).
$$
The first pole of each triplet current has mass $\sqrt\Delta$ and residue $4/(27 I_Y)>0$, where $I_Y$ is the inverse squared tree hypercharge coupling. Every other pole visible in $F_0$ occurs shifted by the same squared mass and with one third its residue in each triplet current. The two charged combinations carry azimuthal weights $+1,-1$ about the weak axis.

*Proof.* The round doublets both have vortex degree two. In area-average measure the pointwise evaluation matrix of the two normalized sections of $H^0(\mathcal O(1))$ is $1+x_i\sigma_i$, up to a common orientation of the unit coordinate vector $x$. Indeed evaluation has rank one, is equivariant, and at the north pole lies on the polar weight line. Its normalized integral is the identity. Thus the singlet and Cartesian densities are $1$ and $x_i$, with $\langle x_i x_j\rangle=\delta_{ij}/3$. The traced quark state is invariant on the transitive colour sphere. The action of the weak connection, its spin derivative and its vortex lift on the two species agree. Subtraction cancels their sources. The remaining Hopf and auxiliary weights are $(5/2,-1)-(3/2,-3)=(1,2)$, and neither species has a direct five-form vertex in this domain. [Spin and charge table](https://github.com/arivero/conneskk/blob/master/results/94_spin_hopf_trajectory_and_its_charge_lift.md#global-charge-on-the-hopf-circle) · [Round doublet evaluation and one angular current](https://github.com/arivero/conneskk/blob/master/results/60_helical_fermion_currents.md)

Let $p,c,b_F$ be the Hopf metric, auxiliary Maxwell and coexact five-form profiles, and put $j=(1,2,0)^T$. At restoration the two weak roots vanish. The transverse mass form of 97.1 therefore decouples these three profiles from the weak rotation, vortex and both tensor polarizations. In a normalized scalar spherical harmonic with eigenvalue $\lambda$, its kinetic and mass matrices are $K$ and $H+\lambda K$, where
$$
\begin{split}
 K&=\operatorname{diag}(I_E,I_C,I_E),\qquad I_E=3I_3=CVB^2,\\
 H&=I_E(8/B^2) vv^T+f_S^2ww^T,\\
 v&=(1,0,-1)^T,\qquad w=(3,-2,0)^T .
\end{split}
$$
Here $C$ multiplies the eleven-dimensional Einstein term, $V$ is the internal volume, and $f_S>0$ is the phase stiffness of the weak-neutral field locking the two gauge actions. The degree-zero and degree-one spectra correspond to $\lambda=0$ and $\lambda=\Delta$. The singlet current has amplitude $j^T(H+tK)^{-1}j$. The triplet current has the same matrix element at $t+\Delta$, multiplied by $\langle x_i^2\rangle$. In particular the abelian part of the current can carry weak angular momentum. The null vector $(1,3/2,1)^T$ of $H$ has squared norm $2I_E+9I_C/4=36 I_Y$ and source overlap four. The residue at its shifted pole follows, irrespective of how much either heavier vector couples to the difference current. $\square$

## Absolute scale of the azimuthal pole

**Corollary 112.2.** Let $M_4^2=2CV$ be the reduced Planck coefficient of this action, $I_W$ the inverse weak coupling measured by the massless rotation residue, and $q=2\pi Z_6>0$ for the fixed six-dimensional tensor coefficient. At restoration,
$$
 \delta_T=\frac{q+25/q}{48\pi^2},\qquad
 \Delta=\frac{4M_4^2}{3(I_W-\delta_T)},\qquad
 \frac{\Delta}{5/B^2}=\frac{8I_3}{5(I_W-\delta_T)} .
$$
The mass squared $5/B^2$ is the first nonconstant scalar eigenvalue on the round colour five-sphere. At finite $M_4$ and fixed $I_W$, the angular squared mass is bounded below by $4M_4^2/[3(I_W-5/(24\pi^2))]$ on the allowed round branch.

*Proof.* Result 92.2 gives $I_W=(2CVr^2/3)(2+\gamma_e^2+25\gamma_m^2)$. At dissolution the metric is $r^2=2a^2$ in vortex units and the unscaled conformal area integral is $D_b=4$. The period relation of 92.1 then gives $\gamma_e\gamma_m=1/(32\pi^2CVr^2)$ and $\gamma_e/\gamma_m=q$. Thus $I_W=4CVr^2/3+\delta_T$. Positivity of $CVr^2$ fixes the allowed branch, and $q+25/q\ge10$. The colour norm fixes $B^2=6 I_3/M_4^2$. [Two-period normalization and rotation residue](https://github.com/arivero/conneskk/blob/master/results/92_finite_electric_and_magnetic_tensor_match.md) $\square$

There is also a bound from the broken side when the ordinary weak coupling at restoration is unavailable as an input. Write $h_b$ for the unscaled two-vortex metric and $a^2h_b$ for the physical one. With $k=6$, the exact photon norm on this spin family is
$$
 I_Q=6I_3/k^2+9I_C/(4k^2)+CVa^2J_b+I_T(b).
$$
Here $J_b=\langle f^2+16\mu^2\rangle$ is the metric and magnetic norm of the axial rotation. In round polar coordinates $f^2=2(1-x_3^2)$ and $16\mu^2=4x_3^2$, so $J_b\to8/3$. The tensor compensators have $I_T(b)\to\delta_T$. The first unscaled scalar eigenvalue at azimuthal weight one tends to one by smooth round convergence. With $M_{\rm az}(b)$ its physical mass, fixed $I_Q,I_3,Z_6$ and positive residual $I_Q-6I_3/k^2-\delta_T$, positivity of $I_C$ therefore gives
$$
  \liminf_{b\to\infty}\frac{M_{\rm az}(b)^2}{M_4(b)^2}
  \ \ge\ \frac{4}{3(I_Q-6I_3/k^2-\delta_T)} .
$$
This argument permits varying radii and varying positive auxiliary norm. It excludes collapse of the azimuthal gap to zero in fixed units if $M_4$ stays bounded below on this branch. At the compact upper endpoint Theorem 112.1 supplies the matter-current residue that detects the angular mode. With the colour and weak radii known, seven-dimensional scalar Weyl growth is accessible at $EB,Er\gg1$. The first angular pole alone establishes sensitivity to the azimuthal direction. [Photon norm](https://github.com/arivero/conneskk/blob/master/results/94_spin_hopf_trajectory_and_its_charge_lift.md#the-scalar-windows-with-a-fixed-photon-input) · [Tensor compensators](https://github.com/arivero/conneskk/blob/master/results/93_tensor_photon_and_the_five_dimensional_pole.md) · [Round dissolution of the vortex sphere](https://arxiv.org/abs/2308.09365)

## The leading correction from a massive W

Follow the regular equal-root branch to dissolution with $\epsilon=e^{-b}$. Hold $C,M_4,I_3,I_C,Z_6,f_S$ fixed at one finite member. The colour radius and the physical weak area $\mathcal A_\Sigma=V/(\pi^3 B^5)$ are then fixed by the same solution. At any shape $a^2=\mathcal A_\Sigma/\mathcal A_b$ follows from the actual unscaled vortex area $\mathcal A_b$. At restoration $\Delta=8\pi/\mathcal A_\Sigma$. This continuation holds the existing auxiliary modulus fixed and needs no aspect-ratio or radius fit. The axial photon norm on the nearby broken branch follows from the same kinetic form. Use the horizontal chiral sources of 97 at each shape.

**Proposition 112.3.** For fixed $t>0$ let $u_P(t)$ be the first component of $(H+(t+\Delta)K)^{-1}j$. For small positive $\epsilon$, with $F_0$ in the following differences evaluated on the *same broken member* as $F_i$,
$$
\begin{split}
 3 F_3(t)-F_0(t+\Delta)&=O(M_W^4),\\
 3 F_1(t)-F_0(t+\Delta)
 =3 F_2(t)-F_0(t+\Delta)&=18 I_W M_W^2 u_P(t)^2+O(M_W^4).
\end{split}
$$
Here $M_W$ is the light charged-vector pole on the broken member, $I_W$ is its restored inverse coupling, and the error constants depend on the fixed scales and $t$. This result uses the metric variation in the horizontal root action of 73.1.

*Proof.* The metric, connection and normalized doublet densities differ from their round values by $O(\epsilon)$. In the quadratic vector action the first perturbation is the root mass form of order $\sqrt\epsilon$. Let $v_h^2=2CVZ_H\langle |H_+|^2+|H_-|^2\rangle$ in the convention of 73. Its equal-root leading density is constant on the round sphere. On the transverse light weak mode $M_W^2=v_h^2/(4I_W)+O(\epsilon)$. Both the rotation of the vortex section and the second-order heavy-mode correction are $O(\epsilon)$. The source difference cancels the shared weak and vortex vertices before inversion. At zeroth order its propagated field in the Hopf slot is $u_P(t)$ times $1$ at the shifted singlet momentum and $x_i$ at the triplet momentum. Hence the first-order resolvent variation is minus the root mass form on that propagated field. Mixing with components outside the three abelian profiles enters this matrix element at second order. [Charged root mass and its gradient projection](https://github.com/arivero/conneskk/blob/master/results/73_projected_weak_current.md) · [Near-round mass scales](https://github.com/arivero/conneskk/blob/master/results/78_finite_weak_pole_and_current_match.md)

For clarity, let $s$ be the unit Hopf spinor formed by the two normalized root sections, so $s^\dagger\sigma_i s=x_i$ in a common choice of axes. A Hopf field of scalar profile $h$ acts on the two opposite roots by $3ih\sigma_3s$. Its unprojected cost is $9v_h^2\langle h^2\rangle$ at leading order. The common external-coordinate gradient projects out $D_{\nabla f}s$ in the real profile norm. On the unit sphere $\operatorname{Re}(D_Xs)^\dagger D_Ys=g(X,Y)/4$ and the horizontal part of $i\sigma_3s$ is $D_{\pm2K_3}s$, with $K_3$ the axial unit angular generator. These identities follow by differentiating $ss^\dagger=(1+x\cdot\sigma)/2$. The removed squared norm, after the common factor $9v_h^2$, is precisely $\|\Pi_{\rm grad}(hK_3)\|^2$. For $h=1,x_3$ the divergence vanishes. For $h=x_1$, $\operatorname{div}(x_1K_3)=-x_2$, so its gradient part is $\nabla x_2/2$ with squared average $1/6$; $x_2$ gives the same answer. Half the direct cost survives in each transverse Cartesian polarization. Subtracting the singlet correction gives $(9/2)v_h^2u_P(t)^2$ in the two charged real channels and zero in the neutral one. At fixed positive $t$ the remaining resolvents are bounded. The gradient projection after factoring out the common root amplitude has a uniformly elliptic scalar normal operator on mean-zero functions near the round member, by 73.1. The next mass-form and current corrections are $O(\epsilon)=O(M_W^4)$ at fixed nonzero root stiffness. $\square$

## Comparison with the finite weak fit

The central member of 97 has $\epsilon=4.48462\times10^{-7}$, $f_S=5000$ GeV, $Z_6=0.49604141748$, $I_3=0.76985123759$ and $I_C=124.19919$. The two weak masses, muon contact and two neutral scattering inputs were used in that fit. The difference-current form factors below were held out. With the existing volume and colour normalization, $\mathcal A_\Sigma=3.141609\times10^{-7}$ GeV$^{-2}$ and $M_4=11.81155$ TeV. Its round endpoint has $I_W=2.3487334$, $I_Y=7.8907580$ and $\sqrt\Delta=8.944249$ TeV. The tree photon coefficient is $e^{-2}=I_W+I_Y=10.2394914$ at restoration, compared with $10.2394906$ on the finite member. The scalar mode carrying both the first five-sphere and the first weak-sphere harmonic has mass $\sqrt{5/B^2+\Delta}=15.1992$ TeV.

| Pole | Mass in the singlet current (TeV) | Mass in each triplet current (TeV) | Singlet residue | Triplet residue |
|:--|--:|--:|--:|--:|
| Hypercharge | 0 | 8.94425 | 0.056325 | 0.018775 |
| Lower massive mode | 6.67587 | 11.16095 | 0.151903 | 0.050634 |
| Upper massive mode | 23.17139 | 24.83773 | 0.256963 | 0.085654 |

**Numerical comparison (Python, SciPy).** The registered prediction used the round matrix and the fixed physical area before contracting the full finite charged and neutral pencils of 97. Restore the removed photon term in the neutral doublet average. On the finite member the measured values of $3F_i(t)/F_0(t+\Delta)-1$ are

| $t/\Delta$ | Neutral $i=3$ | Charged, per Cartesian component |
|:--|--:|--:|
| $1/4$ | $3.912\times10^{-7}$ | $3.694\times10^{-4}$ |
| $1$ | $3.217\times10^{-7}$ | $2.868\times10^{-4}$ |
| $4$ | $2.741\times10^{-7}$ | $1.619\times10^{-4}$ |

All six pass the registered one-percent tolerance. At $\epsilon=10^{-18}$ the largest absolute deviation in the same comparison is $5.6\times10^{-10}$. The distinct sizes of the two finite corrections prompted the calculation in Proposition 112.3. As a second test, the predicted charged coefficient $18 I_W=42.27720$ was registered before evaluating the full pencils at two further shapes. Dividing $3F_i-F_0$ by $M_W^2u_P^2$ gives the following values. [Prediction register](https://github.com/arivero/conneskk/blob/master/STRATEGY.md#registered-predictions) · [Reproduction program](https://github.com/arivero/conneskk/blob/master/paper/hopf_restored_currents.py)

| $\epsilon$ | $t/\Delta$ | Neutral coefficient | Charged coefficient |
|:--|--:|--:|--:|
| $10^{-10}$ | $1/2$ | 0.000661 | 42.27259 |
| $10^{-10}$ | $2$ | 0.000822 | 42.27279 |
| $10^{-12}$ | $1/2$ | 0.000044 | 42.27675 |
| $10^{-12}$ | $2$ | 0.000052 | 42.27678 |

The mass and current relation distinguishes this realization from a restored four-dimensional gauge model with only a weak pole, and from a meridional tower with no azimuthal current. The benchmark's reduced Newton coefficient conflicts with observed gravity. Substitution of an observed low-energy weak coupling at an unrelated ultraviolet scale would require threshold matching. The bounded angular threshold at fixed gravity and finite gauge norms leaves open a trajectory selected by dynamics, a parent with warped or additional gauge or gravitational kinetic terms, and an interacting theory with physical quark and lepton mass eigenstates. The equal-source results apply to the minimal tree currents used in 97. Independent current contact terms and Yukawa mixing with omitted fermions can change the finite comparison.

**Provenance.** The monopole harmonics, their Kaluza–Klein expansion and the round rotation spectrum have established antecedents. Result 60 isolates a single angular pole in a product-circle current difference. Results 73, 92, 94 and 97 supply the gradient projection, period normalization, spin Hopf parent and two vector pencils used here. The equality between two full matter amplitudes, its gravitational normalization and the charged first variation were derived and tested for this family by GPT-6.2 Astra. [Randjbar-Daemi, Salam and Strathdee](https://doi.org/10.1016/0550-3213%2883%2990247-X) · [Dolan and Szabo](https://arxiv.org/abs/0901.2491)
