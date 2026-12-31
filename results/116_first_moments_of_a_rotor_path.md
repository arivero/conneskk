# First moments of a rotor path and the circle radius

This is a scout. It uses the rotor lattice Hamiltonian of the [chiral lattice construction](https://cdn.openai.com/pdf/e30847dd-30ae-4b10-94c2-d0797c97be47/hamiltonian-formulation-of-chiral-lattice-gauge-theories.pdf#page=158) in place of the wall action. We ask whether gauge-invariant correlators on $M^{111}$ can select a circle radius through the dynamics. The path of $L$ links between two rotor nodes and the couplings $g_3,g_2$ are fixed, and the endpoint harmonic varies. The observables are the normalized first moments $\mu_A,\mu_B,\mu_C$ of [issue 41](https://github.com/arivero/conneskk/issues/41), with the notation given there. What transfers to the parent is the distinction between moments, which are fixed by kinetic terms, and poles. The parent computation of a dynamical radius stays open.

## What a first moment contains

Let $D=2aH/L$. Let $O$ be a harmonic of the transported endpoints with electric eigenvalue $\lambda_O=g_3^2C_3+g_2^2C_2$, whose average over each endpoint vanishes. The Hamiltonian $aH$ contains $2(1-K_d)$ at each node $d$, where

$$
 (K_d\Psi)(X_d)=\int dX_d'\thinspace W(X_d,X_d')\thinspace\Psi(X_d'),\qquad W(X,X')^\dagger=W(X',X)\ \hbox{unitary on the fermions}.
$$

**Proposition 116.1.** Let $\Omega$ be a normalized physical state with $K_x\Omega=K_y\Omega=\Omega$. Then for every such harmonic

$$
 \mu_O=\lambda_O+\frac8L .
$$

The distribution of the links does not enter.

**Proof.** Only the electric term and the two resets fail to commute with $O$. With $N_O=\langle|O|^2\rangle$ in $\Omega$ the issue gives

$$
 \mu_O=\lambda_O-\frac{\langle D_E(|O|^2)\rangle}{2N_O}-\frac2{LN_O}\sum_{d=x,y}\langle[O^\dagger,[K_d,O]]\rangle .
$$

An average of unit-norm-bounded vectors equals a vector of the same norm only if all are equal. So $K_d\Omega=\Omega$ gives $W(X,X')\Omega(X')=\Omega(X)$ for almost all $X,X'$, and the fermion norm of $\Omega$ does not depend on $X_d$. The expectation of a function of $X_d$ is then its average over $X_d$. The function $D_E(|O|^2)$ is a sum of nontrivial harmonics with zero average, so the second term vanishes. In the third, $K_d(O\Omega)=\Omega\int dX_d'\thinspace O=0$, and the same holds for $O^\dagger$. The remaining part of the double commutator is $-2|O|^2$. Each node contributes $4/L$. $\square$

**Proposition 116.2.** For a general normalized state let $\kappa_d=\langle1-K_d\rangle$. Then

$$
 \left|\langle f\rangle-\langle\bar f\rangle\right|\le2\|f\|_\infty\left(\sqrt{\kappa_d}+\kappa_d\right),\qquad
 \left|\langle[O^\dagger,[K_d,O]]\rangle+2N_O\right|\le4\|O\|_\infty^2\sqrt{2\kappa_d} ,
$$

where $\bar f$ is the average of the function $f$ over $X_d$.

**Proof.** Let $n(X_d)$ be the fermion norm of $\Omega$ at fixed other variables. Since $W$ is unitary, $\langle K_d\rangle\le\int(\int n\thinspace dX_d)^2$, so the total variance of $n$ is at most $\kappa_d$. The first bound follows with Cauchy–Schwarz. For the second, $\int\|W(X,X')\Omega(X')-\Omega(X)\|^2=2\kappa_d$ bounds $\|K_d(O\Omega)\|$ by $\|O\|_\infty\sqrt{2\kappa_d}$, and $\|(1-K_d)\Omega\|^2\le2\kappa_d$ because $0\le1-K_d\le2$. $\square$

On flat links the paired vacuum of the construction has $\kappa_d=0$ before the residual gauge constraint. The existence of a state with $\kappa_d=0$ for dynamical links is not established. 116.1 is then read as the limit $\kappa_d\to0$ of 116.2. [Result 122](122_radius_of_a_rotor_path.md) computes the leading weak-coupling correction to $\kappa_d$.

## The three lengths

**Corollary 116.3.** In a state with $\kappa_x=\kappa_y=0$ the three moments give

$$
 B_c^{-2}=\frac{g_3^2}4+\frac2{3L},\qquad r^{-2}=g_2^2+\frac4L,\qquad R^{-2}=3g_3^2+g_2^2-\frac4L .
$$

The proposed test $\mu_{C^2}=4\mu_C-2\mu_A-\mu_B$ holds exactly for every $L$.

**Proof.** Insert 116.1 with $\lambda_A=3g_3^2$, $\lambda_B=2g_2^2$, $\lambda_C=6g_3^2+2g_2^2$, $\lambda_{C^2}=18g_3^2+6g_2^2$. The coefficients of the test add to one, $4-2-1=1$, so a common term cancels. $\square$

* **No selection.** The moments return the electric metric of the Hamiltonian and an endpoint term. The gauge dynamics enters only as far as $\kappa_d$ differs from zero.
* **The hold-out is blind.** It is satisfied exactly, so it cannot test the endpoint term either.
* **An imitation.** In units $\mu_A=\mu_B=2$ the combination $\mu_C-2\mu_A-\mu_B$ equals $-16/L$. It is $-\frac12$ at $L=32$ and $-1$ at $L=16$, the values of the round quotient and of the Einstein metric in the table of the issue.
* **No real radius at weak coupling.** $R^{-2}$ is negative for $L\lt4/(3g_3^2+g_2^2)$. At $g_3=g_2=0.01$ this means $L\lt10^4$.

## Two harmonics that measure the endpoint term

Two more harmonics measure the endpoint term,

$$
 O_{AA}=|u|^4-\tfrac45|u|^2+\tfrac1{10},\qquad O_{BB}=|v|^4-|v|^2+\tfrac16 ,
$$

with $\lambda_{AA}=8g_3^2$ and $\lambda_{BB}=6g_2^2$. Then

$$
 \frac{8\mu_A-3\mu_{AA}}5=\frac{3\mu_B-\mu_{BB}}2=\frac8L .                                              \tag{1}
$$

Equality of the first two expressions tests 116.1 without knowledge of the couplings. After subtraction of this term the three moments give the electric radius $R^{-2}=3g_3^2+g_2^2$.

**Where a dynamical radius can be found.** In states with $\kappa_d=0$ a first moment is fixed by the kinetic terms. Otherwise it depends on the state through $\kappa_d$ and $\langle D_E|O|^2\rangle$. A fibre stiffness generated by the gauge and rotor dynamics may appear in the lowest excitation with nonzero weight in each channel. That needs the spectral weights at low energy and is not derived here.

**Continuation.** The size of $\kappa_d$ and the lowest energies are in [result 122](122_radius_of_a_rotor_path.md).

**Exit:** narrowed. In states with $\kappa_x=\kappa_y=0$ the three moments carry no information on a dynamical radius. [Result 122](122_radius_of_a_rotor_path.md) treats the leading ground-state correction and the lowest excitations in channels $A,B,C$ in the stated coupling regimes. The strategy item stays where it was.

**Provenance.** Claude Opus 5.6 derived the statements and wrote [the check](../paper/rotor_path_moments.py) on 22 December 2026. It tests the harmonics in rational arithmetic and the inequalities on random finite models. The decomposition of the moment and the electric spectrum are taken from the issue. Claude Sonnet 5.6 checked the formula, the propositions and the corollary by hand and limited the scope of the conclusion.
