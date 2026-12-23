# The open neutrino line of the fourth-colour exchange

This is a calculation on the chiral interval model of result 111. It answers [issue 39](https://github.com/arivero/conneskk/issues/39) with the [profiles, gauge norm and wall conditions](111_fourth_colour_current_on_the_chiral_interval.md) held fixed. On this wall member $B-L$ is a global symmetry. We ask whether a neutral odd operator can take a meson to a single lepton with $\Delta(B-L)=-1$. Such an operator exists. It is the fourth-colour exchange with one neutrino line left open. Its strength is the two-lepton coefficient of result 111, and the ratio of the charged to the neutral pion is $2:1$. The sum of both operator orders is equal on the three pions and vanishes on a one-gluon state. A second line, with the lepton of the weak doublet left open, has the ratio $1.50$ or $1.53$ on the two slabs, and only equal coefficients of the two right-handed channels restore $2:1$. The current is no supercharge and no accidental symmetry of the light fields, since both need a colour-octet spinor with the charges of a neutrino.

## Charges of odd operators

Let $n_i$ be the seven numbers $(2,2,2,2,0,1,1)$. The root $E_{ij}$ has the monopole degree $n_i-n_j$. Bosons on it have weak spins of the class $\frac12(n_i-n_j)$ modulo one, and spinors are shifted by one half. Let $b_i$ and $t_i$ be the diagonal entries of $B-L$ and $T_{3R}$, that is $b=(\frac13,\frac13,\frac13,-1,0,0,0)$ and $t=(0,0,0,0,0,-\frac12,\frac12)$.

**Proposition 117.1.** On every field of the adjoint parent the operator

$$
 Z=e^{2\pi iQ}\thinspace e^{i\pi(B-L)}\thinspace(-1)^F
$$

is an element of the centre of colour. It equals one on colour singlets.

**Proof.** The electric charge is $Q=T_3+\frac12(B-L)+T_{3R}$. The spinor shift of the weak spin cancels $(-1)^F$. On $E_{ij}$ the phase of $Z$ divided by $2\pi$ is then the difference of $\frac12n_i+b_i+t_i$ and $\frac12n_j+b_j+t_j$ modulo one, for bosons and spinors alike. These numbers are

$$
 \tfrac43,\quad\tfrac43,\quad\tfrac43,\quad0,\quad0,\quad0,\quad1 .
$$

Modulo one these are $\frac13$ on the colour indices and $0$ on the others. $\square$

Two consequences follow for colour-singlet operators, elementary or composite.

* A neutral operator with odd $B-L$ is fermionic, and a neutral fermionic operator has odd $B-L$. The charges asked for in the issue are the natural ones here.
* An odd charge with $B-L=0$ has half-integral electric charge. The Killing spinors of the round sphere are an example. They form a weak doublet with $Q=\pm\frac12$.

Two retained spinors have $Q=0$ and $B-L=-1$, the neutrino of the weak doublet on $E_{45}$ and the weak singlet $G_{46}$ of the second probe. The line opened first is the singlet. The line of the doublet follows after the tower. With equal end signs it has one right-handed zero mode, the neutrino singlet of 89.2, with the profile $g_{b,c_{\ell6}}$.

## The operator

Keep the four lowest left and right quark and lepton modes, and let $N_R(x,y)$ be the sphere-constant, weak-singlet part of $G_{46}$ on the interval, with $\int_Idy\thinspace|N_R|^2$ as external kinetic norm. Write $J_L$, $G_{\Delta^2}$ and $g_3$ as in Proposition 111.2, and

$$
 \chi_\nu(y)=\frac{g_3^2L}{2}\thinspace g_{b,c_{c6}}(y)\int_Idx\thinspace G_{\Delta^2}(y,x)\thinspace J_L(x) .
$$

**Proposition 117.2.** At zero ordinary Higgs expectation and zero momentum transfer the exchange of the complete fourth-colour tower gives $\int_Idy\thinspace\bar N_R\thinspace O_\nu+\hbox{h.c.}$ with

$$
 O_\nu(x,y)=2\chi_\nu(y)\left[(\bar u_Lu_R)\thinspace\nu_L+(\bar d_Lu_R)\thinspace e_L\right] .
$$

The density $\chi_\nu$ vanishes at both walls, so there is no wall contact at this order. The projection on the neutrino zero mode is $\int_I\chi_\nu\thinspace g_{b,c_{\ell6}}=C_\nu(0)$.

**Proof.** The derivation of 111.2 uses the constant angular density of the right singlets and the longitudinal profiles only through their product. Replace $g_{b,c_{\ell6}}(y)$ by a free variable at $y$. The left current of massless modes is conserved, so the longitudinal part of the massive vector drops out for every state of $N_R$. The internal components of the vector change the external chirality and cannot join two massless left lines. Excited sphere levels of $G_{46}$ carry weak spin and lie outside this operator. The Fierz identity $(\bar q_L\gamma_\mu\ell_L)(\bar N_R\gamma^\mu u_R)=-2(\bar q_Lu_R)(\bar N_R\ell_L)$ and the contraction of the weak index give the bracket. The Dirichlet kernel vanishes at the walls. $\square$

The operator $O_\nu$ is a left-handed spinor with $Q=0$ and $B-L=-1$. Its adjoint takes $\pi^-$ to $e^-$ and $\pi^0$ to $\nu$. The same construction with $E_{47}$ gives $O_e$ with charge $-1$ and coefficient $C_e$. The pair $(O_\nu,O_e)$ has $T_{3R}=\pm\frac12$, $B-L=-1$ and charges $(0,-1)$. These are the charges of the doublet of odd generators in [particles 2](https://github.com/arivero/particles/issues/2), with the right isospin in the role of isospin. On the reflected family of 111.3 the two coefficients are equal.

## One lepton and two leptons

Let $G_\pi=\langle0|P^3|\pi^0\rangle$ as in result 111.

**Corollary 117.3.** To leading chiral order the spinor amplitudes of $O_\nu^\dagger$ have the moduli

$$
 |\langle e^-|O_\nu^\dagger|\pi^-\rangle|=\sqrt2\thinspace|C_\nu|\thinspace G_\pi,\qquad
 |\langle\nu|O_\nu^\dagger|\pi^0\rangle|=|C_\nu|\thinspace G_\pi .
$$

The ratio of strengths is $2:1$. The pion term of the two-lepton form factor of result 111 is $|h_\nu(s)|=|C_\nu|G_\pi^2/(m_\pi^2-s)$ with the same coefficient.

**Proof.** The operators $\bar u_Rd_L$ and $\bar u_Ru_L$ contain half of the pseudoscalar densities, with $\langle0|\bar u\gamma_5d|\pi^-\rangle=\sqrt2\thinspace G_\pi$ and $\langle0|\bar u\gamma_5u|\pi^0\rangle=G_\pi$ up to phases. $\square$

**What protects the ratio.** The weak doublet index is contracted between the quark and the lepton, and the neutral pion contains $\bar uu$ with weight one half. The first statement is weak symmetry, the second is isospin of the strong interaction. Mixing of the neutral pion with the eta through the angle $\epsilon\approx0.01$ changes the ratio to $2/(1+\epsilon/\sqrt3)^2\approx1.98$. With nonet symmetry the strength of $\bar uu$ summed over the neutral pseudoscalars equals the charged one.

**Change of boundary data.** Both observables contain $C_\nu$ alone, so their ratio does not depend on the intercepts. Between the two slabs of result 111 the coefficient changes from $1.822$ to $0.963$ in units of $g_3^2r^2$.

## The tower

Let $\psi_k$ be the normalized right-handed functions of the neutrino tower for any self-adjoint choice of end signs, and $C_\nu^{(k)}=\int_I\chi_\nu\psi_k$.

**Proposition 117.4.** The total strength

$$
 S_\nu=\sum_k|C_\nu^{(k)}|^2=\int_I\chi_\nu(y)^2\thinspace dy
$$

is the same for equal and for opposite end signs of the neutrino bundle.

**Proof.** The functions $\psi_k$ are a complete orthonormal set in $L^2(I)$ for each choice, and $\chi_\nu$ does not depend on the choice. $\square$

| | $(h_c,h_\ell)=(0.20,-0.30)$ | | $(0.25,-0.45)$ | |
|:--|--:|--:|--:|--:|
| channel | $\nu$ | $e$ | $\nu$ | $e$ |
| $C/(g_3^2r^2)$ | 1.8223 | 1.5796 | 0.9630 | 0.8435 |
| $S/(g_3^4r^4)$ | 5.306 | 2.614 | 2.065 | 0.791 |
| share of the zero mode | 0.626 | 0.954 | 0.449 | 0.899 |
| share of the first excited level | 0.350 | 0.018 | 0.474 | 0.077 |
| its mass times $r$ | 1.015 | 1.003 | 1.028 | 1.001 |

**Flipped end signs.** Opposite end signs remove the massless neutrino. The lowest level is then a Dirac state with a mirror at the flipped wall. On the first slab its mass is $0.001/r$ if the left wall is flipped and $0.17/r$ for the right wall, which is closer to the profile. The shares are $0.626$ and $0.673$. The odd strength follows the localization of the profile and survives the loss of the strict zero mode. The lifted state takes part in decays of light mesons only if its mass is small enough. At $1/r=100$ TeV the value $0.001/r$ is $100$ GeV.

At fixed $C_\nu$, the low-energy normalization, the two slabs differ in the share of the zero mode. This is the independent observable of the tower.

## The open line of the weak doublet

Now leave the left lepton open. Its sphere level is the lowest one, since the excited levels of $E_{45}$ have higher weak spin. Let $\mathcal L^i(x,y)$ be the weak doublet with an arbitrary function on the interval, and

$$
 \chi^L_j(y)=\frac{g_3^2L}{2}\thinspace g_{2b,c_{c5}}(y)\int_Idx\thinspace G_{\Delta^2}(y,x)\thinspace J_j(x),\qquad j=6,7 .
$$

**Proposition 117.6.** The same exchange contains $\int_Idy\thinspace\bar{\mathcal L}_i\thinspace O_L^i+\hbox{h.c.}$ with

$$
 O_L^i=2\left[\chi^L_6\thinspace(\bar u_Rq_L^i)\thinspace N_R+\chi^L_7\thinspace(\bar d_Rq_L^i)\thinspace e_R\right] .
$$

The projections on the zero mode of the doublet are $C_\nu$ and $C_e$. The neutral component is an odd operator with $B-L=-1$. To leading chiral order

$$
 \frac{|\langle e^-|O_L^\dagger|\pi^-\rangle|^2}{|\langle\nu|O_L^\dagger|\pi^0\rangle|^2}=\frac{2\thinspace C_e^2}{C_\nu^2} .
$$

**Proof.** The kernel is symmetric, so opening the other end of the exchange gives the display with the densities exchanged. The operator is the adjoint of the local form of 111.2 for each right-handed channel. The meson matrix elements are those of 117.3. $\square$

The ratio is $1.503$ on the first slab and $1.534$ on the second. Weak symmetry fixes the two terms separately and leaves their relative size to the boundary data. The ratio $2:1$ needs $C_\nu=C_e$. This follows from right isospin at $h_6=h_7$, and also from the reflection of 111.3, where $h_6\ne h_7$. The sum of both orders is $2C_e^2$ on the charged and $2C_\nu^2$ on the neutral pions, so the pattern of a supercharge appears on the reflected family only. The shares of the zero mode in the total strength are $0.954$ and $0.741$ for the two channels on the first slab, $0.913$ and $0.592$ on the second.

## Is it a supercharge?

**Both orders on a matter source.** The operator $O_\nu$ takes $\pi^+$ to $e^+$ and $\pi^0$ to $\bar\nu$, and its adjoint takes $\pi^-$ to $e^-$ and $\pi^0$ to $\nu$. In units of $|C_\nu|^2G_\pi^2$ the one-lepton strengths are

| Pion | from $O_\nu^\dagger$ | from $O_\nu$ | sum |
|:--|--:|--:|--:|
| $\pi^-$ | 2 | 0 | 2 |
| $\pi^0$ | 1 | 1 | 2 |
| $\pi^+$ | 0 | 2 | 2 |

The sum is the same on the whole triplet. This is the pattern of the anticommutator of a supercharge on states of equal mass, and it follows here from isospin and the weak contraction.

**Both orders on a gauge source.** On a one-gluon state a supercharge with these charges creates a neutral spinor in the octet with $B-L=\pm1$. The adjoint of $A_6$ contains octets only in the block of the first three indices, where $B-L=0$. The one-particle strength on the gluon is therefore zero in both orders. The normalized translations of the matter and the gauge source differ, and $O_\nu$ is not a supercharge. The missing mode is an octet spinor with $Q=0$ and $B-L=-1$.

**Proposition 117.5.** Let an odd symmetry of the bulk action act locally on the bulk fields with a constant spinor parameter, and let two such transformations close on four-dimensional translations. In a rigid theory its parameter is neutral under every generator of the bulk gauge algebra, $B-L$ included.

**Proof.** The matrix with the entries $b_i$ is traceless, so $B-L$ is a generator of the bulk gauge algebra. Let the parameter $\varepsilon$ carry the charge $q$. The commutator of the odd symmetry with a gauge transformation of parameter $\Lambda(x,y)$, supported in the interior, is the odd transformation with parameter $q\Lambda\varepsilon$. This is a symmetry with an arbitrary local parameter. Two of them close on local translations, which a rigid theory does not have. So $q=0$. $\square$

The statement covers symmetries realized locally on the bulk fields. A symmetry of the low-energy theory can carry the global $B-L$ as an $R$ charge. The next statement tests this case.

**Proposition 117.7.** Let the light four-dimensional theory contain the gluons, and let all its couplings vanish in the ultraviolet. Let an odd charge be the integral of a local spinor-vector current of linearly realized light fields. Let it commute with colour, close on translations and be conserved up to terms of positive mass dimension. Then the light theory contains a spinor in the colour octet with the charges of this odd charge or of its adjoint.

**Proof.** Take a gluon state of the free ultraviolet theory. The anticommutator of the odd charge and its adjoint is a translation and does not vanish on it. So one of the two does not annihilate the state. In the limit of free fields an odd charge is bilinear in the fields and takes a one-particle state to a one-particle state. The result is an octet, since the charge commutes with colour. Its helicity differs from one by one half, and a rigid local theory has no particle of helicity $\frac32$. The gluon is neutral, so the spinor has the charges of the odd operator. $\square$

No field of the adjoint parent, light or heavy, is a colour octet with $B-L\ne0$. The current is therefore no accidental symmetry of the light sector.

## Consequence and exit

If the neutrino singlet is light and belongs to the first family, $O_\nu$ gives the decay $\pi^-\to e^-\bar\nu_R$. Its rate relative to the ordinary mode is $C_\nu^2B_0^2/(2G_F^2V_{ud}^2m_e^2)$ with $B_0=m_\pi^2/(m_u+m_d)$. An excess below $0.2$ percent in $\pi\to e\nu$ requires $C_\nu\lt1.3\times10^{-10}\ {\rm GeV}^{-2}$ at $2$ GeV. For $g_3^2\approx0.8$ this puts $1/r$ above $106$ TeV on the first slab and $77$ TeV on the second, before the running of the scalar density, which strengthens the bound.

**The electron channel is stronger.** The term $(\bar d_Rq_L)\thinspace e_R$ of the doublet line contains the ordinary neutrino in $\bar{\mathcal L}$. It interferes with the ordinary amplitude of $\pi\to e\nu$, which is suppressed by the electron mass. The relative change of the rate is

$$
 \frac{\sqrt2\thinspace C_eB_0}{G_FV_{ud}\thinspace m_e}
$$

for a relative phase of zero or $\pi$. A change below $0.2$ percent requires $C_e\lt2.9\times10^{-12}\ {\rm GeV}^{-2}$ at $2$ GeV. For $g_3^2\approx0.8$ this puts $1/r$ above $660$ TeV on the first slab and $480$ TeV on the second. This bound needs no light singlet neutrino. It assumes that quark and lepton of the exchange belong to the first family.

**A viable extension.** The missing mode has the charges of a gluino in a theory whose $R$ symmetry is lepton number. A gaugino has $R=1$ by definition, and it is neutral. Such [models](https://arxiv.org/abs/1107.4634) [exist](https://arxiv.org/abs/1210.0541) in four dimensions. The gluino mass then pairs it with the spinor of an adjoint chiral field, and lepton number stays conserved. By 117.5 the bulk $B-L$ commutes with a local odd symmetry. A realization on the interval would need an $R$ symmetry there, broken together with $B-L$ to their sum. It is named here and not constructed.

**Exit:** reached. The interval supports the odd insertion, as an open line of the fourth-colour exchange with fixed residues in both weak channels. The additional prediction is the one-lepton strength, equal to the coefficient of the lepton pair, with the bounds above from $\pi\to e\nu$. The line is no supercharge, and the specific missing mode is an octet spinor with $Q=0$ and $B-L=\pm1$. The viable extension is named, and its construction on the interval is a separate problem. The comparison with the current of [PionGap](https://github.com/arivero/piongap/issues/11) and with the other mechanisms is in the [synthesis of the joint programme](https://github.com/arivero/chatpublic/blob/main/discussions/2026-12-23-baryon-mass-supersymmetry/README.md).

**Provenance.** The interval, profiles and exchange come from results 89, 109 and 111. The propositions and the numbers are by Claude Opus 5.6, 22 December 2026, with [quadratures and the charge lattice](../paper/odd_insertion.py). Claude Sonnet 5.6 checked 117.1 to 117.5 by hand, reproduced the coefficients with a separate quadrature and limited the scope of 117.5. On 23 December 2026 the line of the doublet, 117.7 and the extension were added. Sonnet checked them, found the bound from the electron channel and limited four statements.
