"""Independent exact-recurrence engine for two-sample KS tails.

Sample sizes m<n, N=m+n.  State (i,j): i symbols from sample 1 (size m),
j from sample 2.  k(i,j) = n*i - m*j, so F_m - G_n = k/(mn) at that prefix.
Under H0 the label word is uniform among C(N,m) words.
K(i,j) = P(uniform word with i a's, j b's has exited the corridor)
       = [i K(i-1,j) + j K(i,j-1)]/(i+j) inside, 1 outside.
Events (non-strict):  two-sided  max|k| >= c ; upper  max k >= c ; lower  min k <= -c.
For real d with (c-g)/(mn) < d <= c/(mn) the event D>=d equals max|k|>=c,
so the worst bound inside that cell is at d=c/(mn), T = 2c^2/(N m n).
Written from scratch; does not use any code from the proof bundle.
"""
import math
import numpy as np
from numba import njit


@njit(cache=True)
def tails(m, n, c):
    # returns (P_two, P_up, P_low) for integer threshold c>0 on k
    two_prev = np.zeros(n + 1)
    up_prev = np.zeros(n + 1)
    lo_prev = np.zeros(n + 1)
    two_cur = np.zeros(n + 1)
    up_cur = np.zeros(n + 1)
    lo_cur = np.zeros(n + 1)
    for i in range(m + 1):
        for j in range(n + 1):
            k = n * i - m * j
            if i == 0 and j == 0:
                two_cur[0] = 0.0
                up_cur[0] = 0.0
                lo_cur[0] = 0.0
                continue
            s = i + j
            # two-sided
            if k >= c or -k >= c:
                two_cur[j] = 1.0
            else:
                a = two_prev[j] if i > 0 else 0.0
                b = two_cur[j - 1] if j > 0 else 0.0
                two_cur[j] = (i * a + j * b) / s
            if k >= c:
                up_cur[j] = 1.0
            else:
                a = up_prev[j] if i > 0 else 0.0
                b = up_cur[j - 1] if j > 0 else 0.0
                up_cur[j] = (i * a + j * b) / s
            if -k >= c:
                lo_cur[j] = 1.0
            else:
                a = lo_prev[j] if i > 0 else 0.0
                b = lo_cur[j - 1] if j > 0 else 0.0
                lo_cur[j] = (i * a + j * b) / s
        for j in range(n + 1):
            two_prev[j] = two_cur[j]
            up_prev[j] = up_cur[j]
            lo_prev[j] = lo_cur[j]
    return two_prev[n], up_prev[n], lo_prev[n]


def Tof(m, n, c):
    N = m + n
    return 2.0 * c * c / (N * m * n)


def scan(m, n, Ta, Tb, mode="two", safety=0.5, maxeval=10**7):
    """Adaptive scan of every real threshold with Ta<=T<=Tb.
    mode 'two': ratio P_two/(2e^-T);  'one': ratio max(P_up,P_low)/e^-T.
    Returns dict with the worst ratio at evaluated lattice cells (worst_pt),
    the bracket bound covering all skipped cells (worst_bracket) and counts.
    Cells: c multiple of g; real d in ((c-g)/mn, c/mn] -> same event; worst d = min(c/mn, d_b).
    """
    N = m + n
    g = math.gcd(m, n)
    mn = m * n
    Ta = max(Ta, 1e-12)
    da = math.sqrt(Ta / (2.0 * mn / N))
    db = math.sqrt(Tb / (2.0 * mn / N))
    db = min(db, 1.0)
    if da > 1.0:
        return dict(worst_pt=0.0, worst_bracket=0.0, evals=0, arg=None)
    ca = g * math.ceil(mn * da / g - 1e-12)
    cb = g * math.ceil(mn * db / g - 1e-12)
    ca = max(ca, g)
    cb = min(cb, mn)

    def Tcell(c):
        return min(Tof(m, n, c), Tb)

    def ratio(c):
        p2, pu, pl = tails(m, n, c)
        T = Tcell(c)
        if mode == "two":
            return p2 / (2.0 * math.exp(-T)), (p2, pu, pl, T)
        return max(pu, pl) / math.exp(-T), (p2, pu, pl, T)

    worst_pt, worst_br, arg = 0.0, 0.0, None
    c = ca
    r, info = ratio(c)
    ev = 1
    worst_pt, arg = r, (c, info)
    while c < cb and ev < maxeval:
        T0 = Tcell(c)
        if r >= 1.0:
            step_T = 0.0
        else:
            step_T = safety * (-math.log(max(r, 1e-300)))
        # largest multiple of g with T <= T0+step_T, at least c+g
        Ttarget = T0 + step_T
        ct = g * math.floor(math.sqrt(Ttarget * N * mn / 2.0) / g + 1e-12)
        cnext = max(c + g, min(ct, cb))
        rn, infon = ratio(cnext)
        ev += 1
        if cnext > c + g:
            # skipped cells c+g..cnext-g: P <= P(c), bound >= bound(T(cnext))
            br = r * math.exp(Tcell(cnext) - T0)
            worst_br = max(worst_br, br)
        if rn > worst_pt:
            worst_pt, arg = rn, (cnext, infon)
        c, r = cnext, rn
    return dict(worst_pt=worst_pt, worst_bracket=worst_br, evals=ev, arg=arg)


def exact_tail_fraction(m, n, c, mode="two"):
    """Exact rational tail by integer path counting (slow; for small cases / near ties)."""
    from fractions import Fraction
    prev = [0] * (n + 1)
    for i in range(m + 1):
        cur = [0] * (n + 1)
        for j in range(n + 1):
            k = n * i - m * j
            bad = (abs(k) >= c) if mode == "two" else (k >= c if mode == "up" else -k >= c)
            if bad:
                cur[j] = 0
                continue
            if i == 0 and j == 0:
                cur[j] = 1
                continue
            cur[j] = (prev[j] if i > 0 else 0) + (cur[j - 1] if j > 0 else 0)
        prev = cur
    return 1 - Fraction(prev[n], math.comb(m + n, m))
