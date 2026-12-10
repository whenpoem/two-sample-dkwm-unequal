"""Exhaustive check on all small unequal pairs 1<=m<n<=NMAX, n>=4, at every lattice height c:
two-sided ratio P(D>=d)/(2exp(-T)) and one-sided ratio max(P(D+>=d),P(D->=d))/exp(-T), d=c/(mn).
Since each tail is constant on ((c-g)/(mn), c/(mn)] and the bound decreases in d, the lattice
heights cover every real threshold.  Usage: python small_pairs.py [NMAX]   (run with NMAX = 100)"""
import math, sys
from engine import tails
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
w2 = w1 = 0.0; a2 = a1 = None; fails1 = []; fails2 = []; pairs = 0
for n in range(4, nmax + 1):
    for m in range(1, n):
        pairs += 1
        g = math.gcd(m, n); N = m + n
        for c in range(g, m * n + 1, g):
            T = 2.0 * c * c / (N * m * n)
            two, up, lo = tails(m, n, c)
            r2 = two / (2.0 * math.exp(-T)); r1 = max(up, lo) / math.exp(-T)
            if r2 > w2: w2, a2 = r2, (m, n, c, round(T, 6))
            if r1 > w1: w1, a1 = r1, (m, n, c, round(T, 6))
            if r2 > 1: fails2.append((m, n, c, round(T, 4), round(r2, 6)))
            if r1 > 1: fails1.append((m, n, c, round(T, 4), round(r1, 6)))
print(f"pairs 1<=m<n<={nmax}, n>=4: {pairs}")
print(f"max two-sided ratio {w2:.6f} at (m,n,c,T)={a2}; violations {len(fails2)} {fails2[:10]}")
print(f"max one-sided ratio {w1:.6f} at (m,n,c,T)={a1}; violations {len(fails1)} {fails1[:10]}")
