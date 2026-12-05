# Gallai path decompositions with two exceptional even vertices

## Two paths for one target, three for both

Remove the edge \(hx\) from a complete graph on four vertices. You can partition the remaining edges into two simple paths that both end at \(h\). You can also find a different two-path partition that gives both endpoints to \(x\). To get two endpoints at each of \(h\) and \(x\) in the same partition, you need three paths.

<figure>
  <a href="/assets/gallai-guide/diamond-paths.png"><img src="/assets/gallai-guide/diamond-paths.png" width="1814" height="607" alt="Three partitions of the same diamond graph. Two paths end at h in the first, two end at x in the second, and three paths provide two endpoints at each in the third."></a>
  <figcaption>Colours and line styles distinguish the paths. The three-path partition is \(h,p,q,x\), \(h,q\), and \(p,x\). Select the image for a larger view.</figcaption>
</figure>

[The theorem](#the-theorem) · [How the proof works](#toggle-the-edge-between-the-targets) · [Exercises](#exercises)

A path decomposition partitions the **edges** of a finite simple graph into nonempty simple paths. Paths may share vertices. For example, the triangle \(abc\) is covered by \((a,b,c)\) and \((c,a)\). One simple path can use at most two of the triangle’s three edges, so the minimum is two. Gallai’s conjecture says that a connected graph on \(n\) vertices has a decomposition using at most \(\lceil n/2\rceil\) paths. The single-vertex graph has the empty decomposition.

## Endpoint parity explains the diamond

Let \(D(v)\) count the paths ending at \(v\) and \(I(v)\) count the paths using \(v\) internally. Each internal passage uses two incident edges. Each endpoint uses one, so
\[
d_G(v)=2I(v)+D(v).
\]
In particular, \(D(v)\equiv d_G(v)\pmod 2\). An odd-degree vertex needs at least one endpoint. An even-degree vertex with any endpoint needs at least two. Each path supplies exactly two endpoints in total.

In the diamond, the other two vertices \(p,q\) are odd. Meeting both even-vertex targets takes four endpoints at \(h,x\) and at least two more at \(p,q\). Two paths supply only four endpoints, so three paths are necessary and the illustrated partition attains the minimum. This is why the simultaneous endpoint requirement can exceed Gallai’s budget.

## The theorem

Let \(F=EV(G)\) be the subgraph induced by vertices whose degree is even **in \(G\)**. The degree \(d_F(v)\) counts only the even neighbours of \(v\) in \(G\). Choose two distinct even vertices \(h,x\) in a connected finite simple graph. Every vertex of \(F\) outside \(\{h,x\}\) must have degree at most three in \(F\). The designated vertices may be nonadjacent and may themselves have degree at most three in \(F\).

<figure>
  <a href="/assets/gallai-guide/even-subgraphs.png"><img src="/assets/gallai-guide/even-subgraphs.png" width="1805" height="609" loading="lazy" alt="For K two four, all vertices have even degree and both nonadjacent hubs have four even neighbours. The diamond has two even vertices and no edge between them."></a>
  <figcaption>In \(K_{2,4}\), every vertex is even, so \(F=G\). The two hubs are nonadjacent and have degree four in \(F\). In the diamond, \(h\) and \(x\) are isolates in \(F\) even though they each have degree two in \(G\).</figcaption>
</figure>

| Result | Endpoint requirement | Path budget |
| :--- | :--- | :--- |
| Theorem 1.1 | At least two paths end at one designated vertex of positive degree. The choices of \(h\) and \(x\) may use different partitions. | \(\lceil n/2\rceil\) |
| Proposition 3.1 | At least two paths end at each designated vertex in the same partition, with both vertices of positive degree. | \(\lfloor n/2\rfloor+1\) |
| Corollary 3.2 | The same simultaneous guarantee when \(n\) is odd. | \(\lceil n/2\rceil\) |

Corollary 1.2 gives Gallai’s bound without an endpoint requirement whenever at most two vertices of \(F\) have degree greater than three. It combines Theorem 1.1 with the earlier zero- and one-exception cases. The comparison with Xie concerns the adjacency hypothesis. The ordinary path bound for the graph \(K_{2,4}\) was already known.

### A second worked partition

In \(K_{2,4}\), name the hubs \(h,x\) and the other vertices \(a,b,c,d\). The three paths
\[
(h,a,x),\qquad (h,b,x,c),\qquad (c,h,d,x)
\]
cover the eight edges exactly once and give \(D(h)=D(x)=2\). A two-path partition meeting the same endpoint requirements would need two paths from \(h\) to \(x\). Every simple path between those hubs has exactly two edges, so two such paths cannot cover all eight.

## Toggle the edge between the targets

Temporarily add \(hx\) if it is absent or delete it if it is present. Both designated vertices become odd and gain automatic endpoint availability. Everyone else keeps their original parity. The new even-induced subgraph is \(F-\{h,x\}\), which has maximum degree at most three.

<figure>
  <a href="/assets/gallai-guide/proof-outline.png"><img src="/assets/gallai-guide/proof-outline.png" width="1281" height="598" loading="lazy" alt="Toggling h x yields the simultaneous floor plus one bound. At odd order it equals the ceiling, and at even order a separate proof protects one target."></a>
  <figcaption>The parity toggle gives the simultaneous guarantee within one path above the floor. For odd \(n\) that is already Gallai’s budget.</figcaption>
</figure>

The theorem of Botler and Sambinelli used in the paper gives a floor decomposition for a connected graph with subcubic even-induced subgraph, except for **SET graphs**. A SET graph has exactly three even vertices that form a triangle, and every odd vertex has at least two neighbours in that triangle.

- **If \(hx\) is absent**, \(J=G+hx\) is connected. If \(J\) were SET, \(h\) and \(x\) would together have at least four edges into its even triangle. Each triangle vertex already has two neighbours within the triangle and had at most three even neighbours in \(G\), allowing only three such edges in total. Take a floor decomposition of \(J\), then remove \(hx\) from its path. It cuts that path into two pieces and increases the count by at most one. An empty piece saves a path, which can pay for splitting a remaining path through a target if that target has no endpoint.
- **If \(hx\) is present and is not a bridge**, \(J=G-hx\) is connected. The same triangle count rules out a SET graph. Restore \(hx\) as its own one-edge path. Each target goes from at least one endpoint to at least two.
- **If \(hx\) is a bridge**, deleting it creates two components. With no SET component, use two floor decompositions and add \(hx\) as its own path. If a component is SET, use its prescribed-endpoint ceiling decomposition. The designated vertex there is odd and has at least three endpoints, so one ending path can extend over the bridge and still leave two endpoints at that vertex.

This proves the floor-plus-one budget. For \(n=2m+1\), it is \(m+1=\lceil n/2\rceil\). For \(n=2m\), it is \(m+1\) and the one-target theorem needs a different argument to reach \(m\).

## Restore an edge without adding a path

Restoring a missing \(uv\) **towards \(u\)** means gaining one endpoint at \(u\), spending one at \(v\), and keeping the same number of paths. The criterion quoted in the paper says that this is possible if \(D(v)\) exceeds the number of current neighbours \(w\) of \(u\) with \(D(w)=0\).

<figure>
  <a href="/assets/gallai-guide/endpoint-transfer.png"><img src="/assets/gallai-guide/endpoint-transfer.png" width="1510" height="591" loading="lazy" alt="Two edges a u and v b before restoration, and the added edge u v afterwards. The number of paths is fixed while an endpoint transfers from v to u."></a>
  <figcaption>Start with paths \((a,u)\) and \((v,b)\). After adding \(uv\), use \((a,u)\) and \((b,v,u)\). The latter path transfers its endpoint from \(v\) to \(u\) and the path count stays at two.</figcaption>
</figure>

Consider an ordinary vertex \(w\) incident to a deleted edge \(cw\) inside \(F\). In the relevant deletion setup, vertices that were odd in \(G\) stay odd. A neighbour of \(w\) with no endpoint must therefore have been even. While \(cw\) is absent, there are at most \(d_F(w)-1\le2\) such neighbours. A donor with three endpoints beats that bound.

### Restore a missing star

The half-star lemma can restore at least half of a missing star towards its centre, including a prescribed edge if needed. Its hypothesis checks for an endpoint at **every neighbour in the graph with the star added**, including retained neighbours.

Suppose there are \(k\) missing edges and the centre starts with \(d\) endpoints. Restore \(a\) inward, then restore the remaining \(k-a\) outward. The prospective final count is
\[
\sigma=d+2a-k.
\]
With \(r\) outward edges still to restore, the centre has \(\sigma+r\) endpoints. If \(\sigma\ge2\), it can still donate three at the last step, which is enough when each pending leaf has at most two neighbours with zero endpoints. If \(\sigma=1\), a leaf with at most one zero-endpoint neighbour can be saved for last. For instance, an odd missing star of size five at an odd centre allows \(d\ge1\) and \(a\ge3\), giving \(\sigma\ge2\).

## Protect the target in the even-order case

The paper first handles a prescribed vertex \(h\) with no even neighbour. It has positive even degree in \(G\), but is isolated in \(F\), so edge deletions inside \(F\) avoid it. The proof takes a counterexample with as few vertices as possible and then as few edges as possible. Earlier results force even order and an actual exception at \(x\).

Cut reductions combine decompositions of pieces that meet only at a single vertex. Joining paths at that shared vertex can save a path. Edge deletions and restorations then rule out ordinary degree-one and degree-three vertices in the remaining configuration, and eliminate long cycles. Sections 4–5 reduce the even subgraph of the minimum counterexample to a windmill at \(x\), separate triangles, and isolates.

<figure>
  <a href="/assets/gallai-guide/windmill.png"><img src="/assets/gallai-guide/windmill.png" width="1510" height="661" loading="lazy" alt="The reduced even subgraph has three triangles sharing x, one separate triangle, and an isolated h."></a>
  <figcaption>The windmill’s triangles meet only at \(x\). The figure shows \(F\); the original graph \(G\) is connected through additional odd vertices.</figcaption>
</figure>

### Follow one reserved-edge restoration

Use one windmill petal \(x,p,q\). Let \(u\) be odd in \(G\), with exactly two even neighbours, \(p\) and \(h\). Delete \(up\), \(xq\) and \(uh\). The last edge is reserved for the final transfer to \(h\). After the deletions, \(u\) remains odd and \(x,p,q,h\) become odd. Each therefore has an endpoint in any decomposition of the graph at this stage.

<figure>
  <a href="/assets/gallai-guide/reserved-edge.png"><img src="/assets/gallai-guide/reserved-edge.png" width="1267" height="927" loading="lazy" alt="Three endpoint transfers in order: x to q, p to u, then u to h. Dashed edges were deleted initially. Other incident edges are omitted."></a>
  <figcaption>Dashed edges start out deleted. The arrows show the direction of endpoint transfer. Parities refer to the full graph, including incident edges omitted from the picture.</figcaption>
</figure>

1. **Restore \(xq\) towards \(q\).** Its retained neighbours are \(p\) and unchanged odd vertices, all with endpoints. Spend one endpoint at \(x\).
2. **Restore \(up\) towards \(u\).** The retained neighbours of \(u\) are unchanged odd vertices, and \(p\) still has an endpoint. Now \(D(u)\ge2\).
3. **Restore \(uh\) towards \(h\).** The retained neighbours of \(h\) are odd. Spend one of \(u\)’s endpoints to get \(D(h)\ge2\), leaving \(D(u)\ge1\).

Every transfer keeps the path count fixed. The argument in Sections 6–7 also supplies the initial budget: it chooses the deletions and applies component bounds, with explicit checks for components that could be SET graphs.

### Return to a general prescribed vertex

Section 8 removes the assumption that \(h\) is isolated in \(F\). After the cut reductions, if \(d_F(h)\) is odd, delete all edges from \(h\) to its even neighbours. If \(d_F(h)\) is positive and even, retain one edge \(hv\) and delete the rest. In both cases the missing star has odd size, so \(h\) is now odd. In the second case the induction prescribes \(v\) in the smaller graph to ensure the retained neighbour has an endpoint. Restoring the star then produces the two endpoints at \(h\).

## Exercises

<details><summary>Can an even vertex have exactly one endpoint?</summary>
<p>Reduce \(d_G(v)=2I(v)+D(v)\) modulo two. The endpoint count has the same parity as the degree.</p>
</details>

<details><summary>Partition a four-cycle into two paths that both end at \(a\).</summary>
<p>For the cycle \(a,b,c,d,a\), take \((a,b,c,d)\) and \((d,a)\). Each uses a different set of edges and has \(a\) as an endpoint.</p>
</details>

<details><summary>For a missing star with \(k=7\), \(d=1\), and \(a=4\), how many endpoints remain at the centre?</summary>
<p>\(\sigma=1+8-7=2\). With one outward edge still pending, the centre has \(\sigma+1=3\) endpoints, so it can donate one even if the last leaf has two neighbours without endpoints.</p>
</details>

## Where to continue in the paper

The [Hexagon preprint](https://hexagonmath.org/2610.00286v1) gives the statements in Section 1, the cited endpoint tools in Section 2, and the complete simultaneous proof in Section 3. Sections 4–8 handle cuts, the windmill reduction, the restoration schedules, and induction at a different prescribed vertex. Section 10 matches the four registered Lean declarations to Theorem 1.1, Corollary 1.2, Proposition 3.1 and Corollary 3.2.

The result applies to the two-exception class described above. The [short Gallai explainer](/gallai/) gives the four-vertex example at a glance. The [bowtie explainer](/gallai-bowtie/) covers a separate result about small external boundaries.
