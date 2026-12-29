"""Independent integer cross-check using class occupancies in the dual."""
import json
from itertools import product
from math import comb, prod
from pathlib import Path

from direct_edge import explain, first_three


def counts(a, b, c):
    sizes = a, b, c, 1
    h = [0] * 4
    for s in product(*(range(min(m, 6) + 1) for m in sizes)):
        k = sum(x > 0 for x in s)
        if k < 4 and 1 in s:
            continue
        d = sum(s) - min(k, 3)
        if d <= 3:
            h[d] += prod(comb(m, x) for m, x in zip(sizes, s))
    return h


def gap(h):
    return h[2]**2 - h[1]*h[3]


if __name__ == "__main__":
    terms = json.loads((Path(__file__).parent / "evidence/data/defect_two_phi.json").read_text())["terms"]
    if not __debug__:
        raise RuntimeError("Run the verifier without -O")
    assert len(terms) == 116
    assert all(type(t["coef"]) is int and len(t["exp"]) == 3 and
               all(type(e) is int and 0 <= e <= 6 for e in t["exp"]) for t in terms)
    assert len({tuple(t["exp"]) for t in terms}) == 116
    assert max(sum(t["exp"]) for t in terms) == 9
    for a, b, c in product(range(1, 8), repeat=3):
        phi = sum(t["coef"] * prod(m**x for m, x in zip((a, b, c), t["exp"])) for t in terms)
        assert phi == 144 * gap(counts(a, b, c)), (a, b, c)
    print("343 triples agree")
    for args in [(25, 25, 25), (26, 26, 26), (25, 26, 26)]:
        h = counts(*args)
        assert tuple(h[1:]) == first_three(*args)
        actual, remainder, loss = explain(*args)
        assert actual == gap(h) == remainder - loss and remainder >= 0
        print(args, h, gap(h))
    assert first_three(1, 1, 1) == (1, 0, 0)
    assert explain(2, 100, 200)[2] == 0
    assert explain(10**25, 10**25, 10**25)[0] < 0
    assert h == [1, 17850, 933425, 49120475] and gap(h) == -5518248125
