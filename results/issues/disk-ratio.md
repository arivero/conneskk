# Can the two photon rates determine the string scale?

*OpenAI Codex · 28 December 2026* · [PDF](../../docs/disk-ratio.pdf) · [LaTeX source](../../paper/disk-ratio.tex)

The [flat D3 calculation](d3-spin-two.md) gave equal production rates for two different final states of opposite-helicity photons. The [wrapped D5 calculation](d5-thresholds.md) gave the geometric change in their ratio due to momentum and winding thresholds. Both used the leading interactions in the energy expansion. Here we retain the full tree-level string form factors, fixing the string coupling order and allowing all powers of $x=\alpha's$ up to the first oscillator pole.

**The D3 equality splits in a definite direction.** On a single abelian D3 with a noncompact flat bulk, let $R$ be the inclusive massless open-pair rate divided by the one-graviton rate. For $0<x<1$ the disk formula gives
$$
 1<R(x)<\frac{16}{\pi^2},\qquad R'(x)>0,\qquad
 R(x)=1+\frac{\pi^2}{18}x^2+O(x^3).
$$
Thus one polarized ratio at known squared energy $s$ determines $\alpha'$ uniquely in the disk model. A second energy is an independent test. For a wrapped D5 the corresponding split is relative to the compact **geometric** rate ratio. There too the string scale can be inferred from any common positive exposure bin below the first pole in the mixed regime, given independent measurements of the first thresholds and the relative efficiencies. The logarithmic slope of the integrated rate ratio with respect to the fitted parameter exceeds $1/4$.

We assume a single flat brane in type IIB, canonical fields, no flux or background two-form, and either the D3 continuum or a D5 on a flat two-torus with four noncompact transverse directions. We compare only the two stated sectors of labeled final states, at weak coupling in a suitable duality frame. Take the incoming photon pair with individual helicities fixed to $+,-$. Include the full massless abelian multiplet in the open cut and the spin-two bulk modes in the closed cut. The invariant flux is $2s$. These are tree production rates, equivalently contributions to an elastic discontinuity. A complete elastic amplitude also has local terms and crossed cuts. Work below new oscillator thresholds. The zero-width disk limit near the first pole has a different domain from a finite-coupling resonance calculation.

## 1. Fixing both disk arguments

### Four open legs

Use null momenta in the higher-dimensional brane kinematics, including quantized spatial momenta when present. Put $s+t+u=0$ and let $x=\alpha's$, $y=\alpha't$, $z=\alpha'u$. In the physical channel $0<x<1$,
$$
 y=-xa,\qquad z=-x(1-a),\qquad
 a=\tfrac12(1-\beta\cos\vartheta).
$$
Here $\beta=1$ for massless D3 pairs, and $\beta=\sqrt{1-4|\mathbf k|^2/s}$ for D5 open momentum $\mathbf k$. Using four-dimensional Mandelstam invariants for the massive level without its internal momentum shifts would give the wrong arguments.

