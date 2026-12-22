# Coloured thresholds under a rescaling of the two weak roots

Rescale $H_\pm\mapsto e^{\pm t}H_\pm$ at the equal-norm member of [82](82_opposite_root_response_of_the_nucleon.md), at fixed compact geometry, vortex section, fluxes, microscopic gauge coefficients and constant Yukawa functions. The observables are the six-flavour QCD scale $\Lambda_6$ and the neutron mass. The response $a=\partial_t\log\Lambda_6$ was an input chosen by hand, with the benchmark values $0$ and $4/7$ in [issue 40](https://github.com/arivero/conneskk/issues/40). Here it is derived from the mass operator of the coloured fermions.

## The quark determinant on the link complex

The quark links of [67](67_fermion_masses_on_the_long_neck.md) form a holomorphic complex with the singlets $s$ in degree zero and the doublets $D$ in degree one. Including the Dolbeault levels, the spaces are $C^0=s_0$, $C^1=s_1\oplus D_0$, $C^2=D_1$. The differentials are $d_0=(\bar\partial,Y)$ and $d_1=(Y,-\bar\partial)$ with $d_1d_0=0$. The mass operator $\mathcal M=d_0+d_1^\dagger$ maps $C^0\oplus C^2$ to $C^1$. It contains the link and its adjoint.

**Proposition 115.1.** Let the Yukawa matrices $Y_u,Y_d$ have full rank. Multiply the links of the up and down singlets by $g_u,g_d\gt0$ at fixed internal geometry. Take a finite acyclic truncation closed under $d_0,d_1$ with $\dim s_0-\dim s_1=3$ for each species, and form $\mathcal M$ from the restricted differentials and their adjoints. Then

$$
 |\det\mathcal M(g)|=(g_ug_d)^3\thinspace\frac{\det\Delta_2(g)}{\det\Delta_2(1)}\thinspace|\det\mathcal M(1)|,\qquad
 \Delta_2=d_1d_1^\dagger=\bar\partial\bar\partial^\dagger+YY^\dagger .
$$

The opposite rescaling has $g_ug_d=1$, and the first factor is invariant.

**Proof.** The ranges of $d_0$ and $d_1^\dagger$ are orthogonal, so $|\det\mathcal M|^2=\det(d_0^\dagger d_0)\det(d_1d_1^\dagger)$. Hence $|\det\mathcal M|=\tau\det\Delta_2$ with the torsion $\tau^2=\det(d_0^\dagger d_0)/\det(d_1d_1^\dagger)$. Multiplication of the singlets by $g_u,g_d$ in both degrees is an isomorphism from the complex at $g$ to the complex at $1$. It changes $\tau$ by $(g_ug_d)^{\dim s_0-\dim s_1}$, and the difference is three. Acyclicity is the full-rank condition of 67.2. $\square$

On the round weak sphere the singlet harmonics up to a given spin and the doublet harmonics up to half a unit more form such a truncation. The regulated determinant of the infinite tower needs a statement of its own.

The opposite rescaling is a neutral gauge rotation with an imaginary parameter. The holomorphic factor is invariant under it because the mixed anomaly with two gluons vanishes. The factor $\det\Delta_2$ is a gauge-invariant function of the moduli $|H_\pm|$ and can vary. Mirror families have a complex of their own and the same formula.

## The response of the QCD scale and of the neutron

Write $\partial_t\log m_q=w_q(1-\delta_q)$ for the six light masses, with $w=(-,+,+,-,+,-)$ in the order $(u,d,s,c,b,t)$. Let $\mathcal T$ be the slope of $\log\det\Delta_2$ plus that of the massive colour levels, summed over ordinary and mirror families. A colour level in the representation $r$ enters with the weight $2T(r)$. To leading order in the links the weak part is

$$
 \mathcal T_{\rm weak}=2\operatorname{tr}\left[(\bar\partial\bar\partial^\dagger)^{-1}\left(Y_dY_d^\dagger-Y_uY_u^\dagger\right)\right] .
$$

**Proposition 115.2.** At one loop and fixed microscopic colour coupling, with $f_q$ the scalar quark contents of the neutron,

$$
 a=\frac2{21}\left(\mathcal T+\sum_qw_q\delta_q\right),\qquad
 \partial_t\log m_n=\sum_qw_qf_q+f_t\thinspace\mathcal T .
$$

The numbers $\delta_q$ and $\mathcal T$ are of second order in the ratio of quark mass to internal gap. So $a$ vanishes at zeroth order in the links, for every tower and every splitting between mirror masses.

**Proof.** One-loop decoupling of heavy triplets gives $\Lambda_6^7\propto\prod_iM_i^{2/3}$. The product of the heavy masses is $|\det\mathcal M|$ over the product of the light masses, times the massive colour levels. Insert 115.1 and $\sum_qw_q=0$. The tree-level colour coefficient depends on fixed data. For the neutron, decouple the top as well. Then only the product of all heavy masses including the top enters, with weight $f_t=\frac2{21}(1-\sum_qf_q)$, and $\delta_t$ drops out. The numbers $\delta_c$ and $\delta_b$ drop out in the same way. Those of $u,d,s$ are at most a few $10^{-6}$. $\square$

A boundary kinetic term independent of the roots changes the value of $\Lambda_6$ and leaves $a$ at this order. The top is counted once.

**Numerical size.** The first weak level of [100](100_hopf_light_fermion_window_and_hadronic_calibration.md) is $e^{-1/4}\pi/d=4.9$ TeV, a lower bound for the weak levels, so $(m_t/M)^2\lesssim1.1\times10^{-3}$. The weak levels contribute about $f_t(m_t/M)^2\simeq7\times10^{-5}$ to the neutron slope for each unit of the logarithm of their cutoff. The colour levels, split mirrors and the local term below are not estimated here. With the correlated [QCD source calculation](82_opposite_root_response_of_the_nucleon.md)

$$
 \partial_t\log m_n=0.0042\pm0.0093+0.066\thinspace\mathcal T .
$$

The leading tree-level Fermi contact has zero first derivative and curvature $4/(3\rho)=1.3213$ along the same path (82.2). No input is adjusted in the two numbers.

## The direction that moves the scale

**Corollary 115.3.** Under the common rescaling $H_\pm\mapsto e^sH_\pm$ the ordinary families contribute to $\partial_s\log\Lambda_6$ only at second order in $m_q/M$. Six mirror quarks with masses proportional to the roots give

$$
 \partial_s\log\Lambda_6=6\cdot\frac2{21}=\frac47 .
$$

The same value follows from a unit variation of an independent mirror mass source with the six light masses fixed. That source moves $\log m_n$ by $\frac47(1-\sum_qf_q)=0.394$.

**Proof.** With $g_u=g_d=e^s$ the holomorphic factor is $e^{6s}$, the product of the six light masses at leading order. The mirror determinant has the same factor, and all six mirror masses are heavy. $\square$

The benchmark $0.398$ of the issue is the sum of $0.394$ and the opposite-root slope $0.0042$. The value $4/7$ belongs to the mirror source, a direction different from the opposite rescaling.

**Two loops.** At fixed short-distance Yukawas one heavy quark contributes $\frac2{21}+0.055\thinspace\alpha_s(M)$. For three mirror pairs with masses $M_u',M_d'$ the two-loop equations with both thresholds add $0.0015\log(M_u'/M_d')$ to $a$ at $\alpha_s=0.1$.

## Scope and next number

* The regulated value of $\mathcal T$ is the next number. The sum over weak levels grows logarithmically and that over colour levels as a power. Both need a local term $|H_\pm|^2F^2$. With equal coefficients for the two roots this term has zero slope at equal norms. Unequal coefficients come with the Yukawas.
* A vanishing quark mass makes the determinant zero and is outside 115.1.
* Coloured scalars with unequal couplings to the two roots are outside the statement. The selected quotient fields of [95](95_coloured_threshold_in_the_quotient_tensor_action.md) contain none that couple linearly.
* The potential does not select the member of the family. The result concerns derivatives at a fixed member.

**Provenance.** Claude Opus 5.6 derived the statements and wrote [the check](../paper/root_threshold.py) on 22 December 2026. A first version omitted the adjoint link and claimed an invariant total determinant. Claude Sonnet 5.6 found this error against 67, supplied the factorization through $\det\Delta_2$, corrected the two-loop coefficient, noted the cancellation of the top correction and reviewed the revised version. It confirms 115.1, 115.2 and 115.3. The value and the smallness of $\mathcal T$ are unconfirmed. The factorization of the determinant of an acyclic complex and decoupling at a heavy threshold are standard. Their application to the opposite root direction is new here to our knowledge.
