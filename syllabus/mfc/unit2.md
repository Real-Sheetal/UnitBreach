# MFC — Unit 2: Functions, Combinatorics & Recurrence Relations (Doors 21–40)

## 1. Functions & Composition
- **Function ($f: A \rightarrow B$):** Assigns each element $a \in A$ to a unique element $f(a) \in B$.
- **Injective (One-to-One):** $f(a_1) = f(a_2) \Rightarrow a_1 = a_2$.
- **Surjective (Onto):** For every $b \in B$, there exists $a \in A$ such that $f(a) = b$ (range = codomain).
- **Bijective:** Both injective and surjective; admits a two-sided inverse $f^{-1}: B \rightarrow A$.
- **Composition:** $(g \circ f)(x) = g(f(x))$; associative, generally non-commutative.

## 2. Pigeonhole Principle
- **Basic Form:** If $n$ items are placed into $k$ containers with $n > k$, at least one container holds $\ge 2$ items.
- **Generalized Form:** At least one container holds $\ge \left\lceil \frac{n}{k} \right\rceil$ items.

## 3. Permutations & Combinations
- **Factorial & Counting Rules:** Product rule ($m \cdot n$ for independent stages) and sum rule ($m + n$ for disjoint choices).
- **Permutations (ordered, no repetition):** $P(n,r) = \frac{n!}{(n-r)!}$; circular permutations of $n$ distinct items: $(n-1)!$.
- **Combinations (unordered, no repetition):** $C(n,r) = \binom{n}{r} = \frac{n!}{r!(n-r)!}$; symmetry $\binom{n}{r} = \binom{n}{n-r}$.
- **With Repetition:** Ordered: $n^r$; unordered (stars-and-bars): $\binom{n+r-1}{r}$.

## 4. Binomial Theorem & Identities
- **Binomial Expansion:** $(x+y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k$.
- **Pascal's Identity:** $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$.
- **Sum of Coefficients:** $\sum_{k=0}^{n} \binom{n}{k} = 2^n$; alternating sum $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$.

## 5. Inclusion–Exclusion (General)
- **Three Sets:** $|A \cup B \cup C| = |A| + |B| + |C| - |A\cap B| - |B\cap C| - |C\cap A| + |A\cap B\cap C|$.
- **Derangements:** Permutations with no fixed points, $D_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!}$.

## 6. Recurrence Relations & Generating Functions
- **Linear Homogeneous Recurrence (constant coeffs):** $a_n = c_1 a_{n-1} + c_2 a_{n-2}$; solve characteristic equation $r^2 - c_1 r - c_2 = 0$.
  - Distinct roots $r_1, r_2$: $a_n = \alpha r_1^n + \beta r_2^n$.
  - Repeated root $r$: $a_n = (\alpha + \beta n)r^n$.
- **Master Theorem Intuition:** Compares work at the root $f(n)$ against branching leaves $n^{\log_b a}$ for $T(n) = aT(n/b) + f(n)$.
- **Ordinary Generating Functions (OGF):** Formal power series $G(x) = \sum_{n=0}^{\infty} a_n x^n$ encoding sequences for algebraic manipulation.