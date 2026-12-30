# MFC — Unit 4: Probability, Random Variables & Distributions (Doors 61–80)

## 1. Sample Spaces, Events & Axioms
- **Sample Space ($S$) & Event ($E \subseteq S$):** Set of all outcomes and subset of interest.
- **Kolmogorov Axioms:** $P(E) \ge 0$, $P(S) = 1$, and for pairwise disjoint events $P\!\left(\bigcup_i E_i\right) = \sum_i P(E_i)$.
- **Complements & Addition:** $P(E^c) = 1 - P(E)$; $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.

## 2. Conditional Probability, Independence & Bayes' Rule
- **Conditional Probability:** $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ for $P(B) > 0$; multiplication rule $P(A \cap B) = P(A \mid B)P(B)$.
- **Independence:** Events $A$ and $B$ are independent iff $P(A \cap B) = P(A)P(B)$ (distinct from mutual exclusivity, which implies $A \cap B = \emptyset$).
- **Law of Total Probability:** $P(B) = \sum_i P(B \mid A_i)P(A_i)$ over a partition $\{A_i\}$.
- **Bayes' Theorem:** $P(A_k \mid B) = \frac{P(B \mid A_k)P(A_k)}{\sum_i P(B \mid A_i)P(A_i)}$ updates prior beliefs into posteriors.

## 3. Random Variables, Expectation & Variance
- **Discrete vs. Continuous:** PMF $p(x) = P(X=x)$ with $\sum p(x) = 1$; PDF $f(x) \ge 0$ with $\int_{-\infty}^{\infty} f(x)\,dx = 1$ and CDF $F(x) = P(X \le x)$.
- **Expectation (Mean):** $E[X] = \sum x\,p(x)$ or $\int x\,f(x)\,dx$; linear: $E[aX + bY + c] = aE[X] + bE[Y] + c$.
- **Variance & Standard Deviation:** $\operatorname{Var}(X) = E[(X - \mu)^2] = E[X^2] - (E[X])^2$; $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$.
- **Covariance & Correlation:** $\operatorname{Cov}(X,Y) = E[(X-\mu_X)(Y-\mu_Y)]$; $\rho = \frac{\operatorname{Cov}(X,Y)}{\sigma_X \sigma_Y} \in [-1, 1]$.

## 4. Key Discrete Distributions
- **Bernoulli($p$):** Single trial; $E[X] = p$, $\operatorname{Var}(X) = p(1-p)$.
- **Binomial($n, p$):** Number of successes in $n$ independent trials; $P(X=k) = \binom{n}{k}p^k(1-p)^{n-k}$, $E[X] = np$, $\operatorname{Var}(X) = np(1-p)$.
- **Geometric($p$):** Trials until first success; $E[X] = \frac{1}{p}$, $\operatorname{Var}(X) = \frac{1-p}{p^2}$ (memoryless).
- **Poisson($\lambda$):** Rare event counts in fixed interval; $P(X=k) = \frac{e^{-\lambda}\lambda^k}{k!}$, $E[X] = \operatorname{Var}(X) = \lambda$.

## 5. Key Continuous Distributions & Limit Theorems
- **Uniform($a, b$):** Constant density on $[a,b]$; $E[X] = \frac{a+b}{2}$, $\operatorname{Var}(X) = \frac{(b-a)^2}{12}$.
- **Exponential($\lambda$):** Inter-arrival times; $f(x) = \lambda e^{-\lambda x}$ ($x \ge 0$), $E[X] = \frac{1}{\lambda}$, $\operatorname{Var}(X) = \frac{1}{\lambda^2}$ (memoryless).
- **Normal ($\mathcal{N}(\mu, \sigma^2)$):** Symmetric bell curve; $\approx 68\text{–}95\text{–}99.7\%$ empirical rule; standardized via $Z = \frac{X-\mu}{\sigma}$.
- **Markov & Chebyshev Inequalities:** $P(X \ge a) \le \frac{E[X]}{a}$ (for $X \ge 0$); $P(|X-\mu| \ge k\sigma) \le \frac{1}{k^2}$.
- **Central Limit Theorem (CLT):** Sample mean $\bar{X}_n$ of i.i.d. variables with mean $\mu$ and variance $\sigma^2$ approaches $\mathcal{N}(\mu, \sigma^2/n)$ as $n$ grows.