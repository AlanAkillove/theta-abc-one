"""Generate the defect-two polynomial Phi(a,b,c).

For H=A+yC with A=P_a P_b P_c and C=Q_a Q_b Q_c, this script computes

    Delta_2 = h_2^2 - h_1 h_3

as an exact polynomial in a,b,c, clears denominators, and writes

    Phi(a,b,c) = 144 Delta_2(a,b,c).

It also verifies the diagonal specialization against the polynomial from
the symmetric Theta(n,n,n,1) paper.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from low_defect_certificates import (
    Poly,
    add,
    binom_shifted,
    clean,
    const,
    convolve_polyseq,
    integer_clear_denominators,
    mul,
    neg,
    poly_coeff,
    product_sequences,
    scale,
    sub,
)


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "evidence" / "data"
REPORT_DIR = ROOT / "evidence" / "reports"


def P_sequence_variable(var_index: int, max_degree: int) -> list[Poly]:
    seq = [const(0) for _ in range(max_degree + 1)]
    seq[0] = const(1)
    for r in range(1, max_degree + 1):
        seq[r] = binom_shifted(var_index, 0, r + 1)
    return seq


def Q_sequence_variable(var_index: int, max_degree: int) -> list[Poly]:
    return [binom_shifted(var_index, 0, r + 1) for r in range(max_degree + 1)]


def H_coeffs(max_degree: int = 3) -> list[Poly]:
    A = product_sequences([P_sequence_variable(i, max_degree) for i in range(3)])
    C = product_sequences([Q_sequence_variable(i, max_degree) for i in range(3)])
    H = [const(0) for _ in range(max_degree + 1)]
    for d in range(max_degree + 1):
        H[d] = add(poly_coeff(A, d), poly_coeff(C, d - 1))
    return H


def delta2_poly() -> Poly:
    H = H_coeffs(3)
    return sub(mul(H[2], H[2]), mul(H[1], H[3]))


def phi_poly() -> dict[tuple[int, int, int], int]:
    p = scale(delta2_poly(), 144)
    den, ints = integer_clear_denominators(p)
    if den != 1:
        raise AssertionError(f"Phi still has denominator {den}")
    return ints


def eval_poly_int(poly: dict[tuple[int, int, int], int], a: int, b: int, c: int) -> int:
    return sum(coef * (a**i) * (b**j) * (c**k) for (i, j, k), coef in poly.items())


def symmetric_phi_value(n: int) -> int:
    base = -2*n**6 + 54*n**5 - 84*n**4 + 49*n**3 - 14*n**2 - n + 2
    return 9 * n**2 * (n - 1) * base


def monomial_to_latex(exp: tuple[int, int, int]) -> str:
    names = ("a", "b", "c")
    pieces = []
    for name, power in zip(names, exp):
        if power == 0:
            continue
        if power == 1:
            pieces.append(name)
        else:
            pieces.append(f"{name}^{power}")
    return "".join(pieces) or "1"


def polynomial_latex(poly: dict[tuple[int, int, int], int]) -> str:
    items = sorted(poly.items(), key=lambda item: (-sum(item[0]), item[0]))
    parts = []
    for exp, coef in items:
        mono = monomial_to_latex(exp)
        sign = "+" if coef > 0 else "-"
        abscoef = abs(coef)
        if mono == "1":
            term = str(abscoef)
        elif abscoef == 1:
            term = mono
        else:
            term = f"{abscoef}{mono}"
        parts.append((sign, term))
    first_sign, first_term = parts[0]
    out = [first_term if first_sign == "+" else f"-{first_term}"]
    for sign, term in parts[1:]:
        out.append(f" {sign} {term}")
    return "".join(out)


def write_outputs(poly: dict[tuple[int, int, int], int]) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    data = {
        "definition": "Phi(a,b,c)=144*(h_2^2-h_1*h_3)",
        "variables": ["a", "b", "c"],
        "terms": [
            {"exp": list(exp), "coef": coef}
            for exp, coef in sorted(poly.items(), key=lambda item: (-sum(item[0]), item[0]))
        ],
    }
    (DATA_DIR / "defect_two_phi.json").write_text(json.dumps(data, indent=2), encoding="utf-8")

    latex = polynomial_latex(poly)
    report = [
        "# Defect-Two Polynomial",
        "",
        r"For \(H=A+yC\), define",
        r"\[",
        r"\Delta_2(a,b,c)=h_2^2-h_1h_3.",
        r"\]",
        "The generated polynomial is",
        r"\[",
        r"\Phi(a,b,c)=144\Delta_2(a,b,c).",
        r"\]",
        "",
        f"It has `{len(poly)}` monomial terms and total degree `{max(sum(e) for e in poly)}`.",
        "",
        "A LaTeX expansion is:",
        "",
        r"\[",
        r"\begin{aligned}",
        r"\Phi(a,b,c)={}&",
        latex,
        r"\end{aligned}",
        r"\]",
        "",
        "Diagonal check:",
        r"\[",
        r"\Phi(n,n,n)=9n^2(n-1)\bigl(-2n^6+54n^5-84n^4+49n^3-14n^2-n+2\bigr).",
        r"\]",
    ]
    (REPORT_DIR / "defect_two_phi.md").write_text("\n".join(report), encoding="utf-8")


def main() -> None:
    poly = phi_poly()
    for n in range(1, 30):
        lhs = eval_poly_int(poly, n, n, n)
        rhs = symmetric_phi_value(n)
        if lhs != rhs:
            raise AssertionError(("diagonal mismatch", n, lhs, rhs))
    write_outputs(poly)
    print(f"Phi terms: {len(poly)}")
    print(f"Phi total degree: {max(sum(e) for e in poly)}")
    print("Diagonal specialization: ok")
    print(f"Wrote {DATA_DIR / 'defect_two_phi.json'}")
    print(f"Wrote {REPORT_DIR / 'defect_two_phi.md'}")


if __name__ == "__main__":
    main()
