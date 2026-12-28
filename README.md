# Three path lengths and one direct edge

For the graph $\Theta(a,b,c,1)$, how does changing one path affect the log-concavity of flat counts? Starting at $(26,26,26,1)$, shortening one long path still leaves a negative gap. The 78-edge example also appears in [Divoux, Larson, Lowen and Wang, Example 2.2](https://arxiv.org/pdf/2608.07342#page=5). We reproduce it here without a minimality claim.

| Long paths | $h_1$ | $h_2$ | $h_3$ | $h_2^2-h_1h_3$ |
|---|---:|---:|---:|---:|
| 25,25,25 | 16525 | 839400 | 42240450 | 6568923750 |
| 25,26,26 | 17850 | 933425 | 49120475 | −5518248125 |
| 26,26,26 | 18551 | 983775 | 52954525 | −14546142650 |

## Short proof for all path lengths

The [two-page note](https://github.com/AlanAkillove/theta-u34/blob/main/paper/DirectEdge.pdf)
groups pairs by labelled union. Its fourth class is always empty or a singleton.
This covers every positive index except two, including one and three, without
the low-degree certificates below. The proof of [direct_edge](https://github.com/AlanAkillove/theta-u34/blob/main/formalization/DirectEdge.lean)
uses this special case directly. The same file gives three short binomial
formulas for the coefficients defining $\Phi=144(h_2^2-h_1h_3)$.

The [obstruction identity](https://github.com/AlanAkillove/theta-u34/blob/main/formalization/Obstruction.lean)
separates the contribution of the union $(3,3,3,1)$ from the nonnegative remainder.

$$
h_2^2-h_1h_3=R(a,b,c)-27\binom a3\binom b3\binom c3,\qquad R(a,b,c)\ge0.
$$

Thus every index is log-concave when at least one of $a,b,c$ is at most two.
The scripts below provide independent checks and the expanded polynomial.

## Reproduce

Use Python 3.12 with its standard library and assertions enabled. Run from the repository root.

~~~sh
python code/defect_two_phi.py
python verify.py
python code/low_defect_certificates.py
python code/block_central_descent_verify.py
~~~

The first command regenerates [116 integer coefficients](evidence/data/defect_two_phi.json) for the degree-nine symmetric polynomial $\Phi=144(h_2^2-h_1h_3)$ and checks the diagonal specialization. Each exponent triple is ordered as $(a,b,c)$. The next command independently checks all 343 triples in $[1,7]^3$ and prints the table above.

## Why the count works

The dual has four parallel classes of sizes $a,b,c,1$. A selection meeting $k$ classes has rank $\min(k,3)$. It is cyclic if all four classes occur or if every occupied class contributes at least two elements. Weight each occupancy vector by the product of its binomial multiplicities. Sorting by size minus rank gives $h_d$, the Whitney numbers of the second kind in reverse order. To reach defect at most three, a selection needs at most six elements.

## Scope

The working manuscript argues that only defect two can fail. Its proof uses ratio comparisons and blockwise compensation. The last two scripts check low-defect coefficient signs and finite block identities. A negative individual block at defect three explains why the low-defect calculation matters. The general Lean proof is maintained in the linked four-path repository.

See the [diagonal Lean project](https://github.com/AlanAkillove/theta-nnn-one-lean). AI tools assisted the research and preparation of these examples.

[Theta matroids series](https://github.com/AlanAkillove/theta-matroids) · [Shared definitions and counting formula](https://github.com/AlanAkillove/theta-matroids/blob/main/MATHEMATICS.md)

## Why seven values per variable suffice

Choosing $j$ elements in one class contributes a binomial coefficient of degree $j$ in that class size. The $j-1$ extra parallel elements already contribute that much nullity, so $j\le d+1$. Thus $h_2^2$ and $h_1h_3$ each have degree at most six in **each variable**. The script checks this bound on the stored polynomial too.

Fix two grid coordinates. The difference between the stored polynomial and $144\Delta_2$ has seven roots in the remaining variable and degree at most six. It vanishes identically in that variable. Repeat for the other two coordinates to obtain the identity everywhere. This argument certifies the formula only. Sign estimates at other defects require separate proofs.
