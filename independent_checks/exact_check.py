"""Compare the binary64 engine with exact rational tails on small pairs.

For every pair 1 <= m < n <= NMAX and every lattice height c (a multiple of
g = gcd(m, n) between g and mn), the two-sided, upper and lower tails are
computed by the engine and by the same recursion in exact fractions.
Prints the largest relative difference.  Usage: python exact_check.py [NMAX]
"""
import math
import sys
from fractions import Fraction

from engine import tails


def exact_tails(m, n, c):
    K2 = [[Fraction(0)] * (n + 1) for _ in range(m + 1)]
    KU = [[Fraction(0)] * (n + 1) for _ in range(m + 1)]
    KL = [[Fraction(0)] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            k = n * i - m * j
            if i == 0 and j == 0:
                continue
            out2 = abs(k) >= c; outu = k >= c; outl = k <= -c
            def rec(K):
                s = Fraction(0)
                if i > 0:
                    s += i * K[i - 1][j]
                if j > 0:
                    s += j * K[i][j - 1]
                return s / (i + j)
            K2[i][j] = Fraction(1) if out2 else rec(K2)
            KU[i][j] = Fraction(1) if outu else rec(KU)
            KL[i][j] = Fraction(1) if outl else rec(KL)
    return K2[m][n], KU[m][n], KL[m][n]


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    worst = 0.0; arg = None; cases = 0
    for n in range(2, nmax + 1):
        for m in range(1, n):
            g = math.gcd(m, n)
            for c in range(g, m * n + 1, g):
                ex = exact_tails(m, n, c)
                fl = tails(m, n, c)
                for e, f in zip(ex, fl):
                    if e > 0:
                        r = abs(float((Fraction(f) - e) / e))
                        if r > worst:
                            worst, arg = r, (m, n, c)
                    elif f != 0:
                        worst, arg = math.inf, (m, n, c)
                cases += 1
    print(f"pairs 1<=m<n<={nmax}, heights {cases}, max relative difference {worst:.3e} at (m,n,c)={arg}")


if __name__ == "__main__":
    main()
