# Collatz first passage and polylogarithmic descent

A first-passage calculation records when an orbit first falls to a threshold and which value it lands on. Start from \(13\). Both Collatz maps first reach the level \(8\) at \(5\), but they get there in different numbers of steps. Following several such crossings leads to a proof of polylogarithmic descent for almost all starting integers in natural density.

[The theorem](#the-theorem) · [Proof roadmap](#proof-roadmap) · [The exponent](#where-the-exponent-comes-from) · [Exercises](#exercises)

This guide follows manuscript v4.0.2 of [*Polylogarithmic Descent for Almost All Collatz Orbits in Natural Density*](/polylog/paper/). For a shorter introduction and an interactive orbit example, see the [paper overview](/polylog/).

## First passage from 13

The usual Collatz map halves an even integer and sends an odd integer to three times itself plus one. The shortcut map also performs the next halving after each odd step.

\[
T(n)=\begin{cases}n/2,&n\text{ even},\\ (3n+1)/2,&n\text{ odd},\end{cases}
\qquad
\operatorname{Col}(n)=\begin{cases}n/2,&n\text{ even},\\3n+1,&n\text{ odd}.\end{cases}
\]

If the first \(k\) shortcut steps contain \(s_k\) odd updates, the corresponding raw time is \(\ell=k+s_k\). Thus

\[
T^k(n)=\operatorname{Col}^{\ell}(n).
\]

For a level \(Y>1\), define

\[
\tau_Y(n)=\min\{h\ge0:T^h(n)\le Y\},
\]

when the set is nonempty. The first passage is the first time the orbit reaches or falls below \(Y\). If the source begins above \(Y\), the first crossing is an even halving, because an odd shortcut step increases a positive state. Hence its landing \(y\) obeys

\[
Y/2<y\le Y.
\]

### Example 1. Track two clocks from 13

<figure>
  <a href="/assets/polylog-guide/worked-first-passage.png"><img src="/assets/polylog-guide/worked-first-passage.png" width="1700" height="1190" alt="Two plots start at 13. At thresholds 8, 4 and 2, the shortcut map lands at 5, 4 and 2 at steps 3, 5 and 6. The raw map reaches the same landings at steps 4, 7 and 8."></a>
  <figcaption>Figure 1. The open rings mark the first passage at each threshold. Select the image for a larger view.</figcaption>
</figure>

The shortcut orbit segment is

\[
13,20,10,5,8,4,2.
\]

The corresponding raw segment is

\[
13,40,20,10,5,16,8,4,2.
\]

| Threshold \(Y\) | Shortcut first passage | Odd updates through it | Raw first passage | Common landing |
|---:|---:|---:|---:|---:|
| 8 | 3 | 1 | 4 | 5 |
| 4 | 5 | 2 | 7 | 4 |
| 2 | 6 | 2 | 8 | 2 |

From landing 5, the local first passage to 4 is \(5\to8\to4\), costing two shortcut steps. Therefore

\[
\tau_4(13)=\tau_8(13)+\tau_4(5)=3+2=5.
\]

Why is this exact? Before the first passage to 8, every state exceeds 8 and therefore exceeds 4. The local passage from 5 then supplies the earliest possible crossing of 4 by the original orbit.

[Lemma 5.1](/polylog/paper/#lem-nested-passage) applies the same identity along the decreasing threshold chain. The raw clock records extra steps, but each extra step is an increase, so it leaves the first downward landing unchanged.

## The theorem

Write \(\log\) for the natural logarithm. Write \(H_2\) for binary entropy. The constants are

\[
p_*=\frac{\log2}{\log3}\approx0.630930,
\quad H_2(p)=-p\log_2p-(1-p)\log_2(1-p),
\]
\[
\kappa_*=1-H_2(p_*)\approx0.0500445,
\qquad A_{\rm FP}=\frac1{2\kappa_*}\approx9.991113,
\]
\[
c_*=\frac2{\log(4/3)}\approx6.952119.
\]

[Theorem 1.1](/polylog/paper/#thm-main-descent) says that for any prescribed positive functions \(U(n),R(n)\to\infty\), there is a set \(S\) of natural density one such that all sufficiently large \(n\in S\) have a common landing

\[
T^k(n)=\operatorname{Col}^{\ell}(n)
 <(\log n)^{A_{\rm FP}}U(n).
\]

At that same landing,

\[
k=c_*\log n+O_{U,R}\!\left(\sqrt{\log n\,\log\log n}\right),
\]
\[
\ell=\frac32c_*\log n+O_{U,R}\!\left(\sqrt{\log n\,\log\log n}\right).
\]

Every shortcut state through time \(k\), and every raw state through time \(\ell\), is at most \(nR(n)\). The leading raw coefficient is about \(10.428178\).

For example, one may prescribe \(U(n)=\log\log n\) and \(R(n)=\log\log\log n\), after defining positive values on a finite initial segment. The density-one set and the implicit error constant may depend on these functions. No monotonicity is required.

Natural density one means that the fraction of starts in \(S\) among \(1,\ldots,X\) tends to one as \(X\to\infty\). First choose \(U\) and \(R\), then the proof supplies \(S\) and the time-error bound for those choices. The result leaves open the fixed target \(C(\log n)^{A_{\rm FP}}\) and the pointwise Collatz conjecture. The number \(A_{\rm FP}\) comes from balancing the estimates in this proof.

## Proof roadmap

<figure>
  <a href="/assets/polylog-guide/theory-flow.png"><img src="/assets/polylog-guide/theory-flow.png" width="1530" height="1632" loading="lazy" alt="Seven steps from exact parity coding to density-one descent, via prefix bounds, reverse counting, cumulative times, timeouts and the shell error estimate."></a>
  <figcaption>Figure 2. The high-rank and low-rank estimates combine in Proposition 6.4. Applying it to Theorem 1.1 uses \(L_M\asymp\log M\) and takes \(R_M\to\infty\) to control the height term.</figcaption>
</figure>

A parity word controls one finite block. Iterating the argument requires knowing how many original starts reach a bad checkpoint. The proof tracks original sources throughout the threshold chain.

## Count finite parity words

For a source \(n\), let

\[
p_i(n)=\mathbf1_{\{T^i(n)\text{ odd}\}},
\qquad s_j(n)=\sum_{i<j}p_i(n).
\]

The [parity-vector bijection](/polylog/paper/#prop-parity-code) says that the first \(M\) parity bits are in bijection with residues modulo \(2^M\). Consequently the complete dyadic shell

\[
I_M=[2^M,2^{M+1})\cap\mathbb N
\]

contains every \(M\)-bit parity word exactly once.

### Example 2. All three-bit words in one shell

For \(I_3=\{8,\ldots,15\}\), the first three parity bits are:

| Source | Parity word, in time order | State after three shortcut steps |
|---:|:---:|---:|
| 8 | 000 | 1 |
| 9 | 101 | 11 |
| 10 | 010 | 4 |
| 11 | 110 | 13 |
| 12 | 001 | 5 |
| 13 | 100 | 5 |
| 14 | 011 | 17 |
| 15 | 111 | 53 |

All eight words occur once, although the ending values are far from uniform. Two sources already share the ending value 5.

Uniform source counting on \(I_M\) therefore gives fair independent bits for the first \(M\) positions. The length restriction matters because the leading shortcut time \(c_*M\log 2\) is about \(4.82M\). Also, subsequent landing values can have unequal weights even when the original source is uniform.

### The drift calculation

Ignoring additive corrections temporarily, each step multiplies by \(1/2\) or \(3/2\). The fair average **logarithmic** multiplier is

\[
\frac12\log\frac12+\frac12\log\frac32
=-\frac12\log\frac43=-d,
\qquad d=c_*^{-1}>0.
\]

This predicts \(\log T^j(n)\approx\log n-dj\), and a descent time about \(c_*\log n\) to a much smaller scale.

The ordinary average multiplier is 1. This gives the finite maximum bound used to control relative height, while the negative average log multiplier sets the leading descent time.

## Keep the affine correction

[Proposition 2.3](/polylog/paper/#prop-affine-iterate) accounts for every additive \(+1\) in the odd steps

\[
T^k(n)=\frac{3^{s_k}}{2^k}n+
\sum_{i=0}^{k-1}\frac{p_i\,3^{s_k-s_{i+1}}}{2^{k-i}}.
\]

The first term is the multiplicative part, and the sum is a nonnegative correction. To bound the correction, control the deviation of the odd count at every prefix.

\[
H_M=\max_{0\le j\le M}|s_j-j/2|.
\]

A small \(H_M\) bounds the factors throughout the correction sum and gives an orbit envelope.

For a suitable tolerance \(\eta\), the paper obtains the controlled set \(W_\eta\), whose members satisfy

\[
\rho^j n^{1-\eta}\le T^j(n)\le\rho^j n^{1+\eta},
\quad 0\le j\le\lfloor\log_2n\rfloor,
\qquad \rho=\frac{\sqrt3}{2}<1.
\]

Finite-word maximal-deviation bounds make the complement sparse. The prefix certificate gives a sufficient condition for the envelope.

### Check the correction at 13

For \(n=13\), the first three shortcut steps have parity word 100:

\[
13\longmapsto20\longmapsto10\longmapsto5.
\]

Thus \(s_3=1\), and the exact formula reads

\[
T^3(13)=\frac38\,13+\frac18=5.
\]

## Follow the original source mass

Suppose only a small fraction of a landing band is bad. That alone does not say that few original sources land there. A deterministic map may send many sources to the same point.

### Example 3. Count the 16 original sources

Take one unit of mass for each original source \(16\le n<32\) and follow its first passage through each threshold.

| Landing at threshold 8 | Original-source multiplicity | Next landing at threshold 4 | Additional shortcut steps |
|---:|---:|---:|---:|
| 5 | 11 | 4 | 2 |
| 6 | 1 | 3 | 1 |
| 7 | 2 | 4 | 9 |
| 8 | 2 | 4 | 1 |

<figure>
  <a href="/assets/polylog-guide/source-transport.png"><img src="/assets/polylog-guide/source-transport.png" width="1700" height="952" loading="lazy" alt="At threshold 8 the landings 5, 6, 7 and 8 have 11, 1, 2 and 2 starts. Landings 5, 7 and 8 continue to 4 for 15 starts in total. Landing 6 continues to 3 for one start."></a>
  <figcaption>Figure 3. Edge widths grow with original-source counts. Out of 16 starts, 15 arrive at 4 and one arrives at 3.</figcaption>
</figure>

The probability that two independently sampled starts have the same landing at threshold 8 is

\[
\sum_a p(a)^2=\frac{11^2+1^2+2^2+2^2}{16^2}=\frac{130}{256}.
\]

After transport it is \(226/256\). The marginal entropy drops from about 1.371641 to 0.337290 bits, even though both destination integers are occupied.

Given the first landing, the second is deterministic, so its conditional entropy is zero. If 4 were a bad landing, its one-element set would capture \(15/16\) of the original sources. The proof needs a bound on the number of original sources reaching any specified bad set.

## Reverse a crossing and count its sources

Let \(x_j=T^j(n)\), and suppose \(x_h=y\) is the first passage to \(Y\). Reversing each odd update gives

\[
x_j=\frac23x_{j+1}\left(1-\frac1{2x_{j+1}}\right).
\]

Multiplying all reversed updates gives the identity in [Lemma 4.1](/polylog/paper/#lem-first-passage).

\[
n=\frac{2^hy}{3^s}
\prod_{\substack{0\le j<h\\x_j\text{ odd}}}
\left(1-\frac1{2x_{j+1}}\right).
\]

Define the scaled reverse loss

\[
E_Y(n)=Y\sum_{\substack{0\le j<h\\x_j\text{ odd}}}\frac1{2x_{j+1}}.
\]

Since a product of factors \(1-u_j\) is at least \(1-\sum u_j\), a bound \(E_Y\le D\) controls how far the reverse product lies below 1.

### Example 4. Reverse the passage from 13

For \(13\to20\to10\to5\), with \(Y=8\), there is one odd update:

\[
13=\frac{2^3\cdot5}{3}
\left(1-\frac1{2\cdot20}\right)
=\frac{40}{3}\cdot\frac{39}{40}.
\]

The scaled reverse loss is \(E_8=8/40=1/5\).

### The fixed-time, fixed-landing estimate

[Lemma 4.2](/polylog/paper/#lem-loss-filtered-fibers) says that if \(D/Y\le1/3\), then, for fixed \(h,y\), the number of sources in \(I_M\) with that first passage and reverse loss at most \(D\) is at most

\[
1+3D\frac{2^M}{Y}.
\]

Here is the mechanism:

1. Changing the odd count by one changes the main reverse factor \(2^hy/3^s\) by a factor of 3.
2. The product lies between \(1-D/Y\) and 1. Under the stated smallness condition, two different odd counts would force two sources to differ by a factor at least 2, impossible within one half-open shell.
3. With the odd count fixed, the possible sources lie in a short real interval. Counting its integer points gives the bound.

For a set of possible positive times \(\mathcal H\) and any bad landing set \(B\subset(Y/2,Y]\), summing gives

\[
\#\{\text{original sources hitting }B\text{ at a time in }\mathcal H,
\ E_Y\le D\}
\le |\mathcal H|\left(1+3D\frac{2^M}{Y}\right)|B|.
\]

Restricting the original sources further can only decrease the count.

### Why repeated passages do not repeatedly pay the original rank

Loss from an earlier block at threshold \(Y'\) is rescaled by \(Y/Y'\) when measured at the final lower threshold \(Y\). On a decreasing dyadic chain these weights decay geometrically. Lemma 5.2 bounds total reverse loss at final threshold rank \(q\) by \(O(q+1)\), under its block-duration and rank-ratio hypotheses.

At terminal rank \(L\), the reverse-loss factor is of order \(L\).

## Compress high-rank times and count low-rank timeouts

### Large ranks. Count cumulative times

If one sums over every time in an \(O(M)\) horizon, transport pays \(O(M)\). The paper reduces this to

\[
|\mathcal H_{M,q}|=O\!\left(\sqrt{M\log M}\right)
\]

at each threshold.

At a high parent rank \(m\), use a shrinking tolerance

\[
\eta_{M,m}=\min\left\{\tau,D_{\rm hi}\sqrt{\frac{\log(M+2)}m}\right\}.
\]

A block from parent rank \(m\) to threshold rank \(q\) has duration near

\[
\frac{m-q}{g},\qquad g=1-\frac{\log_2 3}{2},
\]

with error \(O(\sqrt{m\log M})\).

For a continuing nonendpoint landing, the next parent rank is exactly \(q-1\). Therefore the central durations telescope, up to a controlled unit cost per block. Parent ranks decay geometrically, so

\[
\sqrt{m_0}+\sqrt{m_1}+\cdots=O(\sqrt M).
\]

All cumulative times to a fixed final threshold lie in one interval of width \(O(\sqrt{M\log M})\). A single time interval covers all the eligible checkpoint histories.

A landing exactly at \(2^q\) has rank \(q\). The stopped chain handles powers of two with an even-halving tail.

### Small ranks. Turn a timeout into a word bound

The high stage stops near a switch rank \(S_M=O(\log M)\). Below it, the proof changes its success test: reach the next threshold within at most the parent rank \(m\) steps, or declare a timeout.

The low threshold is \(2^{q_L(m)}\), with

\[
q_L(m)=\left\lfloor\left(1-\frac{K_0}{2L}\right)m\right\rfloor.
\]

When \(L\le m\le CL\), this is only a bounded rank drop. A timeout means **every prefix** remained above this next threshold.

Set

\[
Z_j=s_j\log3-j\log2.
\]

The exact forward recurrence is

\[
T^j(x)=xe^{Z_j}
\prod_{\substack{i<j\\T^i(x)\text{ odd}}}
\left(1+\frac1{3T^i(x)}\right).
\]

On a timeout, the states in the correction factors all remain above the threshold. The product's logarithm is therefore small. The orbit condition forces

\[
Z_j>-B\quad\text{for all }0\le j\le m,
\]

where \(B\) is fixed once the rank-ratio parameters are fixed. This survival event constrains the first \(m\) parity bits of a possible timeout target. The proof bounds the density of those targets on their shell, then uses reverse transport to count original sources.

## The finite survival estimate

[Lemma A.3](/polylog/paper/#lem-fair-word-barrier) proves

\[
2^{-m}\#\{\text{words}:Z_j>-B\text{ for all }j\le m\}
\le C_Bm^{-3/2}2^{-\kappa_*m}.
\]



### The exponential part: tilt to zero drift

Under fair word weights, \(Z\) has negative mean increment. Give an odd letter weight \(p_*\) instead. Then

\[
p_*\log3-\log2=0.
\]

Writing \(\mathbb P_*\) for this finite product weighting, the exact likelihood ratio for an individual word is

\[
\frac{2^{-m}}{p_*^{s_m}(1-p_*)^{m-s_m}}
=2^{-\kappa_*m}e^{-\lambda Z_m},
\qquad
\lambda=\frac{\log(p_*/(1-p_*))}{\log3}>0.
\]

This explains the entropy cost \(2^{-\kappa_*m}\).

### The polynomial part: three blocks, used with the right conditioning

Split the word into lengths roughly \(m/4,m/2,m/4\), and partition the final value into unit-width bins.

| Piece | Necessary restriction | Cost under the tilted weights |
|:---|:---|:---|
| First quarter | Forward survival above a fixed barrier | \(O(m^{-1/2})\) |
| Last quarter, reversed with sign changed | Backward survival, with terminal-bin-dependent barrier | \(O(m^{-1/2})\), with an explicit bin factor |
| Middle half, conditional on both outer blocks | Its sum lies in a prescribed unit interval | \(O(m^{-1/2})\) |

The first and last restrictions concern disjoint letters. **After fixing both outer blocks**, the middle restriction is bounded by a uniform binomial atom estimate. Multiplication therefore gives \(m^{-3/2}\), with a polynomial dependence on the terminal-bin index. The likelihood weight decays exponentially in that index, so the sum over bins converges.

## Where the exponent comes from

<figure>
  <a href="/assets/polylog-guide/entropy-budget.png"><img src="/assets/polylog-guide/entropy-budget.png" width="2040" height="918" loading="lazy" alt="Binary entropy at the zero-drift tilt gives the cost kappa star about 0.050044. The margin kappa star times A minus one half crosses zero at A about 9.991113."></a>
  <figcaption>Figure 4. The entropy deficit gives the exponential saving in the left panel. In the right panel the leading error decays when the margin is positive.</figcaption>
</figure>

At a low threshold rank of order \(L\), the three principal factors are

\[
\underbrace{\sqrt{M\log M}}_{\text{possible cumulative times}}
\;\underbrace{L}_{\text{reverse transport loss}}
\;\underbrace{L^{-3/2}2^{-\kappa_*L}}_{\text{timeout target density}}.
\]

Summing the geometrically decaying threshold tail retains the order

\[
\sqrt{\frac{M\log M}{L}}\,2^{-\kappa_*L}.
\]

More precisely, [Proposition 6.4](/polylog/paper/#prop-rank-buffer) gives the following bound for fixed positive \(N\), terminal ranks \(L_M\asymp\log M\) with fixed comparison constants, and height multipliers \(R_M\ge4\).

\[
\frac{\#\mathrm{Fail}_M}{2^M}
\ll
\sqrt{\frac{(M+2)\log(M+2)}{L_M+1}}
\,2^{-\kappa_*L_M}
+(M+2)^{-N}+R_M^{-1}.
\tag{★}
\]

The second term pays for high-rank failures. The third pays for the relative-height allowance.

### Fixed exponents

Set \(L=A\log_2M+O(1)\), so \(2^L\) is of order \(M^A\), hence of order \((\log n)^A\). Since \(L\asymp\log M\), the logarithmic factors in the leading term cancel in order:

\[
\sqrt{\frac{M\log M}{L}}\,2^{-\kappa_*L}
\asymp M^{1/2-\kappa_*A}.
\]

Decay requires \(\kappa_*A>1/2\). Therefore

\[
A>A_{\rm FP}=\frac1{2\kappa_*}.
\]

For illustration, the balanced exceptional exponent \(q=\kappa_*A-1/2\) is about 0.0004447 at \(A=10\), but about 0.100534 at \(A=12\). A target only slightly above the critical exponent can therefore have a very slowly decaying guaranteed exceptional proportion.

[Corollary 1.2](/polylog/paper/#cor-main-exceptional-rate) gives an exceptional count \(O_A(X/(\log X)^q)\) with the two-orbit ceiling \(n(\log n)^q\).

### The critical exponent needs a divergent extra multiplier

At

\[
L=A_{\rm FP}\log_2M+O(1),
\]

the displayed leading bound is of order one. This estimate gives no vanishing error at a fixed critical multiplier.

If instead

\[
L=A_{\rm FP}\log_2M+\log_2w_M+O(1),
\qquad w_M\to\infty,
\]

the leading term acquires a factor \(w_M^{-\kappa_*}\to0\).

For nonmonotone prescribed functions, the proof uses shell minima

\[
u_M=\min_{n\in I_M}U(n),\qquad r_M=\min_{n\in I_M}R(n),
\]

then clips them to convenient divergent slow scales. Both minima still tend to infinity. This supplies pointwise target and height comparisons throughout each shell without assuming monotonicity. Using \(L_M=\lfloor A_{\rm FP}\log_2(M\log 2)+\log_2w_M\rfloor\), with \(w_M=\min\{u_M,\log(M+2)\}\), ensures \(2^{L_M}\le(\log n)^{A_{\rm FP}}U(n)\) throughout the shell. The constructed landing is strictly below \(2^{L_M}\).

### Why the height term has order \(R_M^{-1}\)

For finite fair words, the multiplicative prefixes

\[
F_j=\frac{3^{s_j}}{2^j}
\]

have mean-one multiplier updates. Stopping the finite word tree at its first crossing gives

\[
\mathbb P\{\max_{j\le M}F_j>u\}\le u^{-1}.
\]

Together with the controlled affine correction and the later block envelopes, this gives the common shortcut/raw height ceiling. The height obstruction in [Proposition 7.1](/polylog/paper/#cor-joint-rate-sharpness) gives a matching order of exceptions for the joint conclusion with a height ceiling.

### Recover the two clocks

The center of the high-rank times telescopes, with error \(O(\sqrt{M\log M})\). The remaining low-rank steps cost \(O((\log M)^2)\), which fits inside that error. The reverse product controls the total correction at the final threshold and gives \(s_k=k/2+O(\sqrt{M\log M})\). Thus \(\ell=k+s_k\) yields the factor \(3/2\) in the leading raw time.

## From shells to natural density

Suppose the failure fraction in shell \(I_M\) is \(e_M\to0\). For any \(\varepsilon>0\), all sufficiently late shells have failure count at most \(\varepsilon2^M\).

If \(2^J\le X<2^{J+1}\), the finitely many earlier shells contribute \(o(X)\). The late shells, including the partial top shell bounded by its full-shell count, contribute at most

\[
\varepsilon\sum_{M\le J}2^M\le2\varepsilon X.
\]

Thus the failure ratio is at most \(2\varepsilon+o(1)\), and tends to zero. This is the elementary shell-summation bridge in Lemma 2.1. The limit concerns a set of starts and leaves room for infinitely many exceptions.

## Exercises

**1. Verify the parity bijection at depth 3.** Starting from each source in \(I_3\), reproduce the table. Explain why it implies uniformity for the first two bits too.

*Check:* each two-bit prefix occurs twice.

**2. Reverse a first passage.** For \(13\to20\to10\to5\), compute \(E_8\), the reverse product and the reconstructed source.

*Check:* \(E_8=1/5\), product \(39/40\), source 13.

**3. Separate kernel and marginal entropy.** Use the 16-source table to compute the destination law, collision concentration and conditional landing entropy.

*Check:* destination masses \((1,15)/16\), collision \(226/256\), conditional entropy zero. Explain how knowing the previous landing determines the destination.

**4. Change the time-support budget.** Suppose all other estimates stayed uniform, but the effective time factor were \(F(M)=M^{\theta+o(1)}\). What leading polylogarithmic threshold would the same scalar calculation predict?

*Check:* \(A>\theta/\kappa_*\). The calculation assumes the other estimates remain uniform. Removing only a logarithmic loss could help the pure critical endpoint without lowering the leading exponent.

**5. Explain the three-block conditioning.** Identify which events use disjoint letters and what is held fixed before applying the binomial atom bound.

*Check:* multiply the two outer-block survival bounds, then condition on those outer blocks before bounding the middle sum. The conditioning accounts for the dependence between full survival and the terminal event.

## Paper and Lean 4 formalization

Read the [paper in full](/polylog/paper/) or see the [published preprint on Hexagon](https://hexagonmath.org/2610.00299v1). The [versioned Zenodo manuscript](https://doi.org/10.5281/zenodo.23132901) is v4.0.2.

[Section 8](/polylog/paper/#lean-formalization) describes the Lean 4 formalization. [Palomar v4](https://palomar-registry.org/entry?id=PALOMAR-2026-08-26-000005&version=4) registers four selected declarations, including the common landing, time estimates and height bounds for arbitrary divergent multipliers. Its fixed-exponent result uses a constant in the target and a dyadic-rank normalization in the height bound. The [declaration map](/code/) links the exact statements and the pinned source.
