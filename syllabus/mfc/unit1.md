# MFC — Unit 1: Propositional Logic, Sets & Relations (Doors 1–20)

## 1. Propositional Logic & Connectives
- **Proposition:** Declarative statement that is unambiguously true ($\text{T}$) or false ($\text{F}$), not both.
- **Core Operators:** Negation ($\neg p$), Conjunction ($p \land q$), Disjunction ($p \lor q$), Exclusive OR ($p \oplus q$), Implication ($p \rightarrow q$), Biconditional ($p \leftrightarrow q$).
- **Conditionals:** For $p \rightarrow q$, converse is $q \rightarrow p$, inverse is $\neg p \rightarrow \neg q$, and contrapositive is $\neg q \rightarrow \neg p$ (logically equivalent to $p \rightarrow q$).
- **Truth Classification:** Tautology (always true), contradiction (always false), contingency (truth-table dependent).

## 2. Logical Equivalences & Normal Forms
- **De Morgan's Laws:** $\neg(p \land q) \equiv \neg p \lor \neg q$ and $\neg(p \lor q) \equiv \neg p \land \neg q$.
- **Implication Rewrite:** $p \rightarrow q \equiv \neg p \lor q$.
- **Absorption & Distributive Laws:** $p \lor (p \land q) \equiv p$; $p \land (p \lor q) \equiv p$; $p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$.
- **Normal Forms:** Conjunctive Normal Form (CNF, product of sums) and Disjunctive Normal Form (DNF, sum of products).

## 3. Predicate Logic & Quantifiers
- **Predicates:** Statements with free variables, e.g., $P(x)$, whose truth value depends on domain assignment.
- **Quantifiers:** Universal ($\forall x\,P(x)$) and Existential ($\exists x\,P(x)$).
- **Negation Rules:** $\neg \forall x\,P(x) \equiv \exists x\,\neg P(x)$ and $\neg \exists x\,P(x) \equiv \forall x\,\neg P(x)$.

## 4. Proof Techniques
- **Direct Proof:** Assume $p$, apply valid deductions to reach $q$.
- **Contrapositive Proof:** Prove $\neg q \rightarrow \neg p$ to establish $p \rightarrow q$.
- **Proof by Contradiction:** Assume $\neg S$ and derive a logical falsehood.
- **Mathematical Induction:** Verify base case $P(n_0)$, assume inductive hypothesis $P(k)$, prove $P(k+1)$.

## 5. Set Theory & Cardinality
- **Operations:** Union ($A \cup B$), intersection ($A \cap B$), difference ($A \setminus B$), symmetric difference ($A \triangle B$), complement ($\overline{A}$).
- **Set Identities:** Mirror logic laws; De Morgan's set forms are $\overline{A \cup B} = \overline{A} \cap \overline{B}$ and $\overline{A \cap B} = \overline{A} \cup \overline{B}$.
- **Inclusion–Exclusion (2 sets):** $|A \cup B| = |A| + |B| - |A \cap B|$.
- **Power Set:** $\mathcal{P}(A)$ is the set of all subsets of $A$, with $|\mathcal{P}(A)| = 2^{|A|}$.

## 6. Cartesian Products & Relations
- **Cartesian Product:** $A \times B = \{(a,b) \mid a \in A,\, b \in B\}$, $|A \times B| = |A||B|$.
- **Binary Relation:** Subset $R \subseteq A \times B$.
- **Key Properties on $A$:**
  - **Reflexive:** $(a,a) \in R$ for all $a \in A$.
  - **Symmetric:** $(a,b) \in R \Rightarrow (b,a) \in R$.
  - **Antisymmetric:** $(a,b) \in R \land (b,a) \in R \Rightarrow a = b$.
  - **Transitive:** $(a,b) \in R \land (b,c) \in R \Rightarrow (a,c) \in R$.
- **Equivalence & Partial Order:** Reflexive + symmetric + transitive = equivalence relation (partitions $A$ into equivalence classes); reflexive + antisymmetric + transitive = partial order (poset).