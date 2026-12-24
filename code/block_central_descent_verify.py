"""Exact checks for the block central-descent proof.

This script is intentionally small and dependency-free.  It verifies the
coefficient bookkeeping behind the proposed proof of

    A_d C_{d-1} >= A_{d+1} C_{d-2},  d >= 4,

where A=P_a P_b P_c and C=Q_a Q_b Q_c for Theta(a,b,c,1).
"""

from __future__ import annotations

from math import comb


def binom(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return comb(n, k)


def p_coeff(n: int, r: int) -> int:
    if r < 0 or r > n - 1:
        return 0
    if r == 0:
        return 1
    return binom(n, r + 1)


def q_coeff(n: int, s: int) -> int:
    if s < 0 or s > n - 1:
        return 0
    return binom(n, s + 1)


def convolve(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def coeff(poly: list[int], k: int) -> int:
    if k < 0 or k >= len(poly):
        return 0
    return poly[k]


def local_poly(n: int, t: int) -> list[int]:
    return [p_coeff(n, r) * q_coeff(n, t - r) for r in range(t + 1)]


def block_poly(ns: tuple[int, int, int], ts: tuple[int, int, int]) -> list[int]:
    poly = [1]
    for n, t in zip(ns, ts):
        poly = convolve(poly, local_poly(n, t))
    return poly


def block_diff(ns: tuple[int, int, int], ts: tuple[int, int, int], d: int) -> int:
    poly = block_poly(ns, ts)
    return coeff(poly, d) - coeff(poly, d + 1)


def compositions(total: int, parts: int):
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def P_poly(n: int) -> list[int]:
    return [p_coeff(n, r) for r in range(n)]


def Q_poly(n: int) -> list[int]:
    return [q_coeff(n, r) for r in range(n)]


def product_poly(polys: list[list[int]]) -> list[int]:
    out = [1]
    for poly in polys:
        out = convolve(out, poly)
    return out


def xi_plus_direct(ns: tuple[int, int, int], d: int) -> int:
    a = product_poly([P_poly(n) for n in ns])
    c = product_poly([Q_poly(n) for n in ns])
    return coeff(a, d) * coeff(c, d - 1) - coeff(a, d + 1) * coeff(c, d - 2)


def xi_plus_by_blocks(ns: tuple[int, int, int], d: int) -> int:
    total = 0
    for ts in compositions(2 * d - 1, 3):
        total += block_diff(ns, ts, d)
    return total


def check_local_decomposition(max_n: int = 14) -> None:
    for n in range(1, max_n + 1):
        for t in range(1, n):
            delta = (n - 1) * binom(n, t + 1)
            w = local_poly(n, t)
            reconstructed = []
            for r in range(t + 1):
                u = binom(n, r + 1) * binom(n, t - r + 1)
                a_r = u - delta
                b_part = delta if 1 <= r <= t else 0
                reconstructed.append(a_r + b_part)
                if a_r < 0:
                    raise AssertionError(("negative a", n, t, r, a_r))
            if reconstructed != w:
                raise AssertionError(("decomposition mismatch", n, t, w, reconstructed))


def check_block_sum_identity(max_n: int = 8, max_d: int = 8) -> None:
    for ns in compositions(0, 3):
        pass
    for a in range(1, max_n + 1):
        for b in range(1, max_n + 1):
            for c in range(1, max_n + 1):
                ns = (a, b, c)
                for d in range(1, max_d + 1):
                    direct = xi_plus_direct(ns, d)
                    by_blocks = xi_plus_by_blocks(ns, d)
                    if direct != by_blocks:
                        raise AssertionError(("block sum mismatch", ns, d, direct, by_blocks))


def check_block_nonnegative(max_n: int = 10, max_d: int = 10) -> None:
    for a in range(1, max_n + 1):
        for b in range(1, max_n + 1):
            for c in range(1, max_n + 1):
                ns = (a, b, c)
                for d in range(4, max_d + 1):
                    for ts in compositions(2 * d - 1, 3):
                        diff = block_diff(ns, ts, d)
                        if diff < 0:
                            raise AssertionError(("negative block", ns, d, ts, diff))


def check_d3_counterexample() -> None:
    ns = (10, 10, 10)
    ts = (1, 2, 2)
    diff = block_diff(ns, ts, 3)
    if diff != -58_218_750:
        raise AssertionError(("unexpected d=3 counterexample value", diff))


def main() -> None:
    check_local_decomposition()
    print("local decomposition: ok")
    check_block_sum_identity()
    print("block sum identity: ok")
    check_block_nonnegative()
    print("block nonnegativity for d>=4 in tested range: ok")
    check_d3_counterexample()
    print("d=3 block counterexample: ok")


if __name__ == "__main__":
    main()

