import math, random, sys
from engine import tails
def q(m, r, t):
    if t <= 0: return 1.0
    if t > 1: return 0.0
    g = math.gcd(m, r); c = g * math.ceil(m * r * t / g - 1e-12)
    c = max(c, g)
    return tails(m, r, c)[0]
def P(m, n, d):
    g = math.gcd(m, n); c = g * math.ceil(m * n * d / g - 1e-12); c = max(c, g)
    return tails(m, n, c)[0]
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
pi = 127/128; worst_u = worst_v = worst_inf = 0; cnt = 0
# nt_*: largest ratio over nontrivial cases (n > r and right side < 1)
nt_u = nt_v = nt_inf = 0; nt_cnt = 0
def ratio(l, r):
    return l / r if r > 0 else (math.inf if l > 0 else 0)
for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 4000):
    m = random.randint(1, 80); r = random.randint(m + 1, 400)
    if random.random() < 0.3:   # infinite slab
        n = random.randint(r, 30 * r); z = math.ceil(math.sqrt(49 * r / 20))
        while 20 * z * z < 49 * r: z += 1
        d = random.choice([random.uniform(0, 1), random.uniform(0, 0.4), (random.randint(1, m*n))/(m*n)])
        if d <= 0: continue
        lhs = P(m, n, d); rhs = min(1.0, q(m, r, max(0.0, d - z / r)) / pi)
        worst_inf = max(worst_inf, ratio(lhs, rhs)); cnt += 1
        if n > r and rhs < 1:
            nt_inf = max(nt_inf, ratio(lhs, rhs)); nt_cnt += 1
        continue
    s = random.randint(r, 3 * r); n = random.randint(r, s); h = s - r; bs = min(r, h)
    z = 0
    while 20 * z * z < 49 * bs: z += 1
    d = random.choice([random.uniform(0, 1), random.uniform(0, 0.4), (random.randint(1, m*n))/(m*n)])
    if d <= 0: continue
    lhs = P(m, n, d)
    u = max(0.0, 1 - s * (1 - d) / r); v = max(0.0, 1 - s * (1 - d) / r, d - z / r)
    ru = q(m, r, u); rv = min(1.0, q(m, r, v) / pi)
    worst_u = max(worst_u, lhs / ru if ru > 0 else (math.inf if lhs > 0 else 0))
    worst_v = max(worst_v, lhs / rv if rv > 0 else (math.inf if lhs > 0 else 0)); cnt += 1
    if n > r:
        if ru < 1:
            nt_u = max(nt_u, ratio(lhs, ru))
        if rv < 1:
            nt_v = max(nt_v, ratio(lhs, rv))
        if ru < 1 or rv < 1:
            nt_cnt += 1
print("cases", cnt, "max lhs/rhs  rule-u:", worst_u, " rule-v:", worst_v, " infinite slab:", worst_inf)
print("  nontrivial cases (n>r, right side<1):", nt_cnt, " max ratio rule-u:", round(nt_u, 6), " rule-v:", round(nt_v, 6), " infinite slab:", round(nt_inf, 6))
