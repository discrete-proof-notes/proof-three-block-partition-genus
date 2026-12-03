# Set partitions into three blocks by genus

[Original question / 原题](https://arxiv.org/html/2305.01100#S4.SS1.SSS4)

For every n≥1 and g≥0, the number of three-block set partitions of [n] with genus g is

    S(n,3,g) = (4^(g+1)−1)/3 · [binom(n,2g+3) + 2 binom(n,2g+4)].

This proves Observation 5, equation (59), of Coquereaux and Zuber. The expression in brackets equals (n−g−1)/(g+2) times binom(n,2g+3). Out-of-range binomial coefficients are zero. The genus-one formulas for three specified block sizes were proved previously by Hock. [Original question](https://arxiv.org/html/2305.01100#S4.SS1.SSS4) · [Hock, Appendix B](https://arxiv.org/abs/2306.16237)

## A permutation on the last elements

Write σ=(1 … n), let τ cycle each block in increasing order, and write α=τ⁻¹σ. If there are k blocks and α has f cycles, then 2g=n+1−k−f. The authors use στ⁻¹, which is conjugate to α. Mark the largest element of each block and distinguish the mark n. Retain from each cycle of α only its marked elements in cyclic order, dropping cycles with no marks. This gives a permutation p on k marks. Label the distinguished mark 0 and choose the other labels so the list p(0)p(1)… is lexicographically least. Permutations related by relabeling those other marks have identical continuation counts.

Append x=n+1. Write d=n. To put x in a new singleton block, replace σ by σ(d x). This inserts x into the α-cycle of d and leaves f unchanged. The number of blocks and n both increase by one, so g stays fixed. To put x in the block of a current mark t, the updated permutation is

    α′=(t x) α (d x),

where initially α fixes x. Indeed τ becomes τ(t x) at this step. Right multiplication joins x to the cycle of d. Left multiplication splits that cycle if t belongs to it, increasing f by one relative to its old value, or joins two cycles if t is in another cycle, decreasing f by one. Thus g increases precisely in the latter case. Erase the former mark t and distinguish the new mark x. Inserting, cutting, or joining cycles at marked positions commutes with suppressing unmarked vertices, because suppression preserves the order in which each cycle visits the marked positions. Consequently these instructions can be applied to p itself. A partition can be grown in just one way by following the block memberships of its elements in order.

## Seven states

Let z mark the genus. The list below contains every transition, with the weight z written before its target. There is one self-loop of weight 1 in every row. Starting at the one-block state of length one, only the seven displayed states are reached.

| Current state | Targets besides the self-loop |
|---|---|
| A = 0 | B |
| B = 10 | C, D |
| C = 01 | zB, E |
| D = 120 | F, E |
| E = 102 | G, zD |
| F = 021 | zD, zD |
| G = 012 | zE, zE |

For instance, in D all three marks lie on a single cycle. Appending to either of the two other blocks splits the cycle, giving a transposition fixing the new distinguished mark or moving it. These are F and E. The table can also be checked by the transposition rule above on permutations of at most four symbols.

Let x mark length and set y=x/(1−x). Summing the self-loops on each visit gives one factor y per new state visited, including the initial visit. Reuse the letters A through G for the resulting ordinary generating functions of paths that end in each state. The table gives

    A=y,  B=yA+yzC,  C=yB,
    D=yB+yzE+2yzF,  E=yC+yD+2yzG,  F=yD,  G=yE.

In particular B=y²/(1−zy²). Set a=1−2zy². The two middle equations reduce to aD−yzE=yB and −yD+aE=yC. Their determinant is (1−zy²)(1−4zy²). Adding their solutions gives

    D+E+F+G = (1+y)y³(1+2y)/[(1−zy²)(1−4zy²)].

The coefficient of z^g is (4^(g+1)−1)/3 times (1+y)(y^(2g+3)+2y^(2g+4)). Finally `[x^n](1+y)y^j=binom(n,j)`, proving the formula. The accompanying independent enumeration computes the full permutations on [n] directly. AI-assisted proof for independent review.


## Reproduce

- `python batch3-three-block-check.py`
