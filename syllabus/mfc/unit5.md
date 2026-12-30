# MFC — Unit 5: Graph Theory, Trees & Applied Optimization (Doors 81–100)

## 1. Graph Fundamentals & Representations
- **Graph $G = (V, E)$:** Vertex set $V$ and edge set $E$; directed (digraphs) vs. undirected, simple (no loops/parallel edges), weighted vs. unweighted.
- **Degree & Handshaking Lemma:** $\sum_{v \in V} \deg(v) = 2|E|$ (sum of degrees is even; every graph has an even number of odd-degree vertices).
- **Special Graphs:** Complete $K_n$ with $\binom{n}{2}$ edges, bipartite (2-colorable, no odd cycles), regular, and planar graphs (Euler's formula for connected planar graphs: $V - E + F = 2$).
- **Representations:** Adjacency matrix ($O(V^2)$ space, $O(1)$ edge lookup) vs. adjacency list ($O(V + E)$ space, sparse-friendly).

## 2. Connectivity, Walks & Special Traversals
- **Walk, Trail, Path & Cycle:** Walk allows repeated vertices/edges; trail has no repeated edges; path has no repeated vertices; cycle is a closed path ($n \ge 3$).
- **Eulerian Circuits & Trails:** Connected undirected graph has an Eulerian circuit iff all vertices have even degree; Eulerian trail iff exactly 0 or 2 vertices have odd degree.
- **Hamiltonian Paths & Cycles:** Visit every vertex once (NP-complete in general; no simple necessary-and-sufficient degree characterization).

## 3. Trees & Spanning Trees
- **Tree Properties:** Connected acyclic graph with $n$ vertices has exactly $n - 1$ edges and a unique simple path between any two vertices.
- **Rooted & Binary Trees:** Height vs. depth; full/complete binary trees; in a binary tree of height $h$, at most $2^{h+1} - 1$ nodes.
- **Minimum Spanning Tree (MST):** Connects all vertices with minimum total edge weight; solved via Kruskal's (sort edges + union-find) and Prim's (greedy frontier growth).

## 4. Shortest Paths & Network Flows
- **Shortest Paths:** BFS for unweighted graphs; Dijkstra's algorithm for non-negative edge weights; Bellman–Ford handles negative weights and detects negative cycles.
- **Max-Flow Min-Cut Theorem:** Maximum s–t flow equals the capacity of a minimum s–t cut (Ford–Fulkerson / Edmonds–Karp).

## 5. Optimization & Statistical Basics
- **Convexity & Gradient Descent:** Local minimum of a differentiable convex function is global; update rule $x_{t+1} = x_t - \alpha \nabla f(x_t)$ (step size $\alpha$ controls convergence vs. oscillation).
- **Linear Programming (LP):** Maximize/minimize linear objective $c^T x$ subject to linear inequalities $Ax \le b,\, x \ge 0$; optima lie at vertices of the feasible polytope.
- **Hypothesis Testing & Estimation:** Point estimators (sample mean $\bar{X}$), confidence intervals, null ($H_0$) vs. alternative ($H_1$) hypotheses, $p$-value, and Type I ($\alpha$) vs. Type II ($\beta$) errors.