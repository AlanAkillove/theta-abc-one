"""Symbolic low-defect certificates for Theta(a,b,c,1).

The script uses a tiny exact multivariate polynomial engine, avoiding any
external CAS dependency.  It currently certifies the positive-coefficient
expansion of the mixed term cross_3 after the shift

    a=x+2, b=y+2, c=z+2.
"""

from __future__ import annotations

from fractions import Fraction
from math import factorial

Monomial = tuple[int, int, int]
Poly = dict[Monomial, Fraction]


def clean(p: Poly) -> Poly:
    return {m: c for m, c in p.items() if c}


def const(c: int | Fraction) -> Poly:
    c = Fraction(c)
    return {} if c == 0 else {(0, 0, 0): c}


def var(i: int) -> Poly:
    exp = [0, 0, 0]
    exp[i] = 1
    return {tuple(exp): Fraction(1)}


def add(p: Poly, q: Poly) -> Poly:
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, Fraction(0)) + c
    return clean(out)


def neg(p: Poly) -> Poly:
    return {m: -c for m, c in p.items()}


def sub(p: Poly, q: Poly) -> Poly:
    return add(p, neg(q))


def mul(p: Poly, q: Poly) -> Poly:
    out: Poly = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            out[m] = out.get(m, Fraction(0)) + c1 * c2
    return clean(out)


def scale(p: Poly, c: int | Fraction) -> Poly:
    c = Fraction(c)
    return clean({m: c * v for m, v in p.items()})


def binom_shifted(var_index: int, shift: int, k: int) -> Poly:
    if k < 0:
        return {}
    out = const(1)
    x = var(var_index)
    for j in range(k):
        out = mul(out, add(x, const(shift - j)))
    return scale(out, Fraction(1, factorial(k)))


def poly_coeff(poly_list: list[Poly], k: int) -> Poly:
    if k < 0 or k >= len(poly_list):
        return {}
    return poly_list[k]


def convolve_polyseq(a: list[Poly], b: list[Poly]) -> list[Poly]:
    out = [const(0) for _ in range(len(a) + len(b) - 1)]
    for i, p in enumerate(a):
        for j, q in enumerate(b):
            out[i + j] = add(out[i + j], mul(p, q))
    return out


def binom_fixed(n: int, k: int) -> Poly:
    if k < 0 or k > n:
        return const(0)
    from math import comb

    return const(comb(n, k))


def P_sequence(var_index: int, shift: int, max_degree: int) -> list[Poly]:
    seq = [const(0) for _ in range(max_degree + 1)]
    seq[0] = const(1)
    for r in range(1, max_degree + 1):
        seq[r] = binom_shifted(var_index, shift, r + 1)
    return seq


def Q_sequence(var_index: int, shift: int, max_degree: int) -> list[Poly]:
    return [binom_shifted(var_index, shift, r + 1) for r in range(max_degree + 1)]


def P_sequence_fixed(n: int, max_degree: int) -> list[Poly]:
    seq = [const(0) for _ in range(max_degree + 1)]
    seq[0] = const(1)
    for r in range(1, min(n, max_degree + 1)):
        seq[r] = binom_fixed(n, r + 1)
    return seq


def Q_sequence_fixed(n: int, max_degree: int) -> list[Poly]:
    return [binom_fixed(n, r + 1) for r in range(max_degree + 1)]


def product_sequences(seqs: list[list[Poly]]) -> list[Poly]:
    out = [const(1)]
    for seq in seqs:
        out = convolve_polyseq(out, seq)
    return out


def cross_poly(d: int, shifts: tuple[int, int, int], max_degree: int) -> Poly:
    pseqs = [P_sequence(i, shifts[i], max_degree) for i in range(3)]
    qseqs = [Q_sequence(i, shifts[i], max_degree) for i in range(3)]
    A = product_sequences(pseqs)
    C = product_sequences(qseqs)
    return sub(
        sub(
            scale(mul(poly_coeff(A, d), poly_coeff(C, d - 1)), 2),
            mul(poly_coeff(A, d - 1), poly_coeff(C, d)),
        ),
        mul(poly_coeff(A, d + 1), poly_coeff(C, d - 2)),
    )


