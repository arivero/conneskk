# Rotor energy of a transported exceptional excitation

This is a scout for the mirror problem in T18 and [issue 42](42.md). We keep the orbit, the pairing and the vacuum transport law fixed, vary the hopping and measure the rotor energy above the paired vacuum in the one-quasiparticle sector. In the model below it is at least **0.15 times the reset rate**, uniformly in volume. Changing the relative phase of the two allowed pairing tensors can instead give zero rotor cost to a centre-charged amplitude.

## The model and the transport

Use one independent rotor at every paired site, with probability measure the invariant volume on $\mathcal O=E_6/F_4$. Each reset at rate $\rho$ follows a shortest geodesic at constant speed over $0\le t\le1$ in the trace metric. The cut locus has measure zero. Allow the integral kernel to be specified almost everywhere. Write $e=I/\sqrt3$. Take the [symmetric unitary matrix of Proposition 42.3](42.md#change-of-the-pairing),
$$
 C=2ee^T-1,\qquad M(gI)=\bar g C g^\dagger .
$$
For each spin copy the on-site Hermitian doubled matrix in a fixed hole-spin frame is
$$
 A_0(X)=\begin{pmatrix}0&M(X)\\M(X)^\dagger&0\end{pmatrix}.
$$
The antisymmetric spin factor $i\sigma_2$ in the creation block gives this form after a constant rotation. We retain the full particle and hole space when adding hopping. Each site has 27 flavours and two spin components.

Use [Craig, (S148)–(S150), pp. S150–152](https://arxiv.org/pdf/2612.33953v1#page=161) with this choice of sites and moves. For the gapped matrices here the smoothed sign equals the sign. Put
$$
 S=\operatorname{sgn} A,\quad P=(1-S)/2,\quad
 \dot W=[\dot P,P]W,\qquad W(0)=1.
$$
The Fock transport lifts $W$. Choose the phase correction in (S150) to transport the paired vacuum exactly. In that vacuum frame a creation operator transforms by $W$ on the unoccupied space. Thus the one-excitation reset $K_c$ averages $W$ from the old value of rotor $c$ to the new one. It acts by restriction of that same kernel on the full doubled space. We use both signs of the band for estimates. The kinetic term is $\rho\sum_c(1-K_c)$.

Here the vacuum phase convention is available globally. The base is a finite product of the orbit, which has $\pi_1=\pi_2=0$ by [Proposition 130.2](../130_a_floor_above_nine.md#1-the-space). In particular the vacuum line is trivial. On-site the curvature in (S149) vanishes by the off-diagonal form of $A_0$ and the zero trace of a commutator. For the weak hopping below, deforming it to zero keeps the gap open. The integrated curvature of any closed surface is unchanged, hence zero. Equivalently a global vacuum section makes the curvature exact. Apply the reference-path prescription on p. S152, filling triangles in the orbit and using the product squares. In a global gauge each flux is the real integral of the vacuum connection on the boundary. The reference construction cancels the vacuum phase up to a change of vacuum section. This justifies using $W$ without an additional scalar phase.

## The reset at one site

**Proposition 42.6.** With $A=A_0$ on one site, the top of the spectrum of the transported reset on the doubled space is at most $1/\sqrt2$.

**Proof.** The positive graph is $(Mv,v)/\sqrt2$. Parallel transport on its lower amplitude has equation
$$
 \dot v=-\tfrac12 M^\dagger\dot M v .
$$
The negative graph gives the same equation. On the full doubled space $[\dot P,P]=\dot A_0 A_0/2$ is block diagonal, with this evolution in the lower block and its complex conjugate in the upper. It suffices to study a single complex rank-27 lower block.

The integral kernel is unitary pointwise, Hermitian under reversal and equivariant for the action $v(X)\mapsto g v(g^{-1}X)$. It commutes with the antilinear involution $R_Xv=M(X)^\dagger\bar v$. Indeed, exchanging and conjugating the two entries of the graph is a fixed real structure preserving the positive projection at every point. It commutes with the Kato equation and induces $R_X$ on the lower amplitude. This real structure matters for multiplicities.

The only invariant section up to scalar is $u(gI)=ge$, since the stabilizer fixes just the scalar line. We compute its reset eigenvalue. From [the geodesics in Proposition 42.1](42.md#the-projection-bound), after a fixed rotation any shortest move starts at $I$ and ends at the diagonal with entries $\exp(i a_j)$, $\sum_j a_j=0$. Along the move take $g(t)$ given by congruence with half phases. Its generator is $iL$ with $L$ real symmetric, $Le=(a_1,a_2,a_3)/\sqrt3$ on the diagonal, $e^TLe=0$. Write $v=g(t)y$. The transport equation becomes
$$
 \dot y=-\tfrac i2 (L-CLC)y
        =-i\big((Le)e^T+e(Le)^T\big)y .
$$
It rotates the scalar into just one trace-free direction. The overlap of the transported invariant vector with the final invariant vector is $\cos(d/\sqrt3)$, where $d^2=\sum_j a_j^2$.

A minimizing choice has $\max a_j-\min a_j\le2\pi$, since transferring $2\pi$ between extremes would otherwise shorten the path. Thus $|a_j|\le4\pi/3$. The function $x\mapsto\cos\sqrt x$ is convex for $0\le x\le(4\pi/3)^2$. Its second derivative has the sign of $\sin u-u\cos u$ at $u=\sqrt x$, which increases up to $\pi$ and stays positive up to $4\pi/3$. Therefore
$$
 \cos(d/\sqrt3)\le\tfrac13\sum_j\cos a_j
                  =\tfrac13\operatorname{Re}\langle I,gI\rangle .
$$
The average of the right side is zero since the 27 has no invariant vector. The singlet eigenvalue is nonpositive.

The squared Hilbert–Schmidt norm of this one-block kernel is 27, by integrating the squared norm of the unitary matrix over both probability variables. Every nonzero eigenvalue off the singlet occurs at least 54 times. To see this, the [fundamental representations of $E_6$, Borot and Brini, Fig. 6](https://www.intlpress.com/site/pub/files/_fulltext/journals/atmp/2018/0022/0002/ATMP-2018-0022-0002-a002.pdf#page=38) have dimensions $27,351,2925,351,27,78$. By monotonicity of the Weyl dimension formula, only the conjugate pair of 27s can occur below 54 among nontrivial irreducibles. For weights built from the two end nodes it suffices to check their doubles and sum, of dimensions $351,351,650$. The antilinear involution pairs the two 27s in each real-eigenvalue space. Hence $54\lambda^2\le27$ for every positive eigenvalue. Compactness proves the assertion. $\square$

**Counterexample 42.7.** With the other allowed choice $C=1$, the equation for $y$ becomes $\dot y=0$. Thus $u$ is parallel along every geodesic and has zero rotor cost. For $\omega=\exp(2\pi i/3)$ it obeys $u(\omega X)=\omega u(X)$. The upper amplitude $M(X)u(X)=\overline{u(X)}$ has the opposite character. The whole positive graph vector has zero average under the three rotor rotations in the fixed ambient frame. The static excitation energy is still positive. This example tests a kinetic inequality alone.

## A volume-independent hopping interval

**Proposition 42.8.** On any finite set of such sites add a rotor-independent Hermitian Bogoliubov hopping $B$ respecting the particle-hole convention. Suppose its matrix of site-block operator norms has every row and column sum at most $\eta\le1/100$ in on-site pairing units. With the opposite phases of Proposition 42.6,
$$
 \rho\sum_c(1-K_c)\ \ge\ 0.15\rho\,1
$$
on the one-excitation space. In particular it controls the part outside the centre average of Proposition 42.5 in the fixed ambient frame. The estimate allows complex hopping matrices and fixed gauge links satisfying the same bound.

**Proof.** At zero hopping a site component of a doubled amplitude sees the kernel of Proposition 42.6 at that site and ordinary scalar averaging at all others. This gives the bound $\rho(1-1/\sqrt2)$ on the full doubled space. We compare the transported kernels before restricting to an excitation band. The gap of $A=A_0+B$ about zero is at least $1-\eta$ by spectral stability.

For the comparison use nonnegative matrices dominating each site-block norm, uniformly over configurations and move times. Products are dominated by products of majorants. For a family indexed by the moving site $c$, we bound the row and column sums of the **sum of the majorants**. This retains locality of the derivative. We write the resulting bounds as costs. The on-site matrix has majorant the identity. The move derivative of $A_0$ is supported at $(c,c)$ with norm bounded by $D=2\pi$ by Proposition 42.3 and the length bound above. The whole derivative family thus costs $D$.

Set $F=A^2-1$, $b=1-2\eta-\eta^2$. Then $F$ costs at most $1-b$ and the family $\dot F=\dot A_0 B+B\dot A_0$ costs at most $2D\eta$. In
$$
 S=A(1+F)^{-1/2}
$$
use the absolutely convergent binomial series. Summing absolute coefficients gives $b^{-1/2}$ and differentiating the majorant series gives $b^{-3/2}/2$. Consequently $S-A_0$ and the family $\dot S-\dot A_0$ have respective costs
$$
 u=(1+\eta)b^{-1/2}-1,\qquad
 v=D\big(b^{-1/2}-1+(1+\eta)\eta b^{-3/2}\big).
$$
The family of generator differences $[\dot S,S]/4-[\dot A_0,A_0]/4$ costs at most $w=(v(1+u)+Du)/2$.

Pass to the interaction picture with the block-diagonal on-site transports. Multiplication by these unitaries leaves each block norm unchanged. For generator-difference majorants $G_c$, the sum of the $j$th time-ordered contributions is dominated entrywise by
$$
 \frac1{j!}\sum_c G_c^j \ \le\ \frac1{j!}\left(\sum_cG_c\right)^j .
$$
Thus the transport differences together cost at most $\exp(w)-1$. Each reset integrates one probability variable. For each pair of site components, scalar averaging of the input norm is an $L^2$ contraction. The row and column sum bound therefore controls the operator norm of the **sum** of reset differences by the same number. There is no factor counting sites. At $\eta=1/100$, $w<0.130$ and $\exp(w)-1<0.139$. Subtracting from $1-1/\sqrt2$ proves the assertion. $\square$

## Physical scope

A flat assignment $\Lambda$ to the positive band gives a normalized one-excitation correlation bounded by $\exp[-t(\Lambda+0.15\rho)]$ in these units. The new estimate is the rotor contribution in a moving vacuum. Its proof already uses a static band gap along all moves. The model has a rotor at each site and a weak hopping bound. The coarse interpolation, the strength of the Wilson hopping in (S145), the discarded light block and dynamical gauge links in (S147) lie outside this comparison. The next step is to bound the sum of move-generator differences for a rotor controlling several sites, with the path prescription in the interpolated model. No mass in the ten-dimensional construction has been derived.

**Provenance.** OpenAI Codex, 26 December 2026. The transport law and phase prescription are from Craig. The relative phase test, the spectral estimate for the exceptional orbit and the weak hopping comparison are the calculations in this note. GPT-6.2 Sol independently checked the derivations in the scope recorded in the [ledger](../../ledger.pl).
