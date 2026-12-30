# MFC — Unit 3: Matrices, Systems of Equations & Eigenvalues (Doors 41–60)

## 1. Matrix Operations & Special Types
- **Addition & Scalar Multiplication:** Defined entrywise for matrices of identical dimensions; matrix multiplication $(AB)_{ij} = \sum_k A_{ik} B_{kj}$ requires inner dimensions to match and is generally non-commutative ($AB \neq BA$).
- **Transpose & Symmetry:** $(A^T)_{ij} = A_{ji}$; symmetric if $A^T = A$, skew-symmetric if $A^T = -A$.
- **Trace:** $\operatorname{tr}(A) = \sum_i A_{ii}$ (sum of diagonal entries; invariant under similarity transforms).

## 2. Determinants & Invertibility
- **Determinant Properties:** $\det(AB) = \det(A)\det(B)$, $\det(A^T) = \det(A)$, $\det(cA) = c^n \det(A)$ for $n \times n$ matrices; swapping two rows flips the sign.
- **Inverse Condition:** Square matrix $A$ is invertible (nonsingular) iff $\det(A) \neq 0$; $A^{-1} = \frac{1}{\det(A)} \operatorname{adj}(A)$ and $(AB)^{-1} = B^{-1}A^{-1}$.

## 3. Linear Systems & Row Reduction
- **Augmented Matrix & Echelon Forms:** Gaussian elimination reduces $[A \mid b]$ to Row Echelon Form (REF) and Gauss–Jordan reduces to Reduced Row Echelon Form (RREF).
- **Rank & Consistency (Rouché–Capelli):** System $Ax = b$ is consistent iff $\operatorname{rank}(A) = \operatorname{rank}([A \mid b])$. If rank $= n$, unique solution; if rank $< n$, infinitely many solutions.
- **Homogeneous Systems:** $Ax = 0$ is always consistent; nontrivial solutions exist iff $\operatorname{rank}(A) < n$ (equivalently $\det(A) = 0$ for square $A$).

## 4. Vector Spaces, Basis & Rank–Nullity
- **Linear Independence:** Vectors $\{v_1,\dots,v_k\}$ are linearly independent if $\sum c_i v_i = 0 \Rightarrow c_1 = \dots = c_k = 0$.
- **Basis & Dimension:** Spanning linearly independent set; dimension is the number of basis vectors.
- **Rank–Nullity Theorem:** For linear map $T: V \rightarrow W$ with finite-dimensional $V$, $\operatorname{rank}(T) + \operatorname{nullity}(T) = \dim(V)$.

## 5. Eigenvalues, Eigenvectors & Diagonalization
- **Characteristic Equation:** $\det(A - \lambda I) = 0$; eigenvectors satisfy $Av = \lambda v$ ($v \neq 0$).
- **Trace & Determinant Identities:** $\sum \lambda_i = \operatorname{tr}(A)$ and $\prod \lambda_i = \det(A)$.
- **Diagonalization:** $A = P D P^{-1}$ when $A$ has $n$ linearly independent eigenvectors; columns of $P$ are eigenvectors and diagonal entries of $D$ are eigenvalues.
- **Cayley–Hamilton Theorem:** Every square matrix satisfies its own characteristic equation, $p(A) = 0$, useful for computing matrix powers and inverses.