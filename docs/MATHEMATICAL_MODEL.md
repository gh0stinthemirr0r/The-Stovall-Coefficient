# Mathematical model

## Target population and unit

Fix an adult reference person $r$, a geographic boundary $g$, and a time window $t$. All sums run over distinct adults in that population **other than the reference person** ($i \ne r$). Each adult has population weight $w_i$ and eligibility indicator $F_i$, which equals one when no additional filters apply.

Let $U$ mean availability, $I$ compatible relationship intent, and $B$ bilateral consideration based on both people's expressed preferences. Together they define mutual receptivity $M = U \cap I \cap B$. Let $H$ mean at least one feasible opportunity to meet during $t$. Multiple ways to meet the same person count once. Given the available information $X_i, X_r$ about each person, the expected pool is

$$
\mathrm{SC}(r,g,t,F)=\sum_{i\ne r} w_i F_i P(M_{ri}\cap H_{ri}\mid X_i,X_r,g,t).
$$

Each person contributes at most one opportunity before weighting. By linearity of expectation, the sum works even when people share social circles. It does not predict dates or establish anyone's consent to contact.

## Three distinct outputs

The [calculator](../src/stovall.py) accepts eligible adults already grouped into disjoint cells $c$. Each cell supplies its count $N_c$, mutual probability $m_c=P_c(M)$, and conditional opportunity probability $h_c=P_c(H\mid M)$. The three outputs are

$$
D=\sum_c N_c,\qquad R=\sum_c N_c m_c,\qquad O=\mathrm{SC}=\sum_c N_c m_c h_c.
$$

The eligible, mutually receptive, and encounter-feasible pools satisfy $0\le O\le R\le D$. If $m_c=0$, the cell contributes zero to $R$ and $O$. In that case the conditional probability is undefined and any valid placeholder in the calculator gives the same result. An unknown $m_c$ requires evidence or an explicit scenario.

## Correct conditional factorization

The chain rule permits

$$
P(U,I,B,H\mid X)=P(U\mid X)P(I\mid U,X)P(B\mid I,U,X)P(H\mid B,I,U,X).
$$

Here $X$ includes the reference person, candidate information, geography, and time window. A percentage for everyone who visits a venue generally differs from the percentage among mutually receptive adults who could meet the reference person there. Estimate the joint event directly or use probabilities conditional on the previous steps.

## Age and reciprocity

The reference age $a_r$ and candidate age $a_i$ enter two potentially different acceptance functions: $A_{r\to i}(a_i)$ and $A_{i\to r}(a_r)$. Neither is assumed symmetric or known from age alone. Adults older than the reference person are eligible by default; adults younger than the reference person are eligible if at least 18. A user-specified interval $[L,U]$ is an **optional output filter**, not a scientific age law.

## Gender and orientation

Bilateral consideration uses expressed partner preferences, not deterministic identity-to-attraction lookup tables. Trans women are women; trans men are men; nonbinary and multi-label identities require careful, non-overlapping person-level counting. Missing preferences mean unknown, not zero. Population cells must partition unique persons, not sum overlapping identity totals.

## Grouped data and partial identification

With disjoint cells $c$, counts $N_c$, and estimated joint event probabilities $p_c$, $\widehat{SC}=\sum_cN_cp_c$. If only $p_c\in[l_c,u_c]$ is defensible, report bounds $\sum_cN_cl_c\le SC\le\sum_cN_cu_c$, subject to joint constraints. When cell age bands cross the user's filter boundary, obtain finer counts; never silently assume a uniform within-bin distribution.

## Comparison across cities

For $D>0$, report $SC_{10k}=10{,}000\times SC/D$ alongside the absolute pool. If $D=0$, the count is zero and the rate is undefined. The calculator returns `None` for that rate. State the denominator, horizon, source vintage and filtering choices.
