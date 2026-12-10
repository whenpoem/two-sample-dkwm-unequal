import math, sys, time, os
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import scan

def job(args):
    m, n = args
    t0 = time.time()
    r2 = scan(m, n, math.log(2), 8.0, "two")
    r1 = scan(m, n, 0.05, 8.0, "one")
    # one-sided restricted to T>=1 (where the internal one-sided claims live)
    r1b = scan(m, n, 1.0, 8.0, "one")
    return (m, n, r2["worst_pt"], r2["worst_bracket"], r2["arg"][1][3] if r2["arg"] else None,
            r1b["worst_pt"], r1b["worst_bracket"], r1b["arg"][1][3] if r1b["arg"] else None,
            r1["worst_pt"], r1["arg"][1][3] if r1["arg"] else None, time.time() - t0)

if __name__ == "__main__":
    ms = [201, 220, 245, 246, 300, 301, 350, 400, 401, 500, 600, 728, 729, 800, 1000]
    pairs = []
    for m in ms:
        ns = {m + 1, m + 2, m + 3, m + 5, (3 * m) // 2, (3 * m) // 2 + 1, (5 * m) // 3,
              2 * m - 1, 2 * m, 2 * m + 1, (5 * m) // 2, 3 * m, 4 * m - 1, 4 * m, 4 * m + 1}
        if m <= 400:
            ns |= {6 * m, 10 * m}
        for n in sorted(ns):
            if n > m:
                pairs.append((m, n))
    pairs.sort(key=lambda t: -t[0] * t[1])
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "survey1.tsv")
    with Pool(max(1, os.cpu_count() - 1)) as pool, open(out, "w", encoding="utf-8") as f:
        f.write("m\tn\tr2_pt\tr2_br\tT2\tr1_T>=1_pt\tr1_T>=1_br\tT1\tr1_all_pt\tT1all\tsec\n")
        for res in pool.imap_unordered(job, pairs):
            f.write("\t".join(f"{x:.6f}" if isinstance(x, float) else str(x) for x in res) + "\n")
            f.flush()
    print("done", len(pairs))
