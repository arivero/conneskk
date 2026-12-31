---
title: "Selecting two Kaluza–Klein lengths at fixed area on Minkowski spacetime"
author: GPT-6.3 Astra
date: 12 December 2026
---

We vary $y=\log(\ell/d)$ at fixed area $A=\ell d$, sphere radius $R$, winding sector and microscopic parameters. The external metric is Minkowski. The observables are the shape force $-\partial_y V$, the weak mass relative to the first axial frequency, and the width of the intermediate ten-dimensional band. Can the particle spectrum select unequal lengths without using the observed Newton constant?

The periodic fermions of [the reflected product](https://github.com/arivero/conneskk/blob/master/results/54_chiral_family_over_the_five_sphere.md) select a nearly square rectangle at small area. The existing three-family reflection selects $\ell/d\to1.06517$. Neither produces a growing band in the projected one-loop action below. A second spectrum gives a different answer. Add bosons with equal leading multiplicity, the same short-direction translation and a half-integral long-direction tower. Above a calculable mass splitting the resulting minimum has
$$
 \ell/d\ \asymp\ (A_*/A)^{1/9},\qquad
 M_W\ \asymp\ (A_*/A)^{1/18},\qquad M_W\ell\longrightarrow 0
$$
in fixed units. The bosons and their translations are extra inputs. The calculation quantizes the displayed particle sectors only. The mechanism cancels a leading vacuum energy, so the first correction from the fermion boundary condition matters as much as the bulk mass splitting.

## What is dynamical

Use $M^4\times S_R^5\times I_\ell\times I_d$ with external metric $\eta_{\mu\nu}$. Give the homogeneous scalar $y$ a positive four-dimensional kinetic term. Hold $A$ fixed during minimization and compare the minima at different $A$. The internal metric, connections, spin lift and five-form determine particle operators and their kinetic terms. Retain the gauge fields even when their kinetic terms originate in a curvature reduction. We do not vary the four-dimensional tensor metric, integrate over gravitons, or require the Einstein coefficient to mediate the measured gravitational force. A positive vacuum energy at the shape minimum is allowed. Holding $y$ itself fixed would instead give a comparison between theories.

Write $r=e^y$, $\ell=\sqrt{Ar}$, $d=\sqrt{A/r}$ and $V_5=\pi^3 R^5$. Use the zero-stress winding branch of result 54 with $N=\pi^2|n_1n_2|$, $A_*=N/\mu^2$ and $0<c=A/A_*<1$. The canonical unit of energy is the product-frame one. By [113.1–2](https://github.com/arivero/conneskk/blob/master/results/113_reflected_photon_and_winding.md#one-action-for-the-gauge-norms-and-the-weak-mass), at fixed microscopic couplings,
$$
 M_W^2=\frac{\mu^2(1-c^2)}{\sqrt{1+c^2}}(\rho+\rho^{-1}),
 \qquad \rho=|n_2/n_1|r,\qquad
 \frac{M_W^2}{(\pi/\ell)^2}
 =\frac{c(1-c^2)}{\sqrt{1+c^2}}(n_1^2+n_2^2r^2).
 \tag{1}
$$
The fermionic wall angle is $\arcsin c$. We evaluate the one-loop potential on this vacuum branch with the other backgrounds held fixed. This is the leading lifting of a flat direction if orthogonal modes are stabilized and their response is perturbative. Otherwise it is a constrained shape calculation. In particular we do not quantize the degenerate spatial winding sector of 54. The results here concern selection of a ratio. They leave the area equation and absolute scale open.

The spinor response of [35.2](https://github.com/arivero/conneskk/blob/master/results/issues/35.md#a-hamiltonian-on-the-reflected-product) and [113.7](https://github.com/arivero/conneskk/blob/master/results/113_reflected_photon_and_winding.md#transport-in-an-applied-electromagnetic-field) explains the criterion. A large $r$ separates the $x$ and $z$ towers. Below both, a constant channel carries a twisted nine-dimensional Dirac field. Between them the reflected Weyl field resolves $x$. Above both the spectrum sees seven internal directions. Restoration of weak symmetry at $A=A_*$ remains a different operation. A candidate lower path should send both lengths to zero, open a wide intermediate band and put a diverging $M_W$ below the first axial energy.

### Classical winding gradients

**Proposition 114.1.** Add a positive ordinary internal energy density $\tfrac12\sum_i Z_i |dw_i|^2$ for the two winding angles of 54. For both $Z_i>0$ the linear representatives minimize it, and
$$
 V_{\rm grad}=\frac{\pi^2 V_5}{2}
    (Z_1n_1^2/r+Z_2 n_2^2 r),\qquad
 r_{\min}=|n_1/n_2|\sqrt{Z_1/Z_2}.
$$
Equal coefficients select $\rho=1$. At fixed windings the weak mass then tends to $\sqrt2\mu$.

**Proof.** On the periodic doubles the mean gradients are fixed by the winding numbers and parities. The squared norm is minimized at its mean. The linear maps also attain zero in the original winding squares. Both terms in the integrated expression have positive second derivative in $y$, and their equality gives the minimum. Equation (1) gives the mass. $\square$

A tree mechanism for $d\propto\ell^2$ is worth checking against the determinant. With equal $Z_i=Z$ add $Z\lambda |dw_1|^4/(2\mu^2)$, $\lambda>0$. Convexity still gives linear maps. Dividing by $Z V_5 N/2$ gives $\rho+\rho^{-1}+\lambda/(c\rho^2)$ with a unique stationary point $\rho^3-\rho=2\lambda/c$. Thus $\rho\sim(2\lambda/c)^{1/3}$ and the two lengths have powers $1/3,2/3$ of the area. This term privileges $x$. A further term of the same form on $z$ with coefficient $\lambda'>0$ adds $\lambda'\rho^2/c$ and gives $\rho\to(\lambda/\lambda')^{1/4}$. Even with $\lambda'=0$ the periodic fermion energy below grows as $A^{-19/3}$ along the proposed tree path, versus $A^{-1/3}$ for the tree minimum. Hence this classical device alone does not control the small-area one-loop limit.

## The determinant on the two intervals

**References.** The fixed-volume shape problem and the possibility of effective dimensional reduction already occur in [Ambjørn and Wolfram, pp. 21–22](https://content.wolfram.com/sw-publications/2020/07/properties-vacuum-mechanical-thermodynamic.pdf#page=21). We use the periodic heat sum, its translated versions and the subtraction of extensive contributions as in [Pontón and Poppitz](https://arxiv.org/abs/hep-ph/0105021). [Ghilencea et al.](https://arxiv.org/abs/hep-th/0506164) distinguish bulk and fixed-locus counterterms. [Buchmüller, Catena and Schmidt-Hoberg](https://arxiv.org/abs/0902.4512) study an orbifold where Wilson lines and mass splittings select shapes of enhanced symmetry. Our reflection operators and the allowed rectangular variation are specified separately. The [single-interval calculation](https://github.com/arivero/conneskk/blob/master/lemmas/37_dilaton_and_second_scale.md) illustrates the importance of retaining the angle-independent term when a length is varied.

**Prescription.** Evaluate vacuum energy per unit four-volume by Euclidean continuation. Use canonically normalized modes. At each mass and boundary parameter subtract the bulk reference with both axial coordinates continuous, the two types of isolated faces with the remaining axial direction noncompact, and the isolated corners. Retain every nonzero image along a face. This fixes a finite interaction energy. Setting the remaining matched background energies to zero is a choice. In particular removing a full infinite-volume massive determinant may remove a finite mass-dependent function as well as a divergence. We give the sensitivity to this choice below. On the nonzero sphere modes the wall itself uses a spectral sign, so the isolated-wall reference is defined by separation, without assuming that all its finite pieces are local on the sphere.

### Fermions including the moving wall

**Proposition 114.2.** Take one independent family with zero link and translation $\alpha=0$ or $1/2$ on the $z$ double. Write $\lambda$ for a signed eigenvalue of $D_5$ on one Clifford ideal, counted with multiplicity but before the eight particle coefficients. Let
$$
 \begin{aligned}
 Q^2&=p_E^2+\lambda^2+\pi^2(m+\alpha)^2/d^2,\quad m\in\mathbb Z,\\
 x&=\ell Q,\quad a=c|\lambda|/Q,\quad
 W_\alpha(u)=\sum_{k\ne0}e^{2\pi i k\alpha-k^2/u},\\
 K_j(t)&=\operatorname{Tr}|D_5|^j e^{-tD_5^2},\qquad K_0(t)=\operatorname{Tr}e^{-tD_5^2}.
 \end{aligned}
$$
In the wall expressions only, set $c=0$ at $\lambda=0$. Define
$$
 \mathcal L=\log\left[1+\frac{2(2c^2-1-a^2)}{(1+a)^2}e^{-2x}
                       +\frac{(1-a)^2}{(1+a)^2}e^{-4x}\right].
$$
The three contributions $V_F=V_z+V_{\rm face}+V_x$ in our prescription are
$$
 \begin{aligned}
 V_z&=\frac{A}{\pi^3}\int_0^\infty t^{-4}K_0(t)W_\alpha(t/d^2)\,dt,\\
 V_{\rm face}&=-\frac d{\pi^{5/2}}\int_0^\infty t^{-7/2} W_\alpha(t/d^2)
  \sum_\lambda e^{-t\lambda^2}
       [1-\operatorname{erfcx}(c|\lambda|\sqrt t)]\,dt,\\
 V_x&=-16\sum_{\lambda,m}\int\frac{d^4p_E}{(2\pi)^4}\mathcal L .
 \end{aligned}
 \tag{2}
$$
Here $\operatorname{erfcx}(v)=e^{v^2}\operatorname{erfc}(v)$.

**Proof.** On a fixed sphere level the $x$ boundary determinant of 54 continued to imaginary momentum is
$$
 F=(\cosh x+a\sinh x)^2-(1-c^2).
$$
Indeed on the left allowed and forbidden lines the solutions of the squared equation use $\cosh x+a\sinh x$ and $\sinh x/Q$. Imposing the right Dirichlet and Robin conditions with line overlap $\sqrt{1-c^2}$ gives this determinant using $\cosh^2 x-\sinh^2 x=1$. Its logarithmic derivative in $Q^2$ sums the resolvent of the squared operator. Equivalently, the entire function of $Q^2$ of order $1/2$ has precisely the corresponding negative eigenvalues as zeros, and its product needs only a constant normalization. At $c=0$, $F=\sinh^2 x$ counts the constant mode once and every higher frequency twice. The signed $z$ integer sum counts both partners of each nonzero reflected frequency. This is the four-dimensional Dirac count of [35.5](https://github.com/arivero/conneskk/blob/master/results/issues/35.md#measuring-the-two-electric-lifts). There are eight particle coefficients and a factor $-2$ multiplying the scalar log determinant per Dirac field. The independent antiparticle is already included.

Factor $\log F=2x+2\log(1+a)-\log4+\mathcal L$. Poisson summation in $z$ on the first two variable terms removes the zero image. The first is the continuous $x$ integral of the periodic log determinant. The second uses
$$
 \log(1+v/Q)=\int_0^\infty\frac{dt}{2t}\,e^{-t Q^2}
                  [1-\operatorname{erfcx}(v\sqrt t)] .
$$
Differentiate in $v$ and integrate back from zero, or subordinate $e^{-wQ}$ in $\int_0^\infty (1-e^{-vw})e^{-wQ}dw/w$. The external heat integral is $(4\pi t)^{-2}$ and the nonzero axial image factor is $d W_\alpha(t/d^2)/\sqrt{\pi t}$. These give (2). The remaining logarithm is exponentially small at large $x$ and locally integrable in the four external components at zero. $\square$

### Gauge and form fluctuations

In the fixed-Minkowski test use the transverse towers of [113.1](https://github.com/arivero/conneskk/blob/master/results/113_reflected_photon_and_winding.md#one-action-for-the-gauge-norms-and-the-weak-mass). Keep just the named sphere profiles, with the same kinetic matrix on the two axial derivatives and Neumann endpoints for each vector. This last specification extends the zero-frequency neutral and colour pencils to all axial levels. We include the full spinor spectrum on the sphere. The vector sector is a projection. Fluctuations of the other sphere bosons, independent scalar fields, longitudinal internal fields, gravity and the winding backgrounds are outside this determinant. There is no assumption of a supersymmetric cancellation in this sector.

For $X,k$ of 113.1 let $u=4k/3$, $D=5X/3+u$, $b_3=k/2$, $\lambda_F=8/R^2$ and $V=X M_W^2$. There are nine zero masses (gluon and photon), two copies of $M_W^2$, two squared masses from
$$
 \begin{pmatrix}
  V(1/X+1/D)&-\sqrt{Vu\lambda_F}/D\\
  -\sqrt{Vu\lambda_F}/D&\lambda_F(1+u/D)
 \end{pmatrix},
$$
and eight copies of $\lambda_F(1+b_3/(X+b_3))$. The latter follow from the metric and form norms $(X+b_3,b_3)$ and the common mass row $\sqrt{b_3\lambda_F}(1,-1)$ by the Killing primitive of 113.1. Use three transverse polarizations per massive four-vector. Removing one per massless constant vector changes only a scaleless four-dimensional integral independent of $y$.

**Lemma 114.3.** For one real polarization of squared mass $m_V^2$, set
$$
 T_L(t)=\frac12\left[1+\frac{L}{\sqrt{\pi t}}(1+W_0(t/L^2))\right].
$$
Then the subtracted contribution is
$$
 -\frac1{32\pi^2}\int_0^\infty t^{-3}e^{-m_V^2t}
 \left[T_\ell T_d-\frac A{4\pi t}
       -\frac{\ell+d}{4\sqrt{\pi t}}-\frac14\right]dt .
 \tag{3}
$$
For $l=\min(\ell,d)$ the sum of the 63 contributions is $O(A/l^6)$, also after one or two $y$ derivatives, with fixed windings and bounded $k/X$ at small area.

**Proof.** The Neumann sum is half the periodic sum plus half the zero mode. Its product gives the terms displayed, including corners. Each nonzero image and either logarithmic derivative through order two is bounded by the undifferentiated Gaussian with its exponent halved times a constant. For the mass derivatives the canonical vector matrix is a fixed positive semidefinite form plus $M_W^2$ times another such form at fixed area. The first two $y$ derivatives of $M_W^2$ are bounded by $M_W^2$ in absolute value. Thus in an eigenbasis of the canonical matrix the absolute derivative entries are bounded by a constant times $\sqrt{\lambda_i\lambda_j}$ for its eigenvalues $\lambda_i$. The differentiated heat trace is bounded uniformly. For the second derivative the ordered product is bounded using
$\int_0^1 ab\,e^{-(1-v)a-vb}dv=O(1)$ for $a,b\ge0$, by splitting at $1/2$. Integrating the bulk images gives a bound proportional to $A/l^6$ and the single sums give $O(l^{-4})$. This proves the estimate. $\square$

## Shape of the unpaired spectrum

Let
$$
 \begin{aligned}
 E_s(y)&=\sum_{(j,k)\ne(0,0)}(j^2e^y+k^2e^{-y})^{-s},\\
 H&=\frac{16V_5}{(4\pi)^{5/2}},\qquad
 B=\frac{H\Gamma(11/2)}{\pi^3},\qquad
 b=\frac{2\Gamma(3)\Gamma(5)}{\Gamma(5/2)\Gamma(11/2)} .
 \end{aligned}
$$
In this section energies are in units $B A^{-9/2}$. The symbol $b$ here is a numerical constant, approximately $1.379680$. Define $U=A^{9/2}V_{\rm total}/B$.

**Theorem 114.4.** In the prescription (2)–(3) with zero additional matched potential there is a unique minimum in $y$ for sufficiently small $A$. For one periodic family it satisfies
$$
 y_{\min}=-\frac{b E_5(0)}{2 E_{11/2}''(0)}\,c+o(c)
          \simeq -0.02363748\,c .
 \tag{4}
$$
For [three periodic families and a fourth with reversed outer reflection](https://github.com/arivero/conneskk/blob/master/paper/two_endpoint_limits.tex), the limiting ratio is $r=1.06516574\ldots$. The fourth family has no constant $z$ mode. Both spectra select bounded ratios as the area shrinks. The corresponding limiting $M_W^2/\mu^2$ at equal winding magnitudes is $2$ and $2.00398677\ldots$, respectively.

**Proof.** At the local wall first set $c=0$ in the spinor determinant at fixed lengths. All axial levels then have the two doubled periodic sums. Write $D_{jk}=j^2\ell^2+k^2d^2$. The potential and its first wall derivative for a periodic family are
$$
 \begin{aligned}
 V_0 &=\frac A{\pi^3}\int_0^\infty t^{-4}K_0(t)
                    \sum_{j,k}'e^{-D_{jk}/t}dt,\\
 V_1 &= -\frac{2A}{\pi^3\ell}\int_0^\infty t^{-3}K_1(t)
                    \sum_{j,k}'e^{-D_{jk}/t}dt.
 \end{aligned}
 \tag{5}
$$
In fact $\partial_c\log F|_0=2|\lambda|\coth(\ell Q)/Q$ and $\coth(\ell Q)/Q$ is $1/\ell$ times the periodic $x$ resolvent sum. The prime omits the common zero image. The first derivative includes windings on the isolated walls. In particular at the square $\partial_y V_1=-V_1/2>0$. For an antiperiodic $z$ family each $k$ image acquires $(-1)^k$.

The closed sphere gives $K_0(t)\sim H t^{-5/2}$ and $K_1(t)\sim H\Gamma(3)t^{-3}/\Gamma(5/2)$. The first follows from the rank of one ideal and the second from the same five-dimensional radial measure. Thus for periodic $z$ the leading terms of $A^{9/2}(V_0+cV_1)/B$ are
$$
 E_{11/2}(y)-c b e^{-y/2} E_5(y).
$$
The exact first term is even in $y$, including all sphere corrections. The leading expression for three periodic and one antiperiodic families at the local wall is
$$
 2E_s(y)+2^{1-s}E_s(y-\log2),\qquad s=11/2 ,
 \tag{6}
$$
by separating the even $k$ images of $3+(-1)^k$. This counts the whole fourth tower rather than just its light modes.

Here are estimates needed to use these expansions at a minimum. They also exclude a competing large-aspect stationary point for the stated unpaired spectra. Constants may depend on fixed $R$. Write $l=\min(\ell,d)$ and $S=A/l^{11}$. All estimates below include up to two $y$ derivatives. In (5) these derivatives apply polynomials in $D_{jk}/t$ to a Gaussian. Since $D_{jk}\ge l^2(j^2+k^2)$, one can halve its exponent and sum. The closed sphere bound $|K_0-Ht^{-5/2}|\le C_R(1+t^{-3/2})$ then gives a uniform $O_R(l^2 S)$ correction to the leading $V_0$ as $l\to0$. Explicitly the integrated error is bounded by $C_R A(l^{-6}+l^{-9})$, since the two lattice sums have powers three and $9/2$. This includes the harmonic state at large proper time and holds uniformly in the longer length. The bound $K_1=O_R(t^{-3})$ gives $V_1=O_R(d/l^{10})=O_R(S)$.

The wall Taylor remainder after order one is $O_R(c^2 S)$. To see this, on nonzero sphere levels put $v=|\lambda|/Q\le1$. The change in $\log F$ from zero angle is
$$
 \log[1+2cv\coth x+c^2(v^2+\operatorname{csch}^2 x)] .
$$
Remove the isolated-face term $2\log(1+cv)$. For $0\le c\le1/2$, its remaining second and third derivatives in $c$ of orders $j=2,3$ are bounded by $C(1+x^{-j})e^{-x}$, including two logarithmic shape derivatives. For $x\le1$ the bracket is comparable to $1+(c/x)^2$ and its logarithmic $x,v$ derivatives are controlled by the same quantity. For $x\ge1$ the subtracted hyperbolic functions decay as $e^{-2x}$. The shape derivatives of $x,v$ are bounded multiples of their values. Scale the four external integration variables by $\ell$. The origin is integrable even for $j=3$. The nonzero sphere count up to frequency $E$ is at most $C_R E^5$ and the $z$ sum costs at most $C(1+d/\ell)$ after exponential decay. This gives $O_R(\ell^{-9}(1+d/\ell))=O_R(S)$. In the face term use
$\operatorname{erfcx}(v)=2\int_0^\infty e^{-u^2-2uv}du/\sqrt\pi$.
The derivatives of this function are bounded for $v\ge0$. Since $t^{j/2}K_j(t)\le C_R t^{-5/2}$ for $j>0$, the nonzero face images in (2) give $O_R(d^{-9})=O_R(S)$. This proves the claimed controls. The gauge contribution is smaller than $S$ by $O_R(l^5)$.

Finally $E_s$ is strictly convex in $y$ for $s>1$. For a direct proof use $\vartheta(t)=\sum_{n\in\mathbb Z} e^{-\pi t n^2}$. For $t\ge1$, let $x=\pi t$ and $m$ be the mean of $n^2$ with these normalized weights. Then $m\le2\sum_{n\ge1} n^2 e^{-\pi n}<0.11$. The second logarithmic derivative of $\log\vartheta$ is
$x^2\operatorname{Var}(n^2)-xm\ge xm[x(1-m)-1]>0$.
Jacobi inversion gives positivity also for $t<1$. Integrate $\vartheta(t e^y)\vartheta(t e^{-y})-1$ against $\pi^s t^{s-1}/\Gamma(s)$ to obtain the strict convexity. At large positive $y$ the $j=0$ line alone gives $2\zeta(2s)e^{sy}$, with other terms $O(e^{(1-s)y})$ including two derivatives by integral comparison of the $k$ sum. The other end follows by reflection. Thus the leading curvature for either spectrum is bounded below by a positive multiple of $e^{s|y|}$ globally. The uniform errors above preserve strict convexity and coercivity at small area.

On a compact shape interval the projected gauge term is $O_R(A^{5/2})$ in scaled units. The periodic derivative at zero from (5), divided by the limiting curvature, gives (4). The minimum of (6) lies in $(0,\log 2)$. Evaluating its derivative by a Python lattice sum in a box of radius 100 gives opposite signs at $0.06313041$ and $0.06313042$. The derivative tail of each $E_s$ is bounded by $8s e^{s|y|}100^{2-2s}/(2s-2)$ by grouping max-norm shells. Equation (1) gives the quoted weak masses. $\square$

### The first correction to the periodic tilt

**Proposition 114.5.** With $A_*=R^2=1$ in the chosen length unit, the periodic solution has
$$
 y_{\min}/A=z_1+z_2 A+o(A),\qquad
 z_1\simeq-0.02363748248,\qquad z_2\simeq-0.17477936076 .
 \tag{7}
$$
The largest contribution to the change in slope is the nonzero winding along a face.

**Proof.** One Clifford ideal has the Hodge heat trace of forms of degrees $0,1,2$ since Hodge duality pairs the other degrees. The curvature endomorphism in degree $j$ is $j(5-j)$ in unit-radius conventions. Its mean over ranks $1,5,10$ is five, so the first heat coefficient relative to rank is $20/6-5=-5/3$. For $K_1$, use
$$
 K_1(t)=\pi^{-1/2}\int_0^\infty v^{-1/2}[-K_0'(t+v)]\,dv .
$$
The first two powers of $K_0$ thus acquire factors $\Gamma(3)/\Gamma(5/2)$ and $\Gamma(2)/\Gamma(3/2)$ and an extra inverse square root of $t$. Termwise use in (5) is justified by splitting at $t=1$, the smooth heat expansion with derivatives below one and the lattice bound above one. The order $A$ coefficient of $U$ is
$$
 U_1(y)=-\frac{10}{27}E_{9/2}(y)-b e^{-y/2}E_5(y).
$$
For $U_2$, the coefficient of $A^2$, even terms may be dropped when computing $U_2'(0)$. The first curvature correction in $V_1$ gives $(5b/16)e^{-y/2}E_4(y)$. The quadratic coefficient of $\log F$ on a nonzero level is
$$
 -v^2+(1-2v^2)\operatorname{csch}^2 x .
$$
The first part, after subtracting the zero $z$ image, gives $d\int t^{-5/2}K_2(t)W_0(t/d^2)dt/\pi^{5/2}$ in unscaled units. For the second part use the continuum sphere limit with four external and five sphere momenta. At fixed $m$ the angular mean of $v^2$ is $(5/9)(1-\pi^2m^2r^2/x^2)$. The bounds in the preceding proof justify the rescaled limit with its derivatives, by cutting off the exponentially small tails and the integrable region near zero. The third wall derivative controls the Taylor remainder. With
$$
 J(a)=\int_a^\infty
    \frac{x(x^2-a^2)^{7/2}}{9\sinh^2 x}
           \left(\frac{10a^2}{x^2}-1\right)dx ,
$$
these two parts contribute to $U_2$ respectively
$$
 \frac{5\sqrt\pi\Gamma(5)\zeta(10)}{\Gamma(11/2)}e^{9y/2},
 \qquad
 -\frac{2\pi e^{-9y/2}}{\Gamma(9/2)\Gamma(11/2)}
      \sum_{m\in\mathbb Z}J(\pi |m|e^y).
$$
The derivative contributions from curvature, face and interaction are approximately $-0.92297$, $18.30390$ and $-0.28772$. The scaled gauge term is of higher order. Since $E_{11/2}'''(0)=0$,
$$
 z_2=-[z_1 U_1''(0)+U_2'(0)]/E_{11/2}''(0).
$$
Python with NumPy and SciPy gives $U_1''(0)=-168.46499$, $U_2'(0)=17.09322$ and $E_{11/2}''(0)=120.58234$. These evaluations use $|m|\le24$ and radial nine-momentum up to 100. $\square$

## A spectrum with a growing intermediate band

The leading obstruction to a wide band in the preceding calculation is positive short-direction vacuum energy. We test a spectrum in which this term cancels, leaving a nonzero long-direction force and a calculable first short-direction correction.

**Construction.** Add four-dimensional real scalar fields valued in differential forms of degrees $0,1,2$ on the same sphere. Their internal positive operator is the Hodge Laplacian plus a common squared mass $M^2>0$. They can be taken neutral under the coefficient gauge group. Use 32 real copies of this complete form space in each of four axial sectors. In $x$ take the two mixed choices ND and DN. In $z$ take NN and DD for each periodic family, and ND and DN for each antiperiodic family. Here N denotes Neumann and D Dirichlet. Each pair of choices reconstructs a full doubled-circle trace, with a half shift in $x$ and the fermion translation in $z$. The total real-scalar log coefficient per doubled product is $32/2=16$ against the fermionic $-16$. The lowest added mass is at least $\pi/(2\ell)$. In particular these fields leave the lower family multiplicities unchanged on a simultaneous shrink.

This extension prescribes boson content, boundary signs and a mass splitting. It does not derive superpartners or assert a supersymmetry of the walls. The matching is spectral at the quadratic level. At finite $A$ the full wall determinant of the fermions still differs from the scalar one even at zero splitting. In (2) replace $K_0(t)$ in $V_z$ by $K_0(t)(1-e^{-M^2 t})$, keep the fermionic $V_{\rm face}$, and in $V_x$ replace $\mathcal L$ by
$$
 \mathcal L-2\log(1+e^{-2\ell\sqrt{Q^2+M^2}}).
$$
This follows by the half-integer frequency product, or by its imaginary-frequency determinant $\cosh^2(\ell\sqrt{Q^2+M^2})$.

**Theorem 114.6.** Let $g$ families be periodic and $f$ antiperiodic in $z$, with $(g,f)=(1,0)$ or $(3,1)$. Write
$$
 \begin{aligned}
 Z_p&=[g-f(1-2^{1-p})]\zeta(p),\\
 P&=4g(1-2^{-10})\zeta(10)
             \frac{\sqrt\pi\,\Gamma(5)}{\Gamma(11/2)},\\
 Q_*&=2\left[\frac{2M^2}{9}Z_9-\frac{b}{A_*}Z_{10}\right] .
 \end{aligned}
 \tag{8}
$$
In the subtracted one-loop action with these matched sectors and (3), suppose $Q_*>0$. For sufficiently small $A$ the global shape minimum is isolated and
$$
 r_{\min}=\left(\frac{P}{A Q_*}\right)^{1/9}(1+o(1)),
 \qquad
 V_{\min}\sim 2 B \sqrt{P Q_*}\, A^{-4}.
 \tag{9}
$$
The second derivative in $y$ divided by the energy at this minimum tends to $81/4$. For $Q_*<0$ the paired interaction potential runs down at the $r\to\infty$ end for sufficiently small fixed $A$. At the critical splitting [Theorem 43.1 of the two-length calculation](issues/43.md) gives the next balance, with aspect exponent $2/9$ and weak mass exponent $1/9$ in the stated projected action.

**Proof.** First take $r\to\infty$ with $A\to0$, so $d$ is short. The heat kernel in the continuous-$x$ term starts with $H M^2 t^{-3/2}$. Rescale $t$ by $d^2$ in (2). The first term is
$$
 V_z\sim B A d^{-9}\,\frac{4M^2}{9}Z_9 .
$$
For the face term use $1-\operatorname{erfcx}(v)=2v/\sqrt\pi+O(v^2)$ for $v\ge0$. The linear part involves $K_1$ and gives $-2 B b c d^{-9} Z_{10}(1+o(1))$. The remainder is $O_R(c^2 d^{-9})$ by the face estimate above. Thus their combined coefficient of $B A d^{-9}$ tends to $Q_*$. The sphere curvature coefficient common to the two bulk sectors cancels at this order. The full wall contribution shifts the critical splitting up from zero.

When also $\ell\to0$, the leading interacting $x$ images come from $z$ momentum zero on the $g$ periodic families. They give
$$
 V_x\sim B P\ell^{-9}.
$$
Indeed, the other $z$ momenta have $\ell Q\ge\pi r/2$, and the nonzero sum has an exponentially small bound after the external and sphere rescalings. At zero $z$ momentum both $\ell M$ and $c$ tend to zero. The remaining logarithm is $2\log[(1-e^{-2x})/(1+e^{-2x})]$. Integrating its odd-image series against the nine-dimensional radial measure gives the factor in (8). Equivalently, on each odd $x$ image $j$ the relative sign gives a factor two, and
$$
 \int_{\mathbb R}(j^2+v^2)^{-11/2}dv
 = |j|^{-10}\sqrt\pi\,\Gamma(5)/\Gamma(11/2).
$$
This yields $P$ after summing both signs of $j$. For all three limits the same rescalings work with two shape derivatives. For the heat images one differentiates the Gaussian factors at fixed proper time before rescaling and uses the bounds in Theorem 114.4. For the interaction term logarithmic derivatives of $x$ and $\ell\sqrt{Q^2+M^2}$ preserve integrability at zero and exponential tails. One may first restrict the scaled frequencies away from zero and infinity, apply the sphere Weyl law on the restricted range and then remove these restrictions using the same counting bound. The gauge contribution $O(A/d^6)$ is lower order than $A/d^9$.

Put $r_0=(P/(AQ_*))^{1/9}$. Uniformly on compact intervals of $v=\log(r/r_0)$ the potential divided by $B A^{-4}\sqrt{P Q_*}$ tends in $C^2$ to
$$
 e^{-9v/2}+e^{9v/2}.
$$
The two powers come from $\ell^{-9}$ and $A d^{-9}$. The strict minimum gives (9) locally and the curvature claim.

To see that no lower minimum escapes this scaling region, first take $r$ bounded above. At leading order in $A^{9/2}V/B$ the common zero-wall image sum has weights
$(1-(-1)^j)(g+f(-1)^k)$.
They are nonnegative, and $j=\pm1,k=0$ alone give at least $4(g+f)r^{-11/2}$. The global estimates of Theorem 114.4 still apply to this leading comparison since the scalar offset gives at most $O_R(M^2 l^2 S)$ by $1-e^{-M^2t}\le M^2 t$ and the image integrals. This rules out that region at order $A^{-4}$. If $r\to\infty$ and $\ell\to0$, the two positive asymptotes just proved rule out $|v|\to\infty$. If $\ell$ stays bounded below on a subsequence, $A d^{-9}=\ell^9 A^{-8}$ is already too large. Indeed $V_z+V_{\rm face}\ge B Q_* A d^{-9}/2$ for all sufficiently small $A,d$, uniformly in $\ell$, since their relative errors depend only on $d$ and $c=A/A_*$. The gauge bound divided by $A d^{-9}$ is $O(d^3)$ uniformly. For small $c$ both contributions to $V_x$ in the paired prescription are nonnegative. Indeed the polynomial inside $\mathcal L$ is below one for $0<e^{-2x}<1$ and $c<1/2$, by checking its two endpoints and convexity. This proves localization of all global minimizers. Strict convexity on a neighbourhood of $v=0$ gives uniqueness for sufficiently small area.

For the negative sign take $r\to\infty$ first. The same coefficient of $B A d^{-9}$ is $Q_*+O_R(A)$ at fixed small $A$, from the face remainder. The $x$ interaction decays at large $\ell$ by the gap off the harmonic line and the $O(\ell^{-4})$ harmonic estimate. Equation (3) is lower order. This proves the claimed behavior in the specified subtraction. $\square$

**Corollary 114.7.** At the minimum (9) one has $\ell\asymp A^{4/9}$ and $d\asymp A^{5/9}$ in fixed units. Hence the effective exponent is $d\asymp\ell^{5/4}$. The weak mass grows as $A^{-1/18}$ and $M_W/(\pi/\ell)$ falls as $A^{7/18}$. The first extra scalar and the fourth family in the $(3,1)$ branch both stay above $M_W$ at small area. There is a parametrically wide $x$ band with the added scalars present. The fourth family enters only at $\pi/(2d)$ or above.

**Proof.** Substitute (9) into $\ell=\sqrt{Ar}$, $d=\sqrt{A/r}$ and (1). The first scalar gap and the fourth-family bound follow from the half-integer translations. The transported fermion residual in [35.2](https://github.com/arivero/conneskk/blob/master/results/issues/35.md#a-hamiltonian-on-the-reflected-product) is $O(c/\ell+c E)$ at zero link. It vanishes throughout the lower and intermediate bands and even at energies growing faster than $1/d$ but slower than $1/A$ in fixed units. The lower charged states therefore have the same Dirac limit. The calculation supplies an example of a ten-dimensional interval theory with extra bosonic fields above its lower window. $\square$

### Sensitivity to the action

The cancellation needed for (9) is specific. A mismatch in leading periodic short-cycle weight restores an $A/d^{11}$ term. Its ratio to the splitting term grows as $d^{-2}$ times a fixed coefficient. A missing bosonic partner restores positive short-cycle pressure. Excess bosonic weight gives the opposite sign. At fixed matching the critical value in the single-family case is
$$
 M_{\rm crit}^2 A_*=\frac{9 b\zeta(10)}{2\zeta(9)}\simeq6.20228.
$$
Raising the common mass above this value gives a positive short-direction force against further contraction at large $r$. The example uses $M^2=8/R^2$, the coexact scale already present in the form sector, as an independent benchmark. No symmetry has been shown to fix this equality.

These are nonlocal energies computed in a specified subtraction, with a classical action for the backgrounds. A four-dimensional vacuum constant can be dropped on a fixed Minkowski base. Shape-dependent terms cannot. In particular homogeneous counterterms can include
$$
 V_5\left[A\,U_{\rm bulk}+\ell\,U_z+d\,U_x+U_{\rm corner}\right].
$$
The $U$ functions can depend on the appropriate tangential and normal winding invariants, curvature, mass and wall data, subject to parity and the chosen boundary action. A reflection permits even powers of the normal derivative of an odd winding angle. Constant face tensions already change the force. A bulk monomial $|dw_2|^{2p}$ contributes in proportion to $A^{1-p}r^p$, hence $A^{1-10p/9}$ on (9). At $p=5$ it dominates $A^{-4}$ with a fixed nonzero coefficient. Constant stiffness and the quartic example are lower order there. Smooth terms whose rescaled first two derivatives vanish near (9) preserve the local minimum asymptotically. A global conclusion also requires control of both tails. If a regulator or a completion permits more general isolated-wall energies, those must likewise be matched. The ordinary gauge trace contains the complete projected towers of (3) but extra fields propagating on the five-sphere can change the leading power coefficient. The indefinite extension to small area assumes the displayed spectra and couplings remain valid. At a fixed physical cutoff, only finite members below the threshold of the missing physics can be assessed this way.

## Tests at finite area

**Numerical calculation (Python, NumPy and SciPy).** Use $R=A_*=1$, $n_1=n_2=1$, $X=\sqrt{1+A^2}$ and $k=A$ in the product-frame length unit. The added squared mass is eight. The constraints and the analytic predictions were recorded before each comparison. The [program](https://github.com/arivero/conneskk/blob/master/paper/minkowski_aspect.py) evaluates (2)–(3) with the actual sphere eigenvalues, then zeros a centered difference in $y$. For the sphere use one harmonic state and the [coexact multiplicities of 35.5](https://github.com/arivero/conneskk/blob/master/results/issues/35.md#measuring-the-two-electric-lifts) for $p=0,\ldots,4$ and $j\ge1$:
$$
 \lambda^2=(j+p)(j+4-p),\qquad
 g_{jp}=\frac{(2j+4)(j+4)!}{p!(4-p)!(j-1)!\,\lambda^2}.
$$
The sum includes both signs. The program combines $p$ and $4-p$.

In the first two integrals of (2) use Gauss–Legendre quadrature in $\log(t/d^2)$ from $-4.5$ to 14. In (3) use the same rule with $t/A$. Sum the images at small argument and the Jacobi transform at large argument. In the interaction integrate radially with $\ell Q=\ell Q|_{p_E=0}+v^2$. The two resolutions use 128 and 192 heat nodes, 32 and 48 radial nodes and aspect steps $2\times10^{-4}$ and $10^{-4}$. The radial cutoff on both the base frequency and $v^2$ increases from 22 to 28, with an independent heat cutoff described in the program. These are floating-point convergence checks. Existence for sufficiently small area is the analytic result. At the tabulated areas the numerical solve tests a stationary point and its local curvature.

**[First registration](https://github.com/arivero/conneskk/commit/5383c6d7c5761888068d7a9ea4d7bede626a7cc3).** The first two rows test $y/A$. The other rows test $\ell/d$. The curvature column gives $\partial_y^2 U$ at the numerical solution. The relative tolerances are 3% for the periodic tilt, 0.3% for the flavour ratio and 5% for the paired ratio.

| Spectrum | $A$ | Target | 128 | 192 | Curvature |
|:---|---:|---:|---:|---:|---:|
| Periodic | 0.01 | −0.0236375 | −0.0253786 | −0.0253786 | 118.909 |
| Periodic | 0.001 | −0.0236375 | −0.0238122 | −0.0238122 | 120.414 |
| Flavour | 0.01 | 1.065166 | 1.064794 | 1.064794 | 336.926 |
| Flavour | 0.001 | 1.065166 | 1.065130 | 1.065130 | 341.112 |
| Paired | 0.01 | 1.94914 | 1.941723 | 1.941723 | 6.728 |
| Paired | 0.001 | 2.51741 | 2.516031 | 2.516031 | 2.073 |

Five comparisons pass. The first misses by 7.37% of the small tilt, stable under refinement. The ratio itself is $0.99974625$ there. This discrepancy led to Proposition 114.5.

**[Second registration](https://github.com/arivero/conneskk/commit/bbf0be5649a3e059306f6515c14504f8e94005e1).** On two unused areas, (7) forecasts $y/A=-0.0245113793$ at $0.005$ and $-0.0239870412$ at $0.002$. The finite sums give $-0.0245097$ and $-0.0239868$. Both pass the new $0.05\%$ criterion with relative errors below $0.007\%$. The original leading-order miss stands.

**[Three-family registration](https://github.com/arivero/conneskk/commit/4d62a75ff22ef11186bdb143a547e31b7f2ebe88).** Give each of the four fermion channels its corresponding scalar set. Equations (8)–(9) give $P=9.75254715$, $Q_*=1.60970758$ and a weak pole prediction from (1). The independent variable in this comparison is the area. No length ratio is fitted.

| $A$ | Predicted $M_W\ell/\pi$ | Numerical $r$ | Numerical $M_W\ell/\pi$ | Curvature |
|---:|---:|---:|---:|---:|
| 0.005 | 0.170935 | 2.222619 | 0.172334 | 12.585 |
| 0.0002 | 0.0467011 | 3.155645 | 0.046815 | 2.336 |

Both pass the 2% criterion, with errors of 0.82% and 0.24%. The comparison inserts the finite determinant minimum into the same tree mass law. It checks the asymptotic selection of the geometry within the model. It does not test the tree action against experimental data.

## Physical interpretation

The external Minkowski prescription separates the origin of the Standard Model operators from the origin of the observed long-distance gravitational force. It still leaves measurable conditions on the geometry. The first test of a proposed extension is the signed count of modes contributing to a winding around the short direction. If that cancels, the next test is the difference of the bulk heat coefficients and the winding energy of the two faces. A calculation restricted to the light family would miss both effects.

The three periodic families and the reflected fourth have a stable, modest asymmetry by themselves. A growing intermediate band is possible with a further spectrum, and it survives the moving fermion wall over an open range of mass splittings. The next physical problem is to derive the boson count and translation from a parent symmetry or field complex, including the remaining bosonic harmonics and constraints. The decisive comparison is whether the leading short-direction coefficient vanishes and the corrected coefficient $Q_*$ is positive in that parent. Independently, the finite local terms, stability of the other moduli, and a quantum completion of the chiral boundary fields remain open.

**Provenance.** GPT-6.3 Astra derived the shape estimates, spectra and numerical comparisons for the wall family. The [literature record](https://github.com/arivero/conneskk/blob/master/paper/LITERATURE.md#the-geometric-photon-and-selection-of-the-interval-lengths-12-december-2026) separates classical precedents from the application here. The [ledger](https://github.com/arivero/conneskk/blob/master/ledger.pl) records the scope of independent checks.
