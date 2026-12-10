# Independent checks

These programs were written without using code from the archive. They test the statement of the theorem and two of its general lemmas numerically, and they re-run or perturb selected certificates. The scans and random tests are tests, not certificates: the scans use binary64 arithmetic, and the random tests cover finitely many instances.

| File | Purpose | Output |
|---|---|---|
| `engine.py` | Exact lattice recursion for the two-sided and both one-sided exit probabilities at every lattice height, `Psi(i,j) = [i Psi(i-1,j) + j Psi(i,j-1)]/(i+j)`, compiled with numba; adaptive scan over real thresholds in which every real threshold between two evaluated heights is covered by comparing the tail at the left height with the target at the right height. | used by the scripts below |
| `exact_check.py` | Compares `engine.py` with the same recursion in exact fractions for all pairs `1 <= m < n <= 16` at every lattice height. | `exact_check.out` |
| `m100.py` | `n = 2m` for `m` in {50, 100, 150, 200}, full scans. | `m100.out` |
| `survey1.py` | 241 pairs: 15 values of `m` between 201 and 1000 near the cut points of the partition, 15–17 ratios each. Two-sided ratio over `T` in `[log 2, 8]`, one-sided ratio over `T` in `[0.05, 8]` and over `T` in `[1, 8]`. | `survey1.tsv` |
| `survey2.py` | 63 pairs with `m` in {401, 450, 550, 650, 728, 729, 1500, 3000, 5000, 15000} and `n` up to `25m+1`, at eleven sampled thresholds `T` in `[0.75, 4.5]`. | `survey2.tsv`, `survey2.out` |
| `small_pairs.py` | Every unequal pair with `n <= 100` and `n >= 4`, every lattice height: two-sided and one-sided ratios. | `small_pairs.out` |
| `thinning_test.py` | Random test of the two transfer inequalities of the thinning proposition and of its case `s = infinity` (`m <= 80`, `r <= 400`, `n` up to `30r` in the unbounded case). Run with seeds 1, 2, 3 and 4000 instances each. The second output line of each run restricts to the nontrivial instances, `n > r` with right side below one. | `thinning_test.out` |
| `e0_test.py` | Random test, with mpmath at 50 significant digits, of the lower bound `log[sqrt(2 pi omega) P_p(X_N = m)] + w h - N K >= 2W + log E0` quoted after the change-of-measure lemma; 5000 instances in the domain where `GAP` uses it and 5000 in a wider domain. Run with seed 1. | `e0_test.out` |
| `verify_bundle.out` | Output of the archive's `verify_bundle.py`, re-run on 10 December 2026. | |
| `big15_replay.out` | Output of `replay.py` in the `BIG15` package, re-run on 10 December 2026. | |
| `mutate_big15.py` | Mutation test of the `BIG15` middle-band checker. Run inside the unpacked `BIG15` package as `python mutate_big15.py base noO m12000`. | `mutate_big15.out` |
| `big500_cert.out`, `big500_int.out` | Output of the `BIG500` certificate and of its integer-ratio cross-check, re-run on 10 December 2026; identical to the archived logs. | |

Requirements: `engine.py` and the scripts that use it (`exact_check.py`, `m100.py`, the surveys, `small_pairs.py`, `thinning_test.py`) need Python 3.11 or later with numba and NumPy; `e0_test.py` needs mpmath. They were run in a Python 3.11 environment with these packages. The archive's own scripts (`verify_bundle.py`, `replay.py`, `certificate.py`) and `mutate_big15.py` need only the Python standard library and were run with Python 3.14.

Main results. The largest two-sided ratio `P(D >= d) / (2 exp(-T))` found for `m >= 50` was 0.9966, at `(m, n) = (15000, 30000)` and `T = 4.5`, the largest sampled threshold; in the full scans it was 0.9900, at `(1000, 2000)` and `T = 2.41`. For each fully scanned `m` the maximum over `n` occurred at `n = 2m`. The calibration values of Wei and Dudley, including the equal-size threshold `n = 458`, are reproduced. The one-sided ratio stayed below 1 at every tested threshold in the scans with `m >= 50`; among all pairs with `n <= 100` it exceeds 1 only at `(2, 4)`, `d = 1/2`, and `(3, 6)`, `d = 1/3`, both with `T < log 2`. The thinning inequalities and the `E0` bound held in every random instance.
