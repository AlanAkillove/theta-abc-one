# Reproduce the historical calculations

[Current proof and three-count test](README.md)

These scripts preserve an earlier polynomial expansion and a different
block decomposition. A negative entry of an intermediate table has no
implication for the sign of a complete labelled union. The structural
proof uses neither these tables nor the interpolation argument.

## Reproduce

Use Python 3.12 with its standard library and assertions enabled. Run from the repository root.

~~~sh
python code/defect_two_phi.py
python verify.py
python code/low_defect_certificates.py
python code/block_central_descent_verify.py
~~~

The first command regenerates [116 integer coefficients](evidence/data/defect_two_phi.json) for the degree-nine symmetric polynomial $\Phi=144(h_2^2-h_1h_3)$ and checks the diagonal specialization. Each exponent triple is ordered as $(a,b,c)$. The next command independently checks all 343 triples in $[1,7]^3$ and prints the table above.

## Why seven values per variable suffice

Choosing $j$ elements in one class contributes a binomial coefficient of degree $j$ in that class size. The $j-1$ extra parallel elements already contribute that much nullity, so $j\le d+1$. Thus $h_2^2$ and $h_1h_3$ each have degree at most six in **each variable**. The script checks this bound on the stored polynomial too.

Fix two grid coordinates. The difference between the stored polynomial and $144\Delta_2$ has seven roots in the remaining variable and degree at most six. It vanishes identically in that variable. Repeat for the other two coordinates to obtain the identity everywhere. This argument certifies the formula only. Sign estimates at other defects require separate proofs.
