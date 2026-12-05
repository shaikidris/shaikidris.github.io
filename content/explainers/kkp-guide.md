# A graduate guide to *Three Conjectures on the First Two Graph Eigenvalues*

## Start with four edges

Attach a pendant edge to a triangle. Every triangle edge belongs to a clique of size three. The pendant edge belongs only to a clique of size two. The edge-by-edge bound gives \(3(4/3)+1=5\), whereas the global clique bound gives \(16/3\).

<figure>
  <img src="/assets/kkp-guide/worked-graphs.png" width="1600" height="500" alt="A triangle with a pendant edge, the seven-edge join of a two-vertex clique and a three-vertex independent set, and a five-leaf star.">
  <figcaption><strong>Figure 1.</strong> The triangle shows how local clique sizes improve the bound. The split join has a two-cell quotient. The star shows why we order eigenvalues before squaring.</figcaption>
</figure>

The guide follows [Hexagon v1 of *Three Conjectures on the First Two Graph Eigenvalues*](https://hexagonmath.org/2610.00305v1). It develops the examples and proof ideas for Theorems 1.1–1.3. The three Palomar records below identify the individual results and checked Lean declarations.

**Prerequisites:** adjacency matrices, the spectral theorem, eigenvalue interlacing, Cauchy–Schwarz, graph coloring, and basic positive-semidefinite matrix theory. The removal-lemma and complete-positivity inputs are explained at the level needed to follow their roles.

The central message has three parts:

1. A two-eigenvalue inequality can use an **edge-by-edge clique budget**, not just the largest clique anywhere in the graph.
2. Forbidding a color-critical graph does **not** generally make the corresponding exact edge-only bound valid, even on large connected graphs.
3. The asymptotic edge-only bound survives and admits a sharp **maximum-degree correction**, but a nonzero remainder is essential.

---

## 1. Which two eigenvalues?

For a finite simple graph on at least two vertices with adjacency matrix \(A\), order the eigenvalues algebraically:

\[
\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_n.
\]

The statistic is

\[
S(G)=\lambda_1^2+\lambda_2^2.
\]

It is **not** the sum of the two largest squared eigenvalues after reordering by magnitude. This distinction is crucial in bipartite graphs.

For example, the star \(K_{1,t}\), with \(t\ge2\), has spectrum

\[
\sqrt t,\quad 0^{(t-1)},\quad-\sqrt t.
\]

Thus \(S=t\), not \(2t\). Here and below, a superscript in parentheses denotes multiplicity.

The identity \(\operatorname{tr}(A^2)=2m\) counts all squared eigenvalues. The paper asks how much of that total can sit in the first two algebraic positions, where \(m=e(G)\).

### Why noncompleteness appears

If two vertices are nonadjacent, their principal adjacency submatrix is the zero matrix of order two. Interlacing gives \(\lambda_2\ge0\). Hence a noncomplete graph has no negative second eigenvalue to worry about.

For intermediate matrix arguments the paper uses

\[
F_2(A)=(\lambda_1^+)^2+(\lambda_2^+)^2,
\qquad x^+=\max(x,0),
\]

with zero padding. Thus \(F_2(A_G)=S(G)\) on noncomplete graphs. This distinction cannot be dropped: on \(K_n\), \(S=(n-1)^2+1\), whereas \(F_2=(n-1)^2\).

## 2. Theorem 1.1: give each edge its own budget

For an edge \(e\), let \(c(e)\) be the largest order of a clique containing that edge. The theorem states that every noncomplete graph on at least two vertices satisfies

\[
\boxed{S(G)\le L(G):=2\sum_{e\in E(G)}\left(1-\frac1{c(e)}\right).}
\]

A triangle-free edge contributes \(1\); an edge with \(c(e)=3\) contributes \(4/3\); an edge with \(c(e)=4\) contributes \(3/2\).

Because \(c(e)\le\omega(G)\),

\[
L(G)\le2m\left(1-\frac1{\omega(G)}\right).
\]

The local theorem therefore implies the global clique-number bound and may be strictly stronger.

### Worked example: a triangle with one pendant vertex

The three triangle edges have \(c(e)=3\); the pendant edge has \(c(e)=2\). Consequently,

\[
m=4,\qquad L=3\cdot\frac43+1=5.
\]

The global clique-number budget is \(2\cdot4(1-1/3)=16/3\). Numerically the two largest eigenvalues are approximately \(2.170086\) and \(0.311108\), giving

\[
S\approx4.806063<5<16/3.
\]

This is what localization gains: the pendant edge is not charged as if it belonged to a triangle merely because a triangle exists elsewhere.

### Why two eigenvalues require a matrix lift

The scalar starting point is a weighted Motzkin–Straus inequality. Define

\[
W_{ij}=\frac{c(ij)}{c(ij)-1}\quad\text{on edges},
\qquad W_{ij}=0\quad\text{otherwise}.
\]

For every nonnegative vector \(y\),

\[
y^TWy\le\left(\sum_i y_i\right)^2.
\]

A useful proof normalizes \(\sum_i y_i=1\) and chooses a maximizing vector of minimum support. If two support vertices are nonadjacent, moving their combined mass to one endpoint preserves or improves the objective, contradicting minimality. The support must therefore be a clique, where the inequality follows from Cauchy–Schwarz.

For two eigenvalues, choose orthonormal eigenvectors and form the positive spectral lift

\[
X=\sum_{\ell\in I}\lambda_\ell u_\ell u_\ell^T,
\]

where \(I\) selects up to the two largest positive eigenvalues. Then

\[
\langle A,X\rangle=\|X\|_F^2=F_2(A).
\]

The Gram vector at vertex \(i\) is

\[
z_i=(\sqrt{\lambda_1}u_1(i),\sqrt{\lambda_2}u_2(i)),
\]

omitting a missing positive eigenvalue. A nonnegative Perron vector makes every first coordinate nonnegative, so all these vectors lie in a common closed half-plane.

The imported half-plane theorem transforms this Gram matrix into a **completely positive** matrix \(M(X)\): a sum of matrices \(pp^T\) with \(p\ge0\). Its off-diagonal entries are \((X_{ij})_+^2\), and its total entry sum equals \(\|X\|_F^2\). The scalar inequality can therefore be applied term by term to its decomposition, giving

\[
T:=\sum_{i,j}W_{ij}(X_{ij})_+^2\le\|X\|_F^2=S.
\]

Finally, weighted Cauchy–Schwarz gives

\[
S\le\sum_{i,j}A_{ij}(X_{ij})_+
\le\left(\sum_{i,j:A_{ij}=1}\frac1{W_{ij}}\right)^{1/2}T^{1/2}.
\]

The first factor squared is precisely \(L(G)\), because this sum counts both orientations of every edge. Thus \(S^2\le LS\), proving \(S\le L\) when \(S>0\); the zero case is immediate.

**Proof idea in one sentence:** turn the two selected eigenvectors into a planar Gram object, convert that object into nonnegative scalar pieces, and apply the local clique inequality to those pieces.

## 3. A join example: compute the whole spectrum from two cells

Let

\[
G=K_a\vee I_b,\qquad a\ge1,\ b\ge2,
\]

where a join adds every edge between the two constituent graphs. Partition the vertices into the clique and independent set. A vector constant on each cell is mapped to another such vector, so the restriction is represented by the equitable quotient

\[
Q=\begin{pmatrix}a-1&b\\a&0\end{pmatrix}.
\]

Although \(Q\) need not be symmetric, it is similar to the symmetric matrix with diagonal entries \(a-1,0\) and off-diagonal entries \(\sqrt{ab}\). Its eigenvalues are

\[
\mu_\pm=\frac{a-1\pm\sqrt{(a-1)^2+4ab}}2.
\]

Vectors supported on the clique with coordinate sum zero have eigenvalue \(-1\). Vectors supported on the independent set with coordinate sum zero have eigenvalue \(0\). Therefore the full spectrum is

\[
\mu_+,\quad\mu_-,\quad(-1)^{(a-1)},\quad0^{(b-1)}.
\]

Since \(b\ge2\), the second largest eigenvalue is \(0\), **not** \(\mu_-\). Hence

\[
S=\mu_+^2,\quad m=\binom a2+ab,\quad\Delta=a+b-1.
\]

Every existing edge belongs to a clique of order \(a+1\), and none belongs to a larger one. Thus

\[
L(G)=2m\frac a{a+1}.
\]

For \(a=2,b=3\), the spectrum is \(3,0,0,-1,-2\). Thus

\[
S=9,\qquad m=7,\qquad\Delta=4,\qquad L=28/3.
\]

The graph is 3-colorable, so it is \(F\)-free for every \(F\) with \(\chi(F)=4\). This uses ordinary, not induced, subgraph containment. The no-remainder degree-corrected expression for \(r=3\) is only \(4m/3-\Delta/3=8\). The discrepancy \(9-8=1\) is not a contradiction: Theorem 1.3 includes a remainder and a size threshold.

## 4. Theorem 1.2: why the exact color-critical extension fails

A graph is color-critical if deleting some edge reduces its chromatic number. The disproved proposal would have said that, for fixed color-critical \(F\) with \(\chi(F)=r+1\ge4\), sufficiently large \(F\)-free graphs satisfy

\[
S\le2\left(1-\frac1r\right)m
\]

with no error term.

### First see the obstruction without connectivity

Take

\[
D_s=K_{s,s,s}\mathbin{\dot\cup}K_4,
\qquad F=K_5-e=K_3\vee I_2.
\]

The first component is 3-colorable and the second has too few vertices to contain \(F\). Since \(F\) is connected, the union is \(F\)-free. Also \(\chi(F)=4\), and deleting an edge of its core triangle makes it 3-colorable.

The only positive eigenvalues of \(D_s\) are \(2s\) and \(3\), so

\[
S=4s^2+9,\qquad m=3s^2+6,\qquad S-\frac43m=1.
\]

A bounded extra component contributes a second positive eigenvalue that exceeds the remaining edge budget by exactly one, no matter how large \(s\) becomes.

### Make the graph connected without losing the excess

Join the two components by a single bridge, giving \(G_s\) with \(m=3s^2+7\).

Every edge of \(F\) lies in a triangle, whereas the bridge lies in no triangle. No copy of \(F\) can use that bridge. A connected copy avoiding the bridge would have to lie in one original component, which is impossible. Thus \(G_s\) is connected and \(F\)-free.

One cannot simply reuse the disjoint-union spectrum after adding the bridge. Instead the paper constructs two orthonormal test vectors whose compression matrix is

\[
C_s=\begin{pmatrix}
2s&\sqrt{3/(37s-1)}\\
\sqrt{3/(37s-1)}&(114s-6)/(37s-1)
\end{pmatrix}.
\]

Its eigenvalues are positive for \(s\ge3\). Interlacing bounds each of the first two graph eigenvalues below by the corresponding compression eigenvalue, so

\[
S(G_s)\ge\operatorname{tr}(C_s^2).
\]

Subtracting \(4m/3\) gives the explicit certificate

\[
\boxed{S(G_s)-\frac43m\ge
\frac{656s^2-1366s+62}{3(37s-1)^2}>0\quad(s\ge3).}
\]

At \(s=3\), the lower bound is \(1868/36300\approx0.05146\). The displayed lower bound tends to \(656/4107\approx0.15973\). This is a limit of the **certificate**, not a claim that the actual excess has that limit.

<figure>
  <img src="/assets/kkp-guide/exact-versus-asymptotic.png" width="1563" height="580" loading="lazy" alt="Left, a positive compression lower bound approaches 656/4107. Right, balanced tripartite graphs require a remainder of at least 2s/3 as the edge count grows.">
  <figcaption><strong>Figure 2.</strong> The left panel plots the certified excess above the exact edge-only bound for the bridged graphs. The right panel plots the remainder required by the degree-corrected bound on balanced tripartite graphs.</figcaption>
</figure>

## 5. Theorem 1.3: what the asymptotic theorem really says

Fix \(F\) with \(\chi(F)=r+1\ge3\). Set

\[
\kappa=1-\frac1r,\qquad c=2\kappa-1=\frac{r-2}{r}.
\]

For every \(\varepsilon>0\), there is \(M(F,\varepsilon)\) such that every \(F\)-free graph with \(m\ge M\) satisfies

\[
\boxed{S(G)\le2\kappa m-c\Delta(G)+\varepsilon m.}
\]

The threshold is independent of the number of vertices. Isolated vertices therefore cause no problem. Equivalently, the remainder is uniform \(o_F(m)\).

Two cautions matter:

- This does not say that the error is zero on any arbitrary finite example.
- It does not assert that the error is smaller than \(\Delta\). If \(\Delta=o(m)\), the error may dominate the degree correction.

When \(\Delta\) is a positive fraction of \(m\) and \(r\ge3\), the correction is a genuine leading-order improvement. For \(r=2\), its coefficient is zero.

### Why maximum degree appears: two different edge prices

The proof separates edges into two spectral regimes:

- A sufficiently low-degree residual graph is charged approximately \(2\kappa\) per edge.
- The nearly separated bipartite incidence structure around selected high-degree vertices is charged at most \(1\) per edge.

The difference is exactly \(2\kappa-1=c\).

The key steps are:

**(i) Flat weighted removal.** A probability vector \(p\) is flat when \(\max_i p_i\) is small. For fixed \(F\), an \(F\)-free graph with such weights can be made \(K_{r+1}\)-free at small weighted deletion cost. This is not the false assertion that every \(F\)-free graph is already \(K_{r+1}\)-free. The paper combines weighted sampling, cloning, and the ordinary clique-removal lemma.

**(ii) Flat Gram control.** For a rank-two PSD matrix, take \(p_i=X_{ii}/\operatorname{tr}X\). The inequality \(X_{ij}^2\le X_{ii}X_{jj}\) makes small weighted edge deletion imply small loss in the Gram sum. Apply the clique-free rank-two estimate to what remains.

**(iii) Small maximum degree makes the spectral lift flat.** For the positive spectral lift \(Z\), if \(S>m\), the paper obtains

\[
\frac{\max_v Z_{vv}}{\operatorname{tr}Z}
\le\sqrt{\frac\Delta S}\le\sqrt{\frac\Delta m}.
\]

The case \(S\le m\) already satisfies the required low-degree edge-only bound because \(2\kappa\ge1\).

**(iv) Separate the high-degree part.** Choose a small set \(H\) containing a maximum-degree vertex. If \(q=e(H,V\setminus H)\), spectral separation gives

\[
F_2(A_G)\le F_2(A_{G-H})+q+o(m).
\]

This is not a general subadditivity rule for overlapping graph pieces. It requires a singular-value truncation that makes the relevant spectral subspaces approximately orthogonal.

**(v) Finish by accounting.** Write \(m=m'+q+e_H\), where \(m'=e(G-H)\) and \(e_H=e(G[H])\). Then

\[
\begin{aligned}
F_2(A_G)&\le2\kappa m'+q+o_F(m)\\
&=2\kappa m-c(q+e_H)-e_H+o_F(m)\\
&\le2\kappa m-c\Delta+o_F(m).
\end{aligned}
\]

The last step uses \(q+e_H\ge\Delta\), since \(H\) contains a maximum-degree vertex.

## 6. Sharp coefficient, but an unavoidable remainder

### Stars force the coefficient

Stars are bipartite and hence \(F\)-free whenever \(\chi(F)\ge3\). Since \(S=m=\Delta=t\), a proposed coefficient \(c'\) in an otherwise uniform \(o_F(m)\) estimate would imply

\[
t\le2\kappa t-c't+o(t).
\]

Divide by \(t\) and let it grow: \(c'\le2\kappa-1\). The coefficient is therefore optimal, even among connected graphs.

### Balanced multipartite graphs force a square-root-scale error

For \(T=K_{s,\ldots,s}\) with \(r\) equal parts and \(s\ge2\),

\[
m=\frac{r(r-1)}2s^2,\quad\Delta=(r-1)s,
\quad S=(r-1)^2s^2=2\kappa m.
\]

Such graphs are \(F\)-free by coloring. Thus any universal remainder \(E_F(m)\) in the degree-corrected inequality must satisfy, along these edge counts,

\[
E_F(m)\ge c\Delta
=\frac{(r-2)(r-1)}r s.
\]

For \(r=3\), this reads

\[
E_F(3s^2)\ge\frac23s
=\frac{2}{3\sqrt3}\sqrt m.
\]

So a universal \(o(\sqrt m)\) remainder is impossible for \(r\ge3\). This is a **lower** bound on what is needed, not a proof that an \(O(\sqrt m)\) remainder suffices.

### Exact equality in the corrected expression can still occur

For the disconnected mixture

\[
G=K_{s,\ldots,s}\mathbin{\dot\cup}K_{1,M},
\]

the two positive eigenvalues are \((r-1)s\) and \(\sqrt M\). If \(M\ge(r-1)s\), then \(\Delta=M\), and

\[
S=(r-1)^2s^2+M=2\kappa m-c\Delta.
\]

Equality here does not eliminate the remainder on other graphs. Balanced multipartite graphs above already show why.

## 7. What to retain after a first reading

- **Local theorem:** each edge is priced by the largest clique containing that particular edge.
- **Counterexample:** a small extra positive spectral component can obstruct an exact statement at every edge scale; a bridge can preserve that obstruction.
- **Asymptotic theorem:** separate concentrated high-degree spectral structure from a flat residual part. The difference between edge prices \(1\) and \(2\kappa\) produces the sharp coefficient.
- **Logical discipline:** exact inequalities, explicit lower certificates, and uniform little-o bounds are different kinds of statements.

A useful reading order is: Theorems 1.1–1.3 and Lemma 2.1; the examples in Section 7; the complete-positivity proof in Section 3; the compression in Section 4; then the weighted removal and spectral separation arguments in Sections 5–6.

### Optional exercises

1. Derive the spectrum of \(K_{s,\ldots,s}\): \((r-1)s\), \(-s\) with multiplicity \(r-1\), and \(0\) with multiplicity \(r(s-1)\). Identify why \(s\ge2\) matters when using \(\lambda_2=0\).
2. In \(K_a\vee I_b\), verify the quotient eigenvalues and the remaining multiplicities directly using cellwise zero-sum vectors.
3. Show that two disjoint balanced complete \(r\)-partite graphs attain the edge-local bound exactly, even if the two components use different part sizes.
4. Explain why an excess bounded away from zero disproves an eventual exact inequality but is compatible with an \(o(m)\) error.

## Read the paper and the checked statements

The [Hexagon v1 preprint](https://hexagonmath.org/2610.00305v1) gives the full arguments. Sections 2–3 cover spectral conventions and the localized bound. Section 4 gives the counterexamples. Sections 5–7 develop the asymptotic bound and its sharpness. Section 8 maps the results to the checked Lean declarations.

- [Edge-localized bound explainer](/kkp-localized/) · [Pinned Lean source](https://github.com/shaikidris/kkp-localized-spectral-bound/tree/d3593f26e60c27d1cae1967f720f4dd59ad1c4d8)
- [Connected counterexamples explainer](/kkp-counterexamples/) · [Pinned Lean source](https://github.com/shaikidris/kkp-connected-spectral-counterexamples/tree/c611a4a733fe796809cd941f96ff8f2c294fd1ef)
- [Asymptotic bound explainer](/kkp-asymptotic/) · [Pinned Lean source](https://github.com/shaikidris/kkp-asymptotic-spectral-bound/tree/8aa258c7a0b06ae96cfa56018bddd60ee643efd5)
