"""Three flat counts decide ordinary log-concavity for Theta(a,b,c,1)."""
import argparse
from math import comb


def first_three(a, b, c):
    """Counts by corank, with zero padding if the graph has small rank."""
    if any(type(n) is not int or n < 1 for n in (a, b, c)):
        raise ValueError("Expected three positive integer lengths")
    x, y, z = (comb(n, 2) for n in (a, b, c))
    u, v, w = (comb(n, 3) for n in (a, b, c))
    # Consecutive lines separate contributions without and with the direct edge.
    h1 = x + y + z + a*b*c
    h2 = (u + v + w + x*y + x*z + y*z
          + x*b*c + y*a*c + z*a*b)
    h3 = (comb(a, 4) + comb(b, 4) + comb(c, 4)
          + x*(v+w) + y*(u+w) + z*(u+v) + x*y*z
          + u*b*c + v*a*c + w*a*b + a*y*z + b*x*z + c*x*y)
    return h1, h2, h3


def explain(a, b, c):
    """Return the exact gap, nonnegative remainder and unsigned loss."""
    h1, h2, h3 = first_three(a, b, c)
    gap = h2**2 - h1*h3
    loss = 27*comb(a, 3)*comb(b, 3)*comb(c, 3)
    return gap, gap + loss, loss


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lengths", type=int, nargs=3, metavar="LENGTH")
    args = parser.parse_args()
    if min(args.lengths) < 1:
        parser.error("all path lengths must be positive")
    gap, remainder, loss = explain(*args.lengths)
    print("h1 h2 h3 =", *first_three(*args.lengths))
    print(f"gap = {remainder} - {loss} = {gap}")
    print("Only corank two fails." if gap < 0 else "All interior inequalities hold.")
