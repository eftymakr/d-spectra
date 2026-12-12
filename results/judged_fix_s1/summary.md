# Corrected reports, search seeds 0 and 1 (rules/seed1_fix_rules.md)

#### Judged fix seeds: seeds 0 and 1 averaged, mean scores on the held-out queries

|  | n | nugget coverage | reference coverage | citation precision | claim coverage | coverage relevance (0-2) |
|:--|:--|:--|:--|:--|:--|:--|
| DeepScholar-base's own picks (rerun) | 43 | 0.059 | 0.114 | 0.415 | 0.582 | 1.54 |
| fixed-k | 43 | 0.073 | 0.159 | 0.476 | 0.592 | 1.72 |
| relevance only | 43 | 0.067 | 0.149 | 0.455 | 0.580 | 1.84 |
| D-SPECTRA (d_ev = 8) | 43 | 0.050 | 0.187 | 0.461 | 0.574 | 1.71 |
| co-citation + relevance | 43 | 0.066 | 0.186 | 0.450 | 0.566 | 1.77 |
| USVT co-citation + relevance | 43 | 0.055 | 0.223 | 0.413 | 0.514 | 1.76 |
| query link + relevance | 43 | 0.062 | 0.208 | 0.469 | 0.580 | 1.77 |
| oracle (human-cited refs) | 42 | 0.134 | 0.795 | 0.464 | 0.570 | 1.92 |

#### Judged fix seeds: seeds 0 and 1 averaged, each method vs the DeepScholar-base rerun on nugget coverage (paired Wilcoxon, Holm over 7)

|  | n | method | rerun | diff | wins / losses | p | Holm p (7) |
|:--|:--|:--|:--|:--|:--|:--|:--|
| fixed-k | 43 | 0.073 | 0.059 | +0.013 | 10 / 5 | 0.069 | 0.415 |
| relevance only | 43 | 0.067 | 0.059 | +0.007 | 10 / 4 | 0.124 | 0.619 |
| D-SPECTRA (d_ev = 8) | 43 | 0.050 | 0.059 | -0.010 | 7 / 7 | 0.594 | 1.000 |
| co-citation + relevance | 43 | 0.066 | 0.059 | +0.006 | 9 / 6 | 0.733 | 1.000 |
| USVT co-citation + relevance | 43 | 0.055 | 0.059 | -0.004 | 8 / 8 | 0.485 | 1.000 |
| query link + relevance | 43 | 0.062 | 0.059 | +0.002 | 5 / 8 | 0.917 | 1.000 |
| oracle (human-cited refs) | 42 | 0.134 | 0.061 | +0.073 | 17 / 2 | <0.001 | 0.001 |

#### Judged fix seeds: seeds 0 and 1 averaged, USVT co-citation + relevance vs D-SPECTRA and vs relevance only on nugget coverage (Holm over 2)

|  | n | USVT co-citation + relevance | other | diff | wins / losses | p | Holm p (2) |
|:--|:--|:--|:--|:--|:--|:--|:--|
| D-SPECTRA (d_ev = 8) | 43 | 0.055 | 0.050 | +0.006 | 6 / 10 | 0.918 | 0.918 |
| relevance only | 43 | 0.055 | 0.067 | -0.011 | 4 / 11 | 0.065 | 0.130 |

#### Judged fix seeds: seeds 0 and 1 averaged, every metric vs the DeepScholar-base rerun (difference and uncorrected p, no claim)

|  | nugget coverage | reference coverage | citation precision | claim coverage | coverage relevance (0-2) |
|:--|:--|:--|:--|:--|:--|
| fixed-k | +0.013 (0.069) | +0.045 (0.004) | +0.060 (0.063) | +0.010 (0.900) | +0.181 (<0.001) |
| relevance only | +0.007 (0.124) | +0.035 (0.064) | +0.040 (0.069) | -0.003 (0.929) | +0.298 (<0.001) |
| D-SPECTRA (d_ev = 8) | -0.010 (0.594) | +0.072 (0.002) | +0.046 (0.257) | -0.008 (0.816) | +0.168 (<0.001) |
| co-citation + relevance | +0.006 (0.733) | +0.072 (<0.001) | +0.035 (0.294) | -0.016 (0.603) | +0.226 (<0.001) |
| USVT co-citation + relevance | -0.004 (0.485) | +0.108 (<0.001) | -0.002 (0.948) | -0.069 (0.058) | +0.217 (<0.001) |
| query link + relevance | +0.002 (0.917) | +0.094 (<0.001) | +0.054 (0.140) | -0.002 (0.900) | +0.231 (<0.001) |
| oracle (human-cited refs) | +0.073 (<0.001) | +0.678 (<0.001) | +0.049 (0.107) | -0.015 (0.911) | +0.364 (<0.001) |

#### Judged fix seeds: seed 1 alone, mean scores on the held-out queries

|  | n | nugget coverage | reference coverage | citation precision | claim coverage | coverage relevance (0-2) |
|:--|:--|:--|:--|:--|:--|:--|
| DeepScholar-base's own picks (rerun) | 43 | 0.067 | 0.115 | 0.400 | 0.556 | 1.55 |
| fixed-k | 43 | 0.085 | 0.162 | 0.474 | 0.578 | 1.78 |
| relevance only | 43 | 0.062 | 0.159 | 0.483 | 0.590 | 1.82 |
| D-SPECTRA (d_ev = 8) | 43 | 0.048 | 0.185 | 0.483 | 0.586 | 1.69 |
| co-citation + relevance | 43 | 0.070 | 0.184 | 0.460 | 0.575 | 1.78 |
| USVT co-citation + relevance | 43 | 0.062 | 0.232 | 0.407 | 0.500 | 1.75 |
| query link + relevance | 43 | 0.052 | 0.199 | 0.449 | 0.563 | 1.76 |
| oracle (human-cited refs) | 42 | 0.123 | 0.793 | 0.460 | 0.566 | 1.92 |

#### Judged fix seeds: seed 1 alone, each method vs the DeepScholar-base rerun on nugget coverage (paired Wilcoxon, Holm over 7)

|  | n | method | rerun | diff | wins / losses | p | Holm p (7) |
|:--|:--|:--|:--|:--|:--|:--|:--|
| fixed-k | 43 | 0.085 | 0.067 | +0.018 | 9 / 2 | 0.061 | 0.367 |
| relevance only | 43 | 0.062 | 0.067 | -0.005 | 6 / 3 | 0.406 | 1.000 |
| D-SPECTRA (d_ev = 8) | 43 | 0.048 | 0.067 | -0.019 | 6 / 6 | 0.480 | 1.000 |
| co-citation + relevance | 43 | 0.070 | 0.067 | +0.003 | 6 / 5 | 0.563 | 1.000 |
| USVT co-citation + relevance | 43 | 0.062 | 0.067 | -0.005 | 6 / 6 | 0.784 | 1.000 |
| query link + relevance | 43 | 0.052 | 0.067 | -0.015 | 5 / 7 | 0.271 | 1.000 |
| oracle (human-cited refs) | 42 | 0.123 | 0.069 | +0.054 | 11 / 1 | 0.003 | 0.020 |

#### Judged fix seeds: seed 1 alone, USVT co-citation + relevance vs D-SPECTRA and vs relevance only on nugget coverage (Holm over 2)

|  | n | USVT co-citation + relevance | other | diff | wins / losses | p | Holm p (2) |
|:--|:--|:--|:--|:--|:--|:--|:--|
| D-SPECTRA (d_ev = 8) | 43 | 0.062 | 0.048 | +0.014 | 7 / 7 | 0.638 | 1.000 |
| relevance only | 43 | 0.062 | 0.062 | +0.000 | 5 / 9 | 0.730 | 1.000 |

#### Judged fix seeds: seed 1 alone, every metric vs the DeepScholar-base rerun (difference and uncorrected p, no claim)

|  | nugget coverage | reference coverage | citation precision | claim coverage | coverage relevance (0-2) |
|:--|:--|:--|:--|:--|:--|
| fixed-k | +0.018 (0.061) | +0.047 (0.015) | +0.075 (0.138) | +0.022 (0.609) | +0.232 (<0.001) |
| relevance only | -0.005 (0.406) | +0.045 (0.015) | +0.083 (0.031) | +0.034 (0.385) | +0.272 (<0.001) |
| D-SPECTRA (d_ev = 8) | -0.019 (0.480) | +0.071 (0.010) | +0.083 (0.097) | +0.030 (0.504) | +0.142 (0.023) |
| co-citation + relevance | +0.003 (0.563) | +0.069 (<0.001) | +0.060 (0.317) | +0.019 (0.955) | +0.236 (0.002) |
| USVT co-citation + relevance | -0.005 (0.784) | +0.118 (<0.001) | +0.007 (0.875) | -0.056 (0.254) | +0.206 (0.007) |
| query link + relevance | -0.015 (0.271) | +0.084 (<0.001) | +0.050 (0.305) | +0.007 (0.948) | +0.214 (0.002) |
| oracle (human-cited refs) | +0.054 (0.003) | +0.676 (<0.001) | +0.062 (0.228) | +0.008 (0.921) | +0.353 (<0.001) |

#### Judged fix seeds: per-seed means (seed 0 / seed 1)

|  | nugget coverage | reference coverage | coverage relevance (0-2) | words in the introduction |
|:--|:--|:--|:--|:--|
| DeepScholar-base's own picks (rerun) | 0.052 / 0.067 | 0.114 / 0.115 | 1.53 / 1.55 | 546 / 604 |
| fixed-k | 0.060 / 0.085 | 0.157 / 0.162 | 1.66 / 1.78 | 543 / 548 |
| relevance only | 0.071 / 0.062 | 0.139 / 0.159 | 1.85 / 1.82 | 521 / 538 |
| D-SPECTRA (d_ev = 8) | 0.051 / 0.048 | 0.188 / 0.185 | 1.72 / 1.69 | 534 / 533 |
| co-citation + relevance | 0.061 / 0.070 | 0.189 / 0.184 | 1.75 / 1.78 | 569 / 533 |
| USVT co-citation + relevance | 0.048 / 0.062 | 0.213 / 0.232 | 1.76 / 1.75 | 546 / 570 |
| query link + relevance | 0.071 / 0.052 | 0.217 / 0.199 | 1.78 / 1.76 | 520 / 548 |
| oracle (human-cited refs) | 0.144 / 0.123 | 0.798 / 0.793 | 1.92 / 1.92 | 543 / 546 |
