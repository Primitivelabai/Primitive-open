#!/usr/bin/env python3
"""Golden row clock x' = 3x - y, as the matrix M = [[3,-1],[1,0]], det 1.

Reproduces the element clock-order table and measures how rare calcium's
lifting signature is. Dependency-free; no model involved.
    python3 -I clock_orders.py
"""
from math import gcd
from collections import Counter


def matord(m):
    """Least k > 0 with M^k congruent to I mod m."""
    if m == 1:
        return 1
    I = (1, 0, 0, 1)
    M = (3 % m, (-1) % m, 1 % m, 0)

    def mul(A, B):
        return ((A[0] * B[0] + A[1] * B[2]) % m, (A[0] * B[1] + A[1] * B[3]) % m,
                (A[2] * B[0] + A[3] * B[2]) % m, (A[2] * B[1] + A[3] * B[3]) % m)

    C, k = M, 1
    while C != I:
        C = mul(C, M)
        k += 1
    return k


ELEMENTS = {'S': 16, 'Cl': 17, 'Ar': 18, 'K': 19, 'Ca': 20, 'Xe': 54, '666': 666}
PINNED = {'S': (12, 192), 'Cl': (18, 306), 'Ar': (12, 108), 'K': (9, 171),
          'Ca': (30, 300), 'Xe': (36, 972), '666': (228, 75924)}


def table():
    print(f"{'el':5}{'m':>5}{'ord m':>8}{'ord m^2':>10}{'ratio':>8}  matches pinned")
    ok = True
    for e, m in ELEMENTS.items():
        a, b = matord(m), matord(m * m)
        hit = (a, b) == PINNED[e]
        ok &= hit
        print(f"{e:5}{m:>5}{a:>8}{b:>10}{b / a:>8.4g}  {hit}")
    return ok


def classify(limit=1000):
    """full: ratio == m. half: ratio == m/2. Split half by the 2^1 stall."""
    c, stalled, other = Counter(), [], []
    for m in range(2, limit + 1):
        a, b = matord(m), matord(m * m)
        r = b // a if b % a == 0 else None
        if r == m:
            c['full'] += 1
        elif r is not None and r * 2 == m:
            c['half'] += 1
            (stalled if m % 4 == 2 else other).append(m)
        else:
            c['other'] += 1
    return c, stalled, other


if __name__ == '__main__':
    assert matord(2) == 3 and matord(4) == 3, "the 2 -> 4 stall is the mechanism"
    all_ok = table()
    print(f"\nall seven pinned pairs reproduce: {all_ok}")
    c, stalled, other = classify(1000)
    n = 999
    print(f"\nm = 2..1000, lifting ratio ord(m^2)/ord(m):")
    for k in ('full', 'half', 'other'):
        print(f"  {k:6} {c[k]:4}  {c[k] / n:6.2%}")
    print(f"\nhalf by the 2^1 stall (m = 2 mod 4): {len(stalled)}")
    print(f"half by another route:               {len(other)}  {len(other) / n:.2%}")
    print(f"  first ten: {other[:10]}")
    print(f"\ncalcium (20) in the non-stall half class: {20 in other}")
    print(f"calcium is its smallest member:           {other[0] == 20}")
    print(f"sulfur (16) is full ratio:                {matord(256) // matord(16) == 16}")
    print(f"666 is in the stalled class:              {666 % 4 == 2}")
