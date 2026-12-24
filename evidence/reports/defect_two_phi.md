# Defect-Two Polynomial

For \(H=A+yC\), define
\[
\Delta_2(a,b,c)=h_2^2-h_1h_3.
\]
The generated polynomial is
\[
\Phi(a,b,c)=144\Delta_2(a,b,c).
\]

It has `116` monomial terms and total degree `9`.

A LaTeX expansion is:

\[
\begin{aligned}
\Phi(a,b,c)={}&
-18a^3b^3c^3 + 9b^4c^4 + 24ab^3c^4 + 24ab^4c^3 + 21a^2b^2c^4 + 90a^2b^3c^3 + 21a^2b^4c^2 + 24a^3bc^4 + 90a^3b^2c^3 + 90a^3b^3c^2 + 24a^3b^4c + 9a^4c^4 + 24a^4bc^3 + 21a^4b^2c^2 + 24a^4b^3c + 9a^4b^4 + 6b^2c^5 - 24b^3c^4 - 24b^4c^3 + 6b^5c^2 + 6abc^5 - 27ab^2c^4 - 132ab^3c^3 - 27ab^4c^2 + 6ab^5c + 6a^2c^5 - 27a^2bc^4 - 198a^2b^2c^3 - 198a^2b^3c^2 - 27a^2b^4c + 6a^2b^5 - 24a^3c^4 - 132a^3bc^3 - 198a^3b^2c^2 - 132a^3b^3c - 24a^3b^4 - 24a^4c^3 - 27a^4bc^2 - 27a^4b^2c - 24a^4b^3 + 6a^5c^2 + 6a^5bc + 6a^5b^2 + c^6 - 6bc^5 + 68b^3c^3 - 6b^5c + b^6 - 6ac^5 - 15abc^4 + 132ab^2c^3 + 132ab^3c^2 - 15ab^4c - 6ab^5 + 132a^2bc^3 + 279a^2b^2c^2 + 132a^2b^3c + 68a^3c^3 + 132a^3bc^2 + 132a^3b^2c + 68a^3b^3 - 15a^4bc - 6a^5c - 6a^5b + a^6 - 3c^5 + 15bc^4 - 36b^2c^3 - 36b^3c^2 + 15b^4c - 3b^5 + 15ac^4 - 18abc^3 - 126ab^2c^2 - 18ab^3c + 15ab^4 - 36a^2c^3 - 126a^2bc^2 - 126a^2b^2c - 36a^2b^3 - 36a^3c^2 - 18a^3bc - 36a^3b^2 + 15a^4c + 15a^4b - 3a^5 + c^4 - 8bc^3 + 27b^2c^2 - 8b^3c + b^4 - 8ac^3 + 27abc^2 + 27ab^2c - 8ab^3 + 27a^2c^2 + 27a^2bc + 27a^2b^2 - 8a^3c - 8a^3b + a^4 + 3c^3 + 3bc^2 + 3b^2c + 3b^3 + 3ac^2 + 3ab^2 + 3a^2c + 3a^2b + 3a^3 - 2c^2 - 4bc - 2b^2 - 4ac - 4ab - 2a^2
\end{aligned}
\]

Diagonal check:
\[
\Phi(n,n,n)=9n^2(n-1)\bigl(-2n^6+54n^5-84n^4+49n^3-14n^2-n+2\bigr).
\]