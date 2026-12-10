# Reproducibility archive: the sharp two-sample DKW inequality for unequal sample sizes

**[Read the 19-page concise proof (PDF)](proof_concise.pdf)**

This repository accompanies the manuscript

> W. Meng, *A computer-assisted proof of the sharp two-sample Dvoretzky–Kiefer–Wolfowitz inequality for unequal sample sizes* (2026).

The manuscript proves the Wei–Dudley conjecture for unequal sizes: if `1 <= m < n` and `n >= 4`, then
`P(D_{m,n} >= d) <= 2 exp(-2 m n d^2 / (m + n))` for every `d >= 0`, where `D_{m,n}` is the two-sample Kolmogorov–Smirnov distance. The proof is assembled from seventeen component lemmas. Their code, certificate tables and run logs are in this repository. The manuscript states which of these checks have been re-executed independently and which have not.

## Contents

| Path | Content |
|---|---|
| `archive/Wei_Dudley_unequal_DKWM_master_review_20261209.zip` | The complete assembly archive, unchanged. It contains every component package (`originals/`), four alternative or audit packages (`alternates/`), the assembly note `master.tex`/`master.pdf`, `CHECKS.md` with replay instructions, `ARTIFACTS.tsv`, and the assembly checker `verify_bundle.py`. |
| [`supplement/supplement_full_version.pdf`](supplement/supplement_full_version.pdf) | The full version of the manuscript (151 pages). It is the submitted text followed by Appendix C, which reproduces the 37 archived component manuscripts S01–S37 unchanged. |
| `COMPONENTS.tsv` | One row per component label used in the manuscript: path inside the archive, size, SHA-256, the manuscripts S01–S37 reproduced in Appendix C of the full version, the file to read first, the replay command, and the scope used in the proof. |
| `independent_checks/` | Programs written independently of the archive to test the theorem numerically and to re-run selected certificates, with their output. See `independent_checks/README.md`. |
| `SHA256SUMS.txt` | Digests of every file in this repository. |

SHA-256 of the archive:

```
13d868c822a628131be30030a45354ba7e52cb1a3fd3c083045aacdccd1a1fcb  Wei_Dudley_unequal_DKWM_master_review_20261209.zip
```

## Checking the archive

The assembly checker needs only Python 3 and its standard library. After unpacking the archive:

```
python -B verify_bundle.py
```

It checks the digests of all 23 top-level packages and their 29 nested archives, assigns each of the 6153 cells induced by the rational cut points of the partition to exactly one of the seven parts, and checks the three exceptional pairs in exact fractions. It does not re-run the arithmetic of the components.

## Replaying the components

Each package under `originals/` contains its own read-me and replay script; `CHECKS.md` and `COMPONENTS.tsv` list the commands. Two kinds of environment are needed.

- Python 3 with the standard library only: `R80`, `BIG15`, `BIG500`, and the exact-fraction parts of several other packages. The certificates of `BIG15` and `BIG500` were re-run on 10 December 2026 and reproduced their archived logs.
- Python 3 and a C++17 compiler with 128-bit integers (`__int128`), no external library: `NEAR350`, `NEAR400`, `HIGH36` and its antecedents, `RATIO32`, `GAP`.
- Linux (LP64) with a C++17 compiler and GMP: the engines of `NEAR200`, `NEAR245`, `NEAR300`, `FAR-A/B/C` and the central counts of `LOW1`.
- Linux (LP64) with a C++17 compiler and MPFR 4, plus Python 3 (and NumPy or mpmath where stated): the mode computations of `LOW729`, `MID-BASE` and `MID-EXT`. The read-me files state the required compiler settings: fast-math must not be used and fused multiply–add contraction must be disabled.

The master manuscript in the archive records that the certificates on the main chain were replayed in an internal audit before assembly. Apart from `BIG15` and `BIG500`, they were not re-run for the manuscript.

Some read-me files and three proof notes (`NEAR200`, `NEAR245`, `NEAR300`) are written in Chinese; their methods are summarised in Section 4 of the manuscript.

## Status

The component arguments were produced with substantial assistance from large language models and have been checked within the process that produced them. They have not been externally refereed or formally verified. Reports of errors, and independent replays of the certificates, are welcome as issues in this repository.
