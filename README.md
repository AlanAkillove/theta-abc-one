# Three paths and one direct edge

**Study II** · [Two-page proof](https://github.com/AlanAkillove/theta-u34/blob/52e97c8/paper/DirectEdge.pdf) · [Lean obstruction identity](https://github.com/AlanAkillove/theta-u34/blob/52e97c8/formalization/Obstruction.lean) · [Series overview](https://github.com/AlanAkillove/theta-matroids)

In $\Theta(a,b,c,1)$ the three long paths can vary independently.
Let $h_k$ count the flats of corank $k$ in the graphic matroid.
**Only corank two can fail.** The following identity explains where
a negative sign can come from.

$$
h_2^2-h_1h_3=R(a,b,c)-27\binom a3\binom b3\binom c3,\qquad R(a,b,c)\ge0.
$$

## Where the loss comes from

Complement two flats and hold their labelled union fixed. Its direct
edge class is empty or a singleton. The [chain argument](https://github.com/AlanAkillove/theta-u34/blob/52e97c8/formalization/CHAINS.md)
shows that the only union contributing a deficit has class sizes $(3,3,3,1)$.

The side containing the direct edge chooses one label in each triple.
Its partner must take the other two. The nullities are one and three.
There are $3^3$ ways to make those choices and no pairs with nullities
two and two. Selecting the triples gives the three binomial factors.
All other unions contribute to $R$. If any of $a,b,c$ is at most two,
the loss vanishes and every inequality holds.

## Try one example

The [three-count calculation](direct_edge.py) uses Python's standard
library. It evaluates the binomial expressions on page 2 of the proof.

~~~sh
python direct_edge.py 25 26 26
~~~

~~~text
h1 h2 h3 = 17850 933425 49120475
gap = 414277751875 - 419796000000 = -5518248125
Only corank two fails.
~~~

The negative sign persists after shortening one path of
[Larson's example](https://arxiv.org/abs/2607.02208). This 78-edge example
also appears in [Divoux, Larson, Lowen and Wang, Example 2.2](https://arxiv.org/pdf/2608.07342#page=5).
No minimality claim is made.

## Proof and independent checks

The [shared Lean workflow](.github/workflows/four-path.yml) checks the
[direct-edge theorem and counts](https://github.com/AlanAkillove/theta-u34/blob/52e97c8/formalization/DirectEdge.lean)
and the obstruction identity at a pinned revision. To repeat it, run
the [core build](https://github.com/AlanAkillove/theta-u34/blob/52e97c8/PROOF.md).
The [historical polynomial and finite checks](CHECKS.md) are separate.
The above proof has no interpolation step.

[Study I · Why 26?](https://github.com/AlanAkillove/theta-nnn-one-lean) ·
[Study III · Four arbitrary lengths](https://github.com/AlanAkillove/theta-u34)

Jianqiu Zheng · Research draft. OpenAI's GPT series assisted with proof
development, Lean formalization, verification and writing.
