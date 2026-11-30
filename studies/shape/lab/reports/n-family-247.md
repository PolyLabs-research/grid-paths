# How does limit of the reading depend on rows over columns?

**Verdict: none fits**

every candidate's held-out predictions were rejected (p < 0.01).

| | |
| --- | --- |
| Question | `n-family`, ledger entry 247 `8ef03a74f5ce` |
| Asked | 2026-11-30T01:13:07+00:00 |
| x, y | rows over columns; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/shape/lab/questions/n-family.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `d51b6247bc` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/n-family-247.jsonl` |
| Questions in this ledger | 14 (this was number 14); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| rows over columns | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.0442 | 1 | 1.87 | ± 0.00201 (given) | 0 |  |
| 0.0625 | 1 | 1.85 | ± 0.00178 (given) | 0 |  |
| 0.125 | 1 | 1.81 | ± 0.00145 (given) | 0 |  |
| 0.177 | 1 | 1.79 | ± 0.00135 (given) | 0 |  |
| 0.354 | 1 | 1.76 | ± 0.00119 (given) | 0 |  |

## Round 1: none fits

### Fits to 5 settings (log space)

best fit by BIC: power (r2=0.9983); chosen over a richer law within the 6-point Occam window.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| power | 2.6 | a = 1.708 ± 0.0018, b = -0.02834 ± 0.00051 | 0.9983 | yes |
| logarithmic | 4.9 | a = -0.05121 ± 0.00093, b = 1.706 ± 0.0019 | 0.9975 | yes |
| shifted_power | 0 | a = 0.2711 ± 0.14, b = -0.1418 ± 0.056, c = 1.446 ± 0.14 | 0.9996 | yes |
| relaxation | 0.71 | a = 0.1631 ± 0.0033, c = 1.751 ± 0.0024, tau = 0.126 ± 0.0071 | 0.9994 | yes |
| exponential | 330 | a = 1.86 ± 0.0013, b = -0.1648 ± 0.0031 | 0.8929 | yes |
| linear | 340 | a = -0.2946 ± 0.0056, b = 1.859 ± 0.0013 | 0.8888 | yes |
| exponential_area | 760 | a = 1.834 ± 0.00093, b = -0.3488 ± 0.0073 | 0.7512 | yes |
| constant | 3100 | a = 1.804 ± 0.00066 | 0 | yes |
| logistic | 330 | c = 1781 ± 5e+06, k = -0.165 ± 0.46, x0 = -41.6 ± 17000 | 0.8929 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Held-out settings chosen: rows over columns = 0.5, 0.707, 1, where power, logarithmic, shifted_power, relaxation disagree most.

Can these settings decide between power and logarithmic? Not in expectation: a BIC difference of 1.5 over all 8 settings, against a margin of 10; about 6.9x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 259) started

| Law | rows over columns | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| power | 0.5 | 1.74 | 1.74 to 1.74 | 251 `1c0dcd568740` |
| power | 0.707 | 1.73 | 1.72 to 1.73 | 251 `1c0dcd568740` |
| power | 1 | 1.71 | 1.7 to 1.71 | 251 `1c0dcd568740` |
| logarithmic | 0.5 | 1.74 | 1.74 to 1.74 | 252 `f3cd64d8f17d` |
| logarithmic | 0.707 | 1.72 | 1.72 to 1.73 | 252 `f3cd64d8f17d` |
| logarithmic | 1 | 1.71 | 1.7 to 1.71 | 252 `f3cd64d8f17d` |
| shifted_power | 0.5 | 1.75 | 1.74 to 1.75 | 253 `3b91219d692e` |
| shifted_power | 0.707 | 1.73 | 1.72 to 1.74 | 253 `3b91219d692e` |
| shifted_power | 1 | 1.72 | 1.71 to 1.73 | 253 `3b91219d692e` |
| relaxation | 0.5 | 1.75 | 1.75 to 1.76 | 254 `2dc6cb3b1466` |
| relaxation | 0.707 | 1.75 | 1.75 to 1.76 | 254 `2dc6cb3b1466` |
| relaxation | 1 | 1.75 | 1.75 to 1.76 | 254 `2dc6cb3b1466` |
| exponential | 0.5 | 1.71 | 1.71 to 1.72 | 255 `f5a05f7c26d1` |
| exponential | 0.707 | 1.65 | 1.65 to 1.66 | 255 `f5a05f7c26d1` |
| exponential | 1 | 1.58 | 1.57 to 1.59 | 255 `f5a05f7c26d1` |
| linear | 0.5 | 1.71 | 1.71 to 1.71 | 256 `04ca2c6e947d` |
| linear | 0.707 | 1.65 | 1.64 to 1.66 | 256 `04ca2c6e947d` |
| linear | 1 | 1.56 | 1.55 to 1.57 | 256 `04ca2c6e947d` |
| exponential_area | 0.5 | 1.68 | 1.68 to 1.69 | 257 `1a5bed21f2af` |
| exponential_area | 0.707 | 1.54 | 1.53 to 1.55 | 257 `1a5bed21f2af` |
| exponential_area | 1 | 1.29 | 1.28 to 1.31 | 257 `1a5bed21f2af` |
| constant | 0.5 | 1.8 | 1.8 to 1.8 | 258 `e8cd61283a7b` |
| constant | 0.707 | 1.8 | 1.8 to 1.8 | 258 `e8cd61283a7b` |
| constant | 1 | 1.8 | 1.8 to 1.8 | 258 `e8cd61283a7b` |

### Held-out measurements

| rows over columns | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.5 | 1 | 1.75 | ± 0.00105 (given) | 0 |  |
| 0.707 | 1 | 1.74 | ± 0.00102 (given) | 0 |  |
| 1 | 1 | 1.74 | ± 0.00105 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| power | rejected | 0 | 0 of 3 |
| logarithmic | rejected | 0 | 0 of 3 |
| shifted_power | rejected | 2.9e-07 | 0 of 3 |
| relaxation | rejected | 1.7e-05 | 1 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| relaxation | 0 | a = 0.1615 ± 0.0027, c = 1.742 ± 0.00073, tau = 0.1532 ± 0.0047 | yes |
| shifted_power | 24 | a = 0.05052 ± 0.0057, b = -0.4175 ± 0.027, c = 1.686 ± 0.0062 | yes |
| power | 260 | a = 1.73 ± 0.00066, b = -0.02246 ± 0.00027 | yes |
| logarithmic | 290 | a = -0.03994 ± 0.00048, b = 1.729 ± 0.00067 | yes |
| exponential | 2200 | a = 1.82 ± 0.00082, b = -0.05637 ± 0.00078 | yes |
| linear | 2300 | a = -0.0987 ± 0.0014, b = 1.82 ± 0.00081 | yes |
| exponential_area | 3900 | a = 1.797 ± 0.00062, b = -0.04226 ± 0.00072 | yes |
| constant | 7400 | a = 1.772 ± 0.00044 | yes |
| logistic | 2200 | c = 2029 ± 4.1e+06, k = -0.05642 ± 0.099, x0 = -124.3 ± 36000 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Verdict entry 261 `54f69e640ea0`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
