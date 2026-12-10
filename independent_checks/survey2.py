"""Spot checks at large sizes / unbalanced ratios (analytic regions).
For each (m,n) and each target T, evaluate the lattice cell whose real-d range
contains T, i.e. c = g*ceil(mn d/g); report ratio of tail to bound at the
*worst* d in that cell intersected with d<=d(T)... here simply evaluate at T itself:
event D>=d(T) has threshold c, bound evaluated at T (the exact real threshold).
"""
import math, sys, time, os
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import tails

TS = [0.75, 0.9, 1.0, 1.1, 1.3, 1.6, 2.0, 2.5, 3.0, 3.6, 4.5]

def job(args):
    m, n, T = args
    N = m + n; g = math.gcd(m, n); mn = m * n
    d = math.sqrt(T * N / (2.0 * mn))
    c = g * math.ceil(mn * d / g - 1e-12)
    t0 = time.time()
    p2, pu, pl = tails(m, n, c)
    return (m, n, T, p2 / (2 * math.exp(-T)), max(pu, pl) / math.exp(-T), abs(pu - pl), time.time() - t0)

if __name__ == "__main__":
    pairs = []
    for m in (401, 450, 550, 650, 728):
        for k in (6, 10, 25):
            pairs.append((m, k * m + 1))
            pairs.append((m, k * m))
    for m in (729, 1500, 3000):
        for n in (m + 1, (3 * m) // 2, (3 * m) // 2 + 1, 2 * m, 2 * m + 1, 3 * m, 5 * m):
            pairs.append((m, n))
    for m in (5000,):
        for n in (5001, 7500, 10000, 10001, 45000, 45001):
            pairs.append((m, n))
    for m in (15000,):
        for n in (15001, 22500, 22501, 30000, 30001, 45000):
            pairs.append((m, n))
    jobs = [(m, n, T) for (m, n) in pairs for T in TS]
    jobs.sort(key=lambda t: -t[0] * t[1])
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "survey2.tsv")
    with Pool(max(1, os.cpu_count() - 1)) as pool, open(out, "w", encoding="utf-8") as f:
        f.write("m\tn\tT\tr2\tr1\t|up-low|\tsec\n")
        for res in pool.imap_unordered(job, jobs):
            f.write("\t".join(f"{x:.6g}" if isinstance(x, float) else str(x) for x in res) + "\n")
            f.flush()
    print("done", len(jobs))
