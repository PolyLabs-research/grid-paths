# How does limit of the reading depend on u, the same for a grid on its side?

**Verdict: inconclusive** (leading: power)

power leads, but 3 rival(s) that also passed are too close to rule out on all the data (BIC logarithmic +0.0, linear +3.2, exponential +3.3).

| | |
| --- | --- |
| Question | `f-turned`, ledger entry 54 `6189958991bc` |
| Asked | 2026-11-30T02:12:13+00:00 |
| x, y | u, the same for a grid on its side; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/shape-turned/lab/questions/f-turned.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `6f879fcebf` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/f-turned-54.jsonl` |
| Questions in this ledger | 3 (this was number 3); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.343 | 1 | 2.05 | ± 0.00292 (given) | 0 |  |
| 0.403 | 1 | 2.05 | ± 0.00281 (given) | 0 |  |
| 0.546 | 1 | 2.06 | ± 0.00248 (given) | 0 |  |
| 0.629 | 1 | 2.07 | ± 0.00235 (given) | 0 |  |
| 0.715 | 1 | 2.07 | ± 0.00233 (given) | 0 |  |
| 0.879 | 1 | 2.08 | ± 0.0021 (given) | 0 |  |
| 0.943 | 1 | 2.08 | ± 0.00212 (given) | 0 |  |

## Round 1: inconclusive

### Fits to 7 settings (log space)

best fit by BIC: logarithmic (r2=0.9833).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| logarithmic | 0 | a = 0.03333 ± 0.0027, b = 2.083 ± 0.0015 | 0.9833 | yes |
| power | 0.009 | a = 2.083 ± 0.0015, b = 0.01613 ± 0.0013 | 0.9832 | yes |
| linear | 3.7 | a = 0.05358 ± 0.0044, b = 2.032 ± 0.0032 | 0.9589 | yes |
| exponential | 3.8 | a = 2.032 ± 0.0031, b = 0.0259 ± 0.0021 | 0.9582 | yes |
| logistic | 1.9 | c = 2.098 ± 0.015, k = 1.858 ± 0.95, x0 = -1.652 ± 0.87 | 0.9837 | yes |
| relaxation | 1.9 | c = 2.098 ± 0.016, a = -0.09409 ± 0.0088, tau = 0.5545 ± 0.29 | 0.9837 | yes |
| shifted_power | 1.9 | c = 2.516 ± 3.3, a = -0.4332 ± 3.3, b = -0.07394 ± 0.55 | 0.9834 | yes |
| exponential_area | 12 | a = 2.049 ± 0.0019, b = 0.01882 ± 0.0016 | 0.9019 | yes |
| constant | 150 | a = 2.069 ± 0.0009 | 0 | yes |

Held-out settings chosen: u, the same for a grid on its side = 0.8, 0.985, 1, where logarithmic, power, linear, exponential, logistic, relaxation, shifted_power disagree most.

Can these settings decide between logarithmic and power? Not in expectation: a BIC difference of 0.0013 over all 10 settings, against a margin of 10; about 7800x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 67) started

| Law | u, the same for a grid on its side | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| logarithmic | 0.8 | 2.08 | 2.07 to 2.08 | 58 `639b203bd04a` |
| logarithmic | 0.985 | 2.08 | 2.08 to 2.09 | 58 `639b203bd04a` |
| logarithmic | 1 | 2.08 | 2.08 to 2.09 | 58 `639b203bd04a` |
| power | 0.8 | 2.08 | 2.07 to 2.08 | 59 `ab8bedcf3589` |
| power | 0.985 | 2.08 | 2.08 to 2.09 | 59 `ab8bedcf3589` |
| power | 1 | 2.08 | 2.08 to 2.09 | 59 `ab8bedcf3589` |
| linear | 0.8 | 2.08 | 2.07 to 2.08 | 60 `61de0d4d4c55` |
| linear | 0.985 | 2.08 | 2.08 to 2.09 | 60 `61de0d4d4c55` |
| linear | 1 | 2.09 | 2.08 to 2.09 | 60 `61de0d4d4c55` |
| exponential | 0.8 | 2.08 | 2.07 to 2.08 | 61 `5915115ce9ce` |
| exponential | 0.985 | 2.09 | 2.08 to 2.09 | 61 `5915115ce9ce` |
| exponential | 1 | 2.09 | 2.08 to 2.09 | 61 `5915115ce9ce` |
| logistic | 0.8 | 2.08 | 2.07 to 2.08 | 62 `1692f0d3819a` |
| logistic | 0.985 | 2.08 | 2.08 to 2.09 | 62 `1692f0d3819a` |
| logistic | 1 | 2.08 | 2.08 to 2.09 | 62 `1692f0d3819a` |
| relaxation | 0.8 | 2.08 | 2.07 to 2.08 | 63 `5b185288f8a8` |
| relaxation | 0.985 | 2.08 | 2.08 to 2.09 | 63 `5b185288f8a8` |
| relaxation | 1 | 2.08 | 2.08 to 2.09 | 63 `5b185288f8a8` |
| shifted_power | 0.8 | 2.08 | 2.07 to 2.08 | 64 `fb1fdc127d20` |
| shifted_power | 0.985 | 2.08 | 2.08 to 2.09 | 64 `fb1fdc127d20` |
| shifted_power | 1 | 2.08 | 2.08 to 2.09 | 64 `fb1fdc127d20` |
| exponential_area | 0.8 | 2.07 | 2.07 to 2.08 | 65 `2981ecc1c6a8` |
| exponential_area | 0.985 | 2.09 | 2.08 to 2.09 | 65 `2981ecc1c6a8` |
| exponential_area | 1 | 2.09 | 2.08 to 2.09 | 65 `2981ecc1c6a8` |
| constant | 0.8 | 2.07 | 2.07 to 2.07 | 66 `9b60d977d398` |
| constant | 0.985 | 2.07 | 2.07 to 2.07 | 66 `9b60d977d398` |
| constant | 1 | 2.07 | 2.07 to 2.07 | 66 `9b60d977d398` |

### Held-out measurements

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.8 | 1 | 2.07 | ± 0.00219 (given) | 0 |  |
| 0.985 | 1 | 2.08 | ± 0.00211 (given) | 0 |  |
| 1 | 1 | 2.08 | ± 0.00212 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| logarithmic | consistent | 0.59 | 3 of 3 |
| power | consistent | 0.6 | 3 of 3 |
| linear | consistent | 0.78 | 3 of 3 |
| exponential | consistent | 0.78 | 3 of 3 |
| logistic | consistent | 0.57 | 3 of 3 |
| relaxation | consistent | 0.57 | 3 of 3 |
| shifted_power | consistent | 0.62 | 3 of 3 |
| exponential_area | consistent | 0.44 | 3 of 3 |
| constant | rejected | 0 | 1 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| power | 0 | a = 2.083 ± 0.001, b = 0.01637 ± 0.0011 |
| logarithmic | 0.031 | a = 0.03383 ± 0.0023, b = 2.083 ± 0.001 |
| linear | 2.9 | a = 0.05178 ± 0.0035, b = 2.033 ± 0.0028 |
| exponential | 3 | a = 2.033 ± 0.0027, b = 0.02501 ± 0.0017 |
| shifted_power | 2.1 | c = 1.891 ± 0.4, a = 0.1929 ± 0.4, b = 0.192 ± 0.44 |
| relaxation | 2.3 | c = 2.112 ± 0.024, a = -0.0974 ± 0.012, tau = 0.804 ± 0.46 |
| logistic | 2.3 | c = 2.111 ± 0.023, k = 1.294 ± 0.71, x0 = -2.349 ± 1.2 |
| exponential_area | 13 | a = 2.05 ± 0.0017, b = 0.01725 ± 0.0012 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| power | 0 | a = 2.083 ± 0.001, b = 0.01637 ± 0.0011 | yes |
| logarithmic | 0.031 | a = 0.03383 ± 0.0023, b = 2.083 ± 0.001 | yes |
| linear | 2.9 | a = 0.05178 ± 0.0035, b = 2.033 ± 0.0028 | yes |
| exponential | 3 | a = 2.033 ± 0.0027, b = 0.02501 ± 0.0017 | yes |
| shifted_power | 2.1 | c = 1.891 ± 0.4, a = 0.1929 ± 0.4, b = 0.192 ± 0.44 | yes |
| relaxation | 2.3 | c = 2.112 ± 0.024, a = -0.0974 ± 0.012, tau = 0.804 ± 0.46 | yes |
| logistic | 2.3 | c = 2.111 ± 0.023, k = 1.294 ± 0.71, x0 = -2.349 ± 1.2 | yes |
| exponential_area | 13 | a = 2.05 ± 0.0017, b = 0.01725 ± 0.0012 | yes |
| constant | 220 | a = 2.073 ± 0.00073 | yes |

Verdict entry 69 `38234bd4d70d`.

## Round 2: inconclusive

### Fits to 10 settings (log space)

best fit by BIC: power (r2=0.9805).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| power | 0 | a = 2.083 ± 0.001, b = 0.01637 ± 0.0011 | 0.9805 | yes |
| logarithmic | 0.031 | a = 0.03383 ± 0.0023, b = 2.083 ± 0.001 | 0.9803 | yes |
| linear | 2.9 | a = 0.05178 ± 0.0035, b = 2.033 ± 0.0028 | 0.9677 | yes |
| exponential | 3 | a = 2.033 ± 0.0027, b = 0.02501 ± 0.0017 | 0.9672 | yes |
| shifted_power | 2.1 | c = 1.891 ± 0.4, a = 0.1929 ± 0.4, b = 0.192 ± 0.44 | 0.9812 | yes |
| relaxation | 2.3 | c = 2.112 ± 0.024, a = -0.0974 ± 0.012, tau = 0.804 ± 0.46 | 0.9804 | yes |
| logistic | 2.3 | c = 2.111 ± 0.023, k = 1.294 ± 0.71, x0 = -2.349 ± 1.2 | 0.9803 | yes |
| exponential_area | 13 | a = 2.05 ± 0.0017, b = 0.01725 ± 0.0012 | 0.9225 | yes |
| constant | 220 | a = 2.073 ± 0.00073 | 0 | yes |

Held-out settings chosen: u, the same for a grid on its side = 0.471, where power, logarithmic, linear, exponential, shifted_power, relaxation, logistic disagree most.

Can these settings decide between power and logarithmic? Not in expectation: a BIC difference of 0.0015 over all 11 settings, against a margin of 10; about 6800x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 80) started

| Law | u, the same for a grid on its side | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| power | 0.471 | 2.06 | 2.06 to 2.06 | 71 `50a4188c093c` |
| logarithmic | 0.471 | 2.06 | 2.06 to 2.06 | 72 `bc62b3a59f6a` |
| linear | 0.471 | 2.06 | 2.05 to 2.06 | 73 `af498c56c31d` |
| exponential | 0.471 | 2.06 | 2.05 to 2.06 | 74 `ea5f7bdb1e00` |
| shifted_power | 0.471 | 2.06 | 2.06 to 2.06 | 75 `3787c98f7fc0` |
| relaxation | 0.471 | 2.06 | 2.05 to 2.06 | 76 `a5198c00d4a2` |
| logistic | 0.471 | 2.06 | 2.05 to 2.06 | 77 `a00305968b7c` |
| exponential_area | 0.471 | 2.06 | 2.06 to 2.06 | 78 `20da7abb26a4` |
| constant | 0.471 | 2.07 | 2.07 to 2.07 | 79 `f723d401b403` |

### Held-out measurements

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.471 | 1 | 2.06 | ± 0.00257 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| power | consistent | 0.35 | 1 of 1 |
| logarithmic | consistent | 0.36 | 1 of 1 |
| linear | consistent | 0.29 | 1 of 1 |
| exponential | consistent | 0.29 | 1 of 1 |
| shifted_power | consistent | 0.33 | 1 of 1 |
| relaxation | consistent | 0.29 | 1 of 1 |
| logistic | consistent | 0.29 | 1 of 1 |
| exponential_area | consistent | 0.41 | 1 of 1 |
| constant | rejected | 3e-06 | 0 of 1 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| power | 0 | a = 2.083 ± 0.001, b = 0.01601 ± 0.001 |
| logarithmic | 0.019 | a = 0.03309 ± 0.0021, b = 2.083 ± 0.001 |
| linear | 3.2 | a = 0.05043 ± 0.0032, b = 2.034 ± 0.0025 |
| exponential | 3.3 | a = 2.035 ± 0.0025, b = 0.02436 ± 0.0016 |
| shifted_power | 2.3 | c = 1.82 ± 0.82, a = 0.2632 ± 0.82, b = 0.1338 ± 0.44 |
| relaxation | 2.7 | c = 2.109 ± 0.022, a = -0.09418 ± 0.0098, tau = 0.7675 ± 0.43 |
| logistic | 2.7 | c = 2.108 ± 0.021, k = 1.351 ± 0.73, x0 = -2.276 ± 1.2 |
| exponential_area | 13 | a = 2.051 ± 0.0016, b = 0.01689 ± 0.0011 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| power | 0 | a = 2.083 ± 0.001, b = 0.01601 ± 0.001 | yes |
| logarithmic | 0.019 | a = 0.03309 ± 0.0021, b = 2.083 ± 0.001 | yes |
| linear | 3.2 | a = 0.05043 ± 0.0032, b = 2.034 ± 0.0025 | yes |
| exponential | 3.3 | a = 2.035 ± 0.0025, b = 0.02436 ± 0.0016 | yes |
| shifted_power | 2.3 | c = 1.82 ± 0.82, a = 0.2632 ± 0.82, b = 0.1338 ± 0.44 | yes |
| relaxation | 2.7 | c = 2.109 ± 0.022, a = -0.09418 ± 0.0098, tau = 0.7675 ± 0.43 | yes |
| logistic | 2.7 | c = 2.108 ± 0.021, k = 1.351 ± 0.73, x0 = -2.276 ± 1.2 | yes |
| exponential_area | 13 | a = 2.051 ± 0.0016, b = 0.01689 ± 0.0011 | yes |
| constant | 240 | a = 2.072 ± 0.0007 | yes |

Verdict entry 82 `1804b2989552`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