def gap_poly(d: int, shifts: tuple[int, int, int], max_degree: int) -> Poly:
    pseqs = [P_sequence(i, shifts[i], max_degree) for i in range(3)]
    qseqs = [Q_sequence(i, shifts[i], max_degree) for i in range(3)]
    A = product_sequences(pseqs)
    C = product_sequences(qseqs)
    H = [add(poly_coeff(A, k), poly_coeff(C, k - 1)) for k in range(max_degree + 1)]
    return sub(mul(poly_coeff(H, d), poly_coeff(H, d)), mul(poly_coeff(H, d - 1), poly_coeff(H, d + 1)))


def cross_poly_specs(d: int, specs: tuple[tuple[str, int, int] | tuple[str, int], ...], max_degree: int) -> Poly:
    """Build cross_d from path specs.

    Variable spec: ("var", variable_index, shift), meaning N=x_i+shift.
    Fixed spec: ("fixed", value).
    """
    pseqs: list[list[Poly]] = []
    qseqs: list[list[Poly]] = []
    for spec in specs:
        if spec[0] == "var":
            _, idx, shift = spec
            pseqs.append(P_sequence(idx, shift, max_degree))
            qseqs.append(Q_sequence(idx, shift, max_degree))
        elif spec[0] == "fixed":
            _, value = spec
            pseqs.append(P_sequence_fixed(value, max_degree))
            qseqs.append(Q_sequence_fixed(value, max_degree))
        else:
            raise ValueError(spec)
    A = product_sequences(pseqs)
    C = product_sequences(qseqs)
    return sub(
        sub(
            scale(mul(poly_coeff(A, d), poly_coeff(C, d - 1)), 2),
            mul(poly_coeff(A, d - 1), poly_coeff(C, d)),
        ),
        mul(poly_coeff(A, d + 1), poly_coeff(C, d - 2)),
    )


def integer_clear_denominators(p: Poly) -> tuple[int, dict[Monomial, int]]:
    den = 1
    for c in p.values():
        den = den * c.denominator // gcd(den, c.denominator)
    return den, {m: int(c * den) for m, c in p.items()}


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return abs(a)


def summarize_positive(p: Poly, name: str) -> None:
    den, ints = integer_clear_denominators(p)
    bad = {m: c for m, c in ints.items() if c <= 0}
    print(f"{name}: terms={len(ints)}, denominator={den}, nonpositive={len(bad)}")
    if bad:
        for m, c in sorted(bad.items())[:10]:
            print("  bad", m, c)
        raise AssertionError(f"{name} has nonpositive coefficients")
    leading = sorted(ints.items(), key=lambda item: (-sum(item[0]), item[0]))[:8]
    trailing = sorted(ints.items(), key=lambda item: (sum(item[0]), item[0]))[:8]
    print("  high-degree sample:", leading)
    print("  low-degree sample:", trailing)


def main() -> None:
    delta1_shift_111 = gap_poly(d=1, shifts=(1, 1, 1), max_degree=2)
    summarize_positive(delta1_shift_111, "Delta_1(a=x+1,b=y+1,c=z+1)")
    cross3_shift_222 = cross_poly(d=3, shifts=(2, 2, 2), max_degree=4)
    summarize_positive(cross3_shift_222, "cross_3(a=x+2,b=y+2,c=z+2)")
    cross3_one_boundary = cross_poly_specs(
        d=3,
        specs=(("fixed", 1), ("var", 0, 2), ("var", 1, 2)),
        max_degree=4,
    )
    summarize_positive(cross3_one_boundary, "cross_3(a=1,b=x+2,c=y+2)")
    cross3_two_boundary = cross_poly_specs(
        d=3,
        specs=(("fixed", 1), ("fixed", 1), ("var", 0, 3)),
        max_degree=4,
    )
    summarize_positive(cross3_two_boundary, "cross_3(a=1,b=1,c=x+3)")


if __name__ == "__main__":
    main()
