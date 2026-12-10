"""Random test of the normalisation lower bound used with Lemma com.

Claim (GAP proof.tex, Section 1; derived in the half-threshold manuscript):
  log[ sqrt(2 pi omega) P_p(X_N = m) ] + w h - N K  >=  2W + log E0,
  log E0 = W (d^2/3 + 2 d^4/15) - min{ q/(6 omega), 1/(12 omega) - P/(12 omega + P) },
with p = m/N, q = n/N, P = pq, omega = mn/N, W = T/2 = omega d^2, h = omega d,
w = 4 atanh d, b = (e^{pw}-1)/(e^w-1), a = e^{qw} b, K = KL(p || a).

Evaluated with mpmath at 50 significant digits.  Usage:
  python e0_test.py [seed] [count]
Prints the number of instances in each domain and the smallest slack
(left side minus right side); a negative slack would be a counterexample.
"""
import random
import sys

import mpmath as mp

mp.mp.dps = 50


def slack(m, n, d):
    m = mp.mpf(m); n = mp.mpf(n); d = mp.mpf(d)
    N = m + n; p = m / N; q = n / N; P = p * q
    om = m * n / N; W = om * d * d; h = om * d
    w = 4 * mp.atanh(d)
    b = mp.expm1(p * w) / mp.expm1(w)
    a = mp.exp(q * w) * b
    K = p * mp.log(p / a) + q * mp.log(q / (1 - a))
    logpmf = mp.loggamma(N + 1) - mp.loggamma(m + 1) - mp.loggamma(n + 1) + m * mp.log(p) + n * mp.log(q)
    lhs = mp.log(mp.sqrt(2 * mp.pi * om)) + logpmf + w * h - N * K
    logE0 = W * (d * d / 3 + 2 * d ** 4 / 15) - min(q / (6 * om), 1 / (12 * om) - P / (12 * om + P))
    return lhs - (2 * W + logE0)


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 2500
    rng = random.Random(seed)
    domains = {
        # the domain where GAP uses the bound
        "GAP: 401<=m<=728, p<=2/5, 1<=T<=2": lambda: gap_case(rng),
        # a wider domain: all unequal pairs with m<=20000, n<=60m, T in [0.7, 12], d<1/2
        "wide: 1<=m<=20000, m<n<=60m, 0.7<=T<=12, d<1/2": lambda: wide_case(rng),
    }
    for name, gen in domains.items():
        worst = None; arg = None; k = 0
        while k < count:
            c = gen()
            if c is None:
                continue
            m, n, d = c
            s = slack(m, n, d)
            k += 1
            if worst is None or s < worst:
                worst, arg = s, (m, n, d)
        print(f"{name}: instances {k}, min slack {mp.nstr(worst, 8)} at m={arg[0]}, n={arg[1]}, d={mp.nstr(mp.mpf(arg[2]), 8)}")


def gap_case(rng):
    m = rng.randint(401, 728)
    n = rng.randint(m + 1, 40 * m)
    if 5 * m > 2 * (m + n):  # p > 2/5
        return None
    T = rng.uniform(1.0, 2.0)
    om = m * n / (m + n)
    return m, n, (T / (2 * om)) ** 0.5


def wide_case(rng):
    m = int(round(10 ** rng.uniform(0, 4.30103)))
    m = max(1, min(m, 20000))
    n = rng.randint(m + 1, 60 * m + 1)
    if n < 4:
        return None
    T = rng.uniform(0.7, 12.0)
    om = m * n / (m + n)
    d = (T / (2 * om)) ** 0.5
    if d >= 0.5:
        return None
    return m, n, d


if __name__ == "__main__":
    main()