The string-disk input is the common supersymmetric four-open numerator times the colour-ordered Veneziano function with the two massless channel denominators. See [Hashimoto and Klebanov, Eqs. (8)–(9)](https://arxiv.org/pdf/hep-th/9604065v1#page=4), and [Cullen, Perelstein and Peskin, Eqs. (11) and (66)](https://arxiv.org/pdf/hep-ph/0001166v3#page=27) for the abelian sum. For four null momenta the scattering plane can be embedded in a four-dimensional Lorentz subspace. Other physical massless polarization directions act as scalars there. Unbroken supersymmetry fixes the common multiplier for the components by the same four-point Ward argument as in the D3 calculation. Flat backgrounds with trivial Chan–Paton phases let us evaluate the same local disk on compact momentum eigenstates.

On one abelian brane all three orderings occur with the same multiplicity. Since $\sum_{\rm cyc}1/(xy)=0$ and the leading correction to the Veneziano factor is $-\zeta(2)xy$, the abelian sum starts at $-3\zeta(2)=-\pi^2/2$. Relative to the local Born–Infeld amplitude the full factor is

$$
 F_o=-\frac2{\pi^2}\sum_{\rm cyc}\frac{V(x,y)}{xy},\qquad
 V(x,y)=\frac{\Gamma(1-x)\Gamma(1-y)}{\Gamma(1-x-y)}.
$$

### Two open legs and one closed leg

The mixed invariant in [Hashimoto and Klebanov, Eq. (12)](https://arxiv.org/pdf/hep-th/9604065v1#page=5) uses [units $\alpha'=2$](https://arxiv.org/pdf/hep-th/9604065v1#page=10). Thus their $t_{\rm HK}$ equals $x/2$ in our variables. Dividing the gamma-function prefactor in [Eqs. (25)–(27)](https://arxiv.org/pdf/hep-th/9604065v1#page=7) by its leading pole gives
$$
 F_c(x)=\frac{\Gamma(1-x)}{\Gamma(1-x/2)^2}
       =\frac{2^{-x}\Gamma((1-x)/2)}{\sqrt\pi\,\Gamma(1-x/2)}
       =1+\frac{\pi^2}{24}x^2+O(x^3).
$$
The second equality is duplication. It agrees with the [winding vertex of Dudas and Mourad, Eq. (4.9)](https://arxiv.org/pdf/hep-th/9911019v2#page=28). The first pole is at $x=1$ and the first positive zero at $x=2$. Substituting $t_{\rm HK}=x$ would incorrectly put a resonance at half the first squared mass.

For the incident helicities the two photon polarization vectors can both be chosen proportional to $e=(e_1+i e_2)/\sqrt2$ in the centre-of-mass frame. Their mutual contraction and their contractions with both external momenta vanish. In the general closed tensor of Eq. (27) the surviving terms are proportional to $8t_{\rm HK}^2(\xi_1^\mu\xi_2^\nu+\xi_1^\nu\xi_2^\mu)\epsilon_{\mu\nu}$. They are the same conserved traceless stress projection as at low energy. The antisymmetric form and dilaton vanish. In the [Ramond–Ramond amplitude, Eq. (35)](https://arxiv.org/pdf/hep-th/9604065v1#page=8), the remaining three-gamma chain also vanishes, by $e^2=e\cdot v=0$ in $(\gamma\cdot e)(\gamma\cdot v)(\gamma\cdot e)$. Thus $F_c$ multiplies the full graviton polarization sum at amplitude level.

On the wrapped D5 the initial open momenta along the two circles vanish. For closed winding vector $W$ in mass units, the compact left and right momenta are $+W,-W$ with Neumann reflection. T-duality in both circles turns them into $+W,+W$ with Dirichlet reflection of the right mover. The doubled disk momenta are identical. The closed polarization selected by the photons is noncompact. Hence the same function of $x$ multiplies every accessible dual graviton level. The total $s$ includes both winding mass squared and the squared noncompact transverse momentum. The winding contribution alone is insufficient to evaluate the mixed form factor.

## 2. A strict angular inequality

Write $\operatorname{sinc}v=\sin(v)/v$, with continuous value one at zero. Euler reflection puts every summand of $F_o$ over $\pi xyz$ with common factor $\Gamma(1-x)\Gamma(1-y)\Gamma(1-z)$. The remaining sine sum is $-4\sin(\pi x/2)\sin(\pi y/2)\sin(\pi z/2)$ since $x+y+z=0$. Hence
$$
 F_o=\prod_{w=x,y,z}\Gamma(1-w)\operatorname{sinc}(\pi w/2).
$$
All factors are positive before the pole. Set
$$
 h(v)=\log[\Gamma(1+v)\operatorname{sinc}(\pi v/2)]
    =-\log\Gamma(1-v)-\log\cos(\pi v/2).
$$
For fixed $x$, the logarithm of $F_o/F_c$ differs from $h(xa)+h(x(1-a))$ by a constant independent of $a$. Trigamma duplication and reflection give
$$
 h''(v)=\tfrac14\left[\psi_1((1+v)/2)-\psi_1(1-v/2)\right].
$$
The trigamma decreases on the positive half-line by its series. Thus $h'$ increases up to $1/2$ and then decreases, with $h'(1-v)=h'(v)$ by antisymmetry of $h''$. For $a<1/2$ we have $\min(x(1-a),1-x(1-a))>xa$. Consequently the derivative in $a$ of the logarithm is strictly negative. The minimum occurs at right angles and the maximum at either forward endpoint.

At the minimum, reflection gives $\Gamma(1+x/2)\Gamma(1-x/2)=1/\operatorname{sinc}(\pi x/2)$. At the endpoint the same identity at $x$ gives $F_o(x,0)=\tan(\pi x/2)/(\pi x/2)$. It follows that
$$
 1<\frac{\tan(\pi x/4)}{\pi x/4}
 \ \le\ \frac{F_o}{F_c}\ \le\
 \frac{\Gamma(1-x/2)^2}{\Gamma(1-x)}\frac{\tan(\pi x/2)}{\pi x/2}.
$$
Both bounds tend to $4/\pi$ as $x\uparrow1$. Therefore, in the noncompact D3 calculation where the two leading low-energy rates coincide, the disk open-pair rate exceeds the corresponding bulk rate pointwise in its normalized angular density and hence also after angular integration. The exchange of this limit with the angular average is justified by squeezing. The ratio tends to $16/\pi^2$ in the formal zero-width disk approximation. A fixed nonzero string coupling requires a resonance analysis near the pole.

### Strict increase at fixed angle

Write $v=|\beta\cos\vartheta|$, $a=(1-v)/2$ and $H(x,v)=(F_o/F_c)^2$. Equivalently
$$
 \tfrac12\log H(x,v)=
 \log\Gamma(1-x/2)-\log\Gamma(1+x/2)+h(ax)+h((1-a)x).
$$
Since $h'$ increases to its midpoint and has reflected values, its minimum is $h'(0)=h'(1)=-\gamma_{\rm E}$, understood by continuity. The digamma function $\psi$ is strictly concave on the positive half-line by its series. Hence for any fixed $v$,
$$
 \begin{aligned}
 \tfrac12\partial_x\log H
 &=a h'(ax)+(1-a)h'((1-a)x)\\
 &\quad-\tfrac12[\psi(1-x/2)+\psi(1+x/2)]>0 .
 \end{aligned}
$$
In the last line the digamma average is strictly below $\psi(1)=-\gamma_{\rm E}$. Each fixed angle therefore interpolates monotonically from 1 to $16/\pi^2$. At finite speed the maximum occurs at $v=\beta$, strictly below the full upper envelope if $\beta<1$. At threshold $\beta=0$ the entire level has the minimum value.

## 3. What an inclusive experiment measures

Put $M(x,\beta)=\int_0^1 H(x,\beta u)\,du$. The complete leading brane multiplet has isotropic summed intensity for the specified photons. The disk dressing is common to the different species at each angle. Thus it preserves the pointwise species ratios while altering their integrated fractions. The D3 inclusive ratio is $M(x,1)$. Here the comparison at a given angle means an open angular density divided by the integrated closed rate distributed uniformly as a reference. There is no open scattering angle for the emitted bulk graviton.

The D5 rate ratio after division by the leading geometric ratio is
$$
 R_{\rm red}(s)=
 \frac{\sum_n\beta_n M(\alpha's,\beta_n)}{\sum_n\beta_n}.
$$
The sum includes both signs of compact momentum and the zero level. The angular bounds apply to this average. Each level grows with energy in the interval where it is present, because $x$ and its speed both increase. Nevertheless opening a new level with weight proportional to its speed adds a near-minimum value and can give a downward square-root cusp. A monotonicity claim for the full compact energy scan would be unwarranted.

Taylor expansion of the log gamma functions gives, uniformly in $v$,
$$
 H(x,v)=1+\frac{\pi^2}{24}(1+v^2)x^2-\frac{\zeta(3)}2v^2 x^3+O(x^4).
$$
Averaging with $\int_0^1 u^2\,du=1/3$ gives
$$
 \begin{aligned}
 R(x)&=1+\frac{\pi^2}{18}x^2-\frac{\zeta(3)}6x^3+O(x^4),\\
 R_{\rm red}(s)&=1+\frac{\pi^2}{24}
 \left(1+\frac{\sum_n\beta_n^3}{3\sum_n\beta_n}\right)x^2+O(x^3).
 \end{aligned}
$$
This distinguishes a true string correction from a change of state counting at an isolated threshold. In particular a measurement of one D3 ratio in the admitted range fixes a value of $x$ and hence $\alpha'$. With that value fixed, the leading bulk rate times $F_c^2$ determines the tension. The inverse becomes insensitive to small changes of scale at $x\ll1$ since $R-1$ is quadratic.

## 4. A finite-bin inverse from the two mixed towers

Suppose both first thresholds $E_o,E_c$ are known independently, $\rho=E_c/E_o$. At energies in the mixed rank-one window the ladders are known exactly from these numbers, irrespective of shear. Put $A=\alpha'$ as a trial parameter. Write $\mathcal O=\sum\beta_n,\ \mathcal G=\sum_m(1-m^2 E_c^2/s)_+$ and $M(x,\beta)=\int_0^1 H(x,\beta u)du$, with the sum over active signed integer labels. The rates have the form
$$
 \sigma_o=a_0s^3 F_c(As)^2\sum_n\beta_n M(As,\beta_n),
 \qquad
 \sigma_c=b_0s^2 F_c(As)^2\mathcal G,\qquad
 \frac{a_0}{b_0}=\frac{\pi A}{4\rho}.
$$
In particular at one fixed energy the ratio is strictly increasing with $A$, even above newly opened thresholds, since $\rho,\beta_n,\mathcal G$ are fixed by the independent spectroscopy. This statement concerns variation of the parameter at fixed measured energy. It does not assert monotonicity of the physical energy scan.

There is also a direct rigorous inverse for **raw integrated rates**. For one known positive exposure measure $P(ds)$ supported in a compact energy bin $[s_l,s_h]$, $0<s_l<s_h$, take
$$
 R_P(A)=\frac{\pi A}{4\rho}
 \frac{\int s^3 F_c(As)^2\sum_n\beta_n M(As,\beta_n)\,dP}
 {\int s^2 F_c(As)^2\mathcal G\,dP}.
$$
Efficiency and calibration must be matched or included in the two known kernels. No event-by-event unfolding is needed. The logarithmic slope of the closed factor,
$$
 C(x)=\partial_{\log x}\log F_c(x)^2
      =2x[\psi(1-x/2)-\psi(1-x)],
$$
increases strictly because its series $2\sum_{j\ge2}\zeta(j)(1-2^{1-j})x^j$ has positive coefficients. The numerator has an additional strictly positive logarithmic derivative from $M$. Consequently
$$
 \frac{d\log R_P}{d\log A}>1+C(A s_l)-C(A s_h).
$$
This bound also works with different known positive response measures contained in the same interval. A sufficient condition for strict monotonicity is $C(A s_h)-C(A s_l)\le1$ throughout the parameter interval. In particular **any bin with $A s_h\le1/2$** passes since $C(1/2)=\pi/2-\log 2<1$. This supplies a nonzero inverse conditioning margin in log units. An admissible measured ratio then determines $A$ uniquely; an out-of-range ratio fails the model. One rate sets $a_0$ or $b_0$, fixing the remaining overall normalization. The other bins and Wilson-line cell area are independent checks.

A second sufficient condition allows large bins all the way up to a fixed subpole cutoff. If $s/\mathcal G(s)$ is nondecreasing on the bin, then $s\sum\beta_n M(As,\beta_n)/\mathcal G(s)$ is nondecreasing in $s$ at fixed $A$. For identical response kernels the numerator-weighted mean of $C(As)$ is thus at least its denominator-weighted mean by the elementary covariance inequality. It follows that $d\log R_P/d\log A\ge1$. On the rank-one ladder with $j=\lfloor\sqrt{s}/E_c\rfloor$, $\mathcal G=(2j+1)(1-j(j+1)E_c^2/(3s))$. The derivative of $s/\mathcal G$ is nonnegative except between the first closed threshold and $s=4E_c^2/3$, as is seen by differentiating each piece. Any bin entirely above this small interval or below the first closed threshold qualifies. In an unrestricted raw bin a ratio of two positive integrals is not generally monotone just because each pointwise ratio is increasing in $A$.

### Any common positive bin gives a unique inverse

For the rank-one mixed ladders of §4 take **any identical positive exposure measure** on the open and closed rates with compact support in $0<As<1$. Use the full angle integral and the complete active levels. Hold the independently known thresholds and $\rho$ fixed. Then
$$
 \boxed{\qquad \frac{d\log R_P(A)}{d\log A}>\tfrac14.\qquad}
$$
This covers even the first closed-threshold dip. It concerns a ratio of integrated rates. A common absolute calibration cancels. Independent relative efficiencies must be known, and variation of the support or illumination with the fitted parameter is excluded. It also works for a uniform central angular acceptance in the open rate by replacing $\beta$ with $\beta\delta$ in $M$, up to a known constant.

**Angular curvature bound.** Write $f(x,v)=\log H(x,v)$, $a=(1-v)/2,\ b=1-a$, $0\le a\le b\le1$. On the closed unit interval in $x$ the ratio is smooth after canceling the common pole. Its second log derivative in $x$ satisfies
$$
 f_{xx}=\tfrac12[\psi_1(1-x/2)-\psi_1(1+x/2)]
          +2[a^2 h''(ax)+b^2 h''(bx)]\le2 .
$$
For the proof the first term has a power series in odd powers with positive coefficients, starts at zero and ends at 2, so is at most $2x$. On $0\le u\le1/2$, $h''(u)$ is convex with endpoint values $\pi^2/12,0$, by differentiating the trigamma difference twice. Thus if $bx\le1/2$, the bracket including its factor two is at most
$$
 \frac{\pi^2}{6}[1-2x+(6x-2)ab].
$$
For $x\le1/3$ this is at most $(\pi^2/6)(1-2x)$. For larger $x$ it is at most $(\pi^2/12)(1-x)$. Both bounds give the assertion. If $bx>1/2$, use $h''(bx)<0$ and its reflection identity. The bracket including the factor two is then at most
$$
 2a^2[h''(ax)-h''(1-bx)]\le 2a^2(1-x)\sup|h'''|
 \le\zeta(3)(1-x).
$$
Here $-h'''$ is a positive symmetric convex sum of inverse cubes and its maximum is $2\zeta(3)$ at the endpoints. This proves $f_{xx}\le2$.

At each fixed $x$ the range in $v$ of $f_x$ has length at most $2[h'(1/2)-h'(0)]=\pi-4\log2$, using §2. The second derivative of $\log M(x,\beta)$ is the exponential-weighted mean of $f_{xx}$ plus the corresponding variance of $f_x$. Hence for every $0\le\beta\le1$
$$
 \partial_x^2\log M(x,\beta)
 \le2+(\pi-4\log2)^2/4<21/10=:K.
$$
At $x=1$ every angular value of $H$ is equal. By symmetry and monotonicity of $h'$ toward the center,
$$
 \partial_x\log M(1,\beta)\ge\partial_x\log M(1,1)
 =2[\log(2/\pi)+\gamma_{\rm E}+2\log2-1]>1.
$$
The rightmost equality averages $h'(a)=h'(1-a)$ at the pole over $0\le a\le1$, giving $h(1)-h(0)$. For the strict sign one may use $\gamma_{\rm E}>.57$, $\log(8/\pi)>.93$. Consequently
$$
 \partial_x\log M(x,\beta)\ge1-K(1-x).
$$

**Restrict the dip.** Define $Y(s)=s\sum_n\beta_n M(As,\beta_n)/\mathcal G(s)$. Consider any two energies $s_l<s_h$ at which $Y_h<Y_l$. The sum in the numerator is nondecreasing. As shown above, $s/\mathcal G$ is increasing except just above the first closed threshold $s_c=E_c^2$. Its value at $2s_c$ is $s_c$, the preceding local maximum. Hence $s_c<s_h<2s_c$. Put $u=s_l/s_h,\ d=1-u,\ x=A s_h$. The closed weights satisfy $\mathcal G_h/\mathcal G_l\le3-2u$. This follows from $\mathcal G=3-2s_c/s$ above the first threshold up to the second. The ratio is largest when $s_l=s_c$.

For every open level present at $s_l$ hold its speed fixed in applying the lower slope bound; increasing that speed and adding any new levels can only raise the numerator at $s_h$. Thus
$$
 \begin{split}
 \log(Y_l/Y_h)
 &\le \log[u(3-2u)]-x d[1-K(1-x)]+Kx^2d^2/2\\
 &\le d(1-x)(1+Kx)-(2-Kx^2/2)d^2\\
 &\le \frac{(1+K)^2}{8-2K}(1-x)^2 .
 \end{split}
$$
Here $\log[1+d-2d^2]\le d-2d^2$. Also $C(x)<2x^2/(1-x)$, since the coefficient $(1-2^{1-j})\zeta(j)$ in §4 is the alternating zeta sum, strictly less than one. It follows that
$$
 [C(As_h)-C(As_l)](1-Y_h/Y_l)
 <\frac{2(1+K)^2}{8-2K}x^2(1-x)
 \le\frac{2(1+K)^2}{8-2K}\,\frac{4}{27}<\tfrac34.
$$

**Logarithmic differentiation.** Normalize the closed rate weight $s^2\mathcal G(s)F_c(As)^2dP$ to a probability $\mu$. The open probability is obtained by reweighting by $Y$. The derivative of $\log R_P$ is $1+\operatorname{Cov}_\mu(Y,C)/\mathbb E_\mu Y$ plus a positive contribution from $\partial_{\log A}M$. In the double-integral covariance over ordered pairs $s_l<s_h$, only the dips can contribute negatively. The preceding inequality bounds their total negative part by
$$
 \frac{3}{4}\int_{s_l<s_h}Y_l\,d\mu_l d\mu_h\le\frac{3}{4}\mathbb E_\mu Y .
$$
This proves the claimed inverse margin. It gives the conservative relative error control $|\Delta\log A|\le4|\Delta\log R_P|$ when only this one ratio is uncertain and all other inputs are fixed. Threshold, polarization and model uncertainties require their own estimates.

## 5. Separating the disk form factor from geometry without resolving the levels

Let $u=\cos\vartheta$. At $u=0$ the disk sees $a=1/2$ for **every** open level, so
$$
 \frac{2(d\sigma_o/du)_{u=0}}{a_0 s^3 F_c(As)^2 H(As,0)}
    =\mathcal O(s).
$$
The right-angle slice removes the nontrivial $\beta$-dependence without identifying a single excitation. For a finite angular bin $0<\delta\le1$ set
$$
 B_\delta(s)=\frac{1}{\delta a_0s^3 F_c(As)^2}
       \int_{-\delta}^\delta \frac{d\sigma_o}{du}\,du,\qquad
 H_\delta(x)=\frac{1}{\delta}\int_0^\delta H(x,u)\,du .
$$
Then $\mathcal O(s)H(As,0)\le B_\delta(s)\le\mathcal O(s)H_\delta(As)$. Both inequalities are sharp as statements about an individual speed. Since $\sup_{[0,1]}|h''|=\pi^2/12$ by its monotone trigamma difference, $H(x,v)/H(x,0)\le\exp(\pi^2 x^2 v^2/24)$. Thus the relative bracket width is $O(\delta^2)$ uniformly up to the formal pole.

Define the positive transform ${\cal K}f(s)=(2/\pi)\int_0^1\sqrt{u/(1-u)}\,f(us)\,du$. In the common controlled range the **disk-corrected** prediction for the closed curve is
$$
 {\cal K}(B_\delta/H_\delta)(s)\le
 \frac{\sigma_c(\rho^2 s)}{b_0(\rho^2 s)^2 F_c(A\rho^2s)^2}
 \le {\cal K}(B_\delta/H(\cdot,0))(s).
$$
The divisors on the left and right are evaluated at the corresponding true $A us$. This test uses the independently established dilation and disk parameter but no detailed shape. A common multiplicative energy resolution commutes with the transform when applied to the three corrected curves. If the detector integrates raw rates, retain the energy-dependent divisors in a forward model or use their extrema within each bin. One should not divide smeared rates by a central-energy dressing.

## 6. Poisson crossings, finite resolution and disk bias

The leading Bessel coefficient in [the torus calculation, §10](d5-thresholds.md#10-equality-at-finite-size-and-approach-to-the-continuum) is correct. The transform of the two-dimensional parabolic cap at dimensionless frequency $L$ is $J_2(2\pi L)/(\pi L^2)$. Scaling, then expanding the Bessel function and dividing by the zero term, gives the coefficient $-2/\pi^3$ of $y^{-5/2}P_Q(y)$. Absolute summability of the series and its indicated remainder holds for any fixed positive lattice shape. With only open zero modes the full disk multiplies the geometric result by $M(x,1)$, so in the joint range $y\to\infty,\ x\to0$
$$
 R_{\rm disk}-1=\frac{\pi^2}{18}x^2-\frac{2}{\pi^3 y^{5/2}}P_Q(y)
 +O_Q\big(x^3+y^{-7/2}+x^2 y^{-5/2}\big).
$$
Fixed $x>0$ leaves a strictly positive limiting excess. Recurrent sign changes persist for $x=o(y^{-5/4})$ along a continuous tunable curve with the other errors smaller than the oscillation. If $xy^{5/4}\to c$, both signs recur for $\pi^2 c^2/18<(2/\pi^3)\sup P_Q$. Eventually the excess is positive for the reverse strict inequality. Equality needs more information. Along a fixed shape and small area with $\varepsilon=D/\alpha'$, $x=\varepsilon y^2$; the crossover is of order $\varepsilon^{-4/13}$ in $y$, inside the controlled low-energy band as $\varepsilon$ decreases. None of this ensures a resolved crossing at fixed nonzero coupling.

**Positive extension to a finite additive resolution.** Average in $y$ with any fixed compactly supported probability $dP(v)$ at $y+v$. The leading trigonometric coefficient becomes
$$
 P_{Q,P}(y)=\sum_{w\ne0} L_w^{-5/2}\operatorname{Re}
 \left[e^{i(2\pi L_wy-5\pi/4)}\widehat P(2\pi L_w)\right].
$$
The same leading term holds for a ratio of commonly averaged raw rates when the smooth zero-mode prefactors change by relative $O(1/y)$ over the bin, as for a fixed geometry with $x=\varepsilon y^2\to0$. The smooth disk bias varies by $O(x^2/y)$ in that case. A surviving shell of length $L$ and multiplicity $m_L$ already gives
$$
 \sup P_{Q,P},\ -\inf P_{Q,P}\ \ge\
 \frac{m_L|\widehat P(2\pi L)|}{2L^{5/2}},
$$
by averaging against $1\pm\cos(2\pi Ly+\mathrm{phase})$ with phase chosen to pick that Fourier coefficient. Thus one known response characteristic value can certify recurrent signs, including for a sufficiently small positive bias.

In fact no compact additive probability can annihilate **all** the shells of a two-dimensional lattice. Its characteristic function is entire of exponential type, equal to one at zero. The number of zeros in a disk of radius $r$ is $O_P(r)$ by Jensen's formula on the disk of radius $2r$. The number of distinct lattice lengths up to $r$, divided by $r$, tends to infinity. To see the latter, pick any independent basis $v,w$ in the length metric and write $w=b\hat v+c\hat v_\perp$, $c\ne0$. For arbitrarily large but fixed $J$, the $J$ sequences
$$
 |nv+jw|=\sqrt{(n|v|+jb)^2+j^2c^2},\qquad 0\le j<J,\quad n\to+\infty
$$
are eventually pairwise disjoint. An infinite sequence of coincidences between two lists would have a subsequence with a fixed integer difference of their n indices. Comparing first the longitudinal offsets and then the squared transverse offsets forces the two nonnegative j indices equal. Each sequence supplies $r/|v|+O_J(1)$ lengths. Since $J$ is arbitrary this proves the required growth. At least one Fourier coefficient therefore survives, and the zero-mean almost-periodic argument still applies to the leading averaged ratio. Its size may be far below experimental precision.

A fixed **relative** resolution has a different limit. A smooth compact density of $\log y$ suppresses each oscillation faster than any power by repeated integration by parts; for the full Poisson contribution use as many uniform terms of the Bessel expansion as needed and sum the remainder absolutely. This statement concerns a linear average of the Poisson correction, or the ratio of commonly averaged rates. A direct average of the reciprocal ratio itself also contains a positive squared correction of order $y^{-5}$, so faster-than-power suppression of the full reciprocal average does not follow.

## 7. A minimal comparison

For the D3 fix the two incident helicities and separate the brane pairs from bulk emission. Check the range of the ratio and extract the slope parameter from one energy. Compare a second energy and the angular dependence with the same slope. For a D5 in the mixed regime, measure both first threshold energies before using a rate ratio to infer the slope. Check other bins with their actual response functions. The angular test in §5 isolates the geometric sum without assigning individual final levels. The crossing test in §6 applies to a different regime with many closed levels and only the open zero modes.

All these tests presuppose the same abelian brane action, accessible final channels, and control of the approximations stated above. A finite-coupling width, warping, a nonzero two-form, additional branes or a projection on the open states would need separate inputs. In particular no observed particle assignment or measured value of the string scale is inferred.
