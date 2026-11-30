# How does limit of the reading depend on u, the same for a grid on its side?

**Verdict: inconclusive** (leading: relaxation)

relaxation leads, but 1 rival(s) that also passed are too close to rule out on all the data (BIC shifted_power +1.3).

| | |
| --- | --- |
| Question | `u-turned`, ledger entry 27 `08cb6d162977` |
| Asked | 2026-11-30T02:12:12+00:00 |
| x, y | u, the same for a grid on its side; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/shape-turned/lab/questions/u-turned.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `6f879fcebf` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/u-turned-27.jsonl` |
| Questions in this ledger | 2 (this was number 2); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.343 | 1 | 1.88 | ± 0.0022 (given) | 0 |  |
| 0.403 | 1 | 1.87 | ± 0.00203 (given) | 0 |  |
| 0.546 | 1 | 1.83 | ± 0.00158 (given) | 0 |  |
| 0.629 | 1 | 1.81 | ± 0.00135 (given) | 0 |  |
| 0.715 | 1 | 1.79 | ± 0.00131 (given) | 0 |  |
| 0.879 | 1 | 1.75 | ± 0.00107 (given) | 0 |  |
| 0.943 | 1 | 1.74 | ± 0.000917 (given) | 0 |  |

## Round 1: inconclusive

### Fits to 7 settings (log space)

best fit by BIC: shifted_power (r2=0.9999).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.027 ± 0.025, a = -0.3027 ± 0.025, b = 0.6845 ± 0.078 | 0.9999 | yes |
| relaxation | 0.0065 | c = 1.33 ± 0.12, a = 0.657 ± 0.11, tau = 1.971 ± 0.49 | 0.9999 | yes |
| exponential | 6.7 | a = 1.965 ± 0.0022, b = -0.1315 ± 0.0014 | 0.9989 | yes |
| linear | 14 | a = -0.2359 ± 0.0026, b = 1.958 ± 0.002 | 0.9981 | yes |
| logarithmic | 82 | a = -0.151 ± 0.0017, b = 1.731 ± 0.00074 | 0.9899 | yes |
| power | 100 | a = 1.732 ± 0.00073, b = -0.08344 ± 0.00092 | 0.9872 | yes |
| exponential_area | 200 | a = 1.884 ± 0.0013, b = -0.09423 ± 0.001 | 0.9758 | yes |
| constant | 8400 | a = 1.782 ± 0.0005 | 0 | yes |
| logistic | 8.7 | c = 652.5 ± 230000, k = -0.1318 ± 0.13, x0 = -44.01 ± 2700 | 0.9989 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Held-out settings chosen: u, the same for a grid on its side = 0.8, 0.985, 1, where shifted_power, relaxation, exponential disagree most.

Can these settings decide between shifted_power and relaxation? Not in expectation: a BIC difference of 0.16 over all 10 settings, against a margin of 10; about 61x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 39) started

| Law | u, the same for a grid on its side | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 0.8 | 1.77 | 1.77 to 1.77 | 31 `006f662a7233` |
| shifted_power | 0.985 | 1.73 | 1.73 to 1.73 | 31 `006f662a7233` |
| shifted_power | 1 | 1.72 | 1.72 to 1.73 | 31 `006f662a7233` |
| relaxation | 0.8 | 1.77 | 1.77 to 1.77 | 32 `66fe6cb15d03` |
| relaxation | 0.985 | 1.73 | 1.73 to 1.73 | 32 `66fe6cb15d03` |
| relaxation | 1 | 1.73 | 1.72 to 1.73 | 32 `66fe6cb15d03` |
| exponential | 0.8 | 1.77 | 1.77 to 1.77 | 33 `aa90f7455cf0` |
| exponential | 0.985 | 1.73 | 1.72 to 1.73 | 33 `aa90f7455cf0` |
| exponential | 1 | 1.72 | 1.72 to 1.72 | 33 `aa90f7455cf0` |
| linear | 0.8 | 1.77 | 1.77 to 1.77 | 34 `9898f8ee01aa` |
| linear | 0.985 | 1.73 | 1.72 to 1.73 | 34 `9898f8ee01aa` |
| linear | 1 | 1.72 | 1.72 to 1.72 | 34 `9898f8ee01aa` |
| logarithmic | 0.8 | 1.77 | 1.76 to 1.77 | 35 `c2f50e57a79e` |
| logarithmic | 0.985 | 1.73 | 1.73 to 1.74 | 35 `c2f50e57a79e` |
| logarithmic | 1 | 1.73 | 1.73 to 1.73 | 35 `c2f50e57a79e` |
| power | 0.8 | 1.76 | 1.76 to 1.77 | 36 `f839150d9a3d` |
| power | 0.985 | 1.73 | 1.73 to 1.74 | 36 `f839150d9a3d` |
| power | 1 | 1.73 | 1.73 to 1.73 | 36 `f839150d9a3d` |
| exponential_area | 0.8 | 1.77 | 1.77 to 1.77 | 37 `e925c219af04` |
| exponential_area | 0.985 | 1.72 | 1.72 to 1.72 | 37 `e925c219af04` |
| exponential_area | 1 | 1.71 | 1.71 to 1.72 | 37 `e925c219af04` |
| constant | 0.8 | 1.78 | 1.78 to 1.78 | 38 `972f50988582` |
| constant | 0.985 | 1.78 | 1.78 to 1.78 | 38 `972f50988582` |
| constant | 1 | 1.78 | 1.78 to 1.78 | 38 `972f50988582` |

### Held-out measurements

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.8 | 1 | 1.77 | ± 0.00121 (given) | 0 |  |
| 0.985 | 1 | 1.73 | ± 0.000889 (given) | 0 |  |
| 1 | 1 | 1.73 | ± 0.000923 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.51 | 3 of 3 |
| relaxation | consistent | 0.67 | 3 of 3 |
| exponential | rejected | 0.0017 | 1 of 3 |
| linear | rejected | 4.9e-05 | 0 of 3 |
| logarithmic | rejected | 9.7e-08 | 1 of 3 |
| power | rejected | 1.4e-10 | 1 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| relaxation | 0 | c = 1.385 ± 0.065, a = 0.6051 ± 0.058, tau = 1.738 ± 0.28 |
| shifted_power | 0.76 | c = 2.047 ± 0.024, a = -0.3211 ± 0.024, b = 0.6269 ± 0.061 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| relaxation | 0 | c = 1.385 ± 0.065, a = 0.6051 ± 0.058, tau = 1.738 ± 0.28 | yes |
| shifted_power | 0.76 | c = 2.047 ± 0.024, a = -0.3211 ± 0.024, b = 0.6269 ± 0.061 | yes |
| exponential | 20 | a = 1.961 ± 0.0019, b = -0.1287 ± 0.0011 | yes |
| linear | 34 | a = -0.2296 ± 0.002, b = 1.954 ± 0.0018 | yes |
| logarithmic | 120 | a = -0.156 ± 0.0014, b = 1.729 ± 0.00047 | yes |
| power | 150 | a = 1.729 ± 0.00047, b = -0.0866 ± 0.00077 | yes |
| exponential_area | 360 | a = 1.877 ± 0.0011, b = -0.08673 ± 0.00077 | yes |
| constant | 13000 | a = 1.763 ± 0.00037 | yes |
| logistic | 22 | c = 854 ± 300000, k = -0.129 ± 0.095, x0 = -47.08 ± 2800 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Verdict entry 41 `8fc7b686426c`.

## Round 2: inconclusive

### Fits to 10 settings (log space)

best fit by BIC: relaxation (r2=0.9998).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| relaxation | 0 | c = 1.385 ± 0.065, a = 0.6051 ± 0.058, tau = 1.738 ± 0.28 | 0.9998 | yes |
| shifted_power | 0.76 | c = 2.047 ± 0.024, a = -0.3211 ± 0.024, b = 0.6269 ± 0.061 | 0.9998 | yes |
| exponential | 20 | a = 1.961 ± 0.0019, b = -0.1287 ± 0.0011 | 0.9981 | yes |
| linear | 34 | a = -0.2296 ± 0.002, b = 1.954 ± 0.0018 | 0.997 | yes |
| logarithmic | 120 | a = -0.156 ± 0.0014, b = 1.729 ± 0.00047 | 0.9907 | yes |
| power | 150 | a = 1.729 ± 0.00047, b = -0.0866 ± 0.00077 | 0.9879 | yes |
| exponential_area | 360 | a = 1.877 ± 0.0011, b = -0.08673 ± 0.00077 | 0.972 | yes |
| constant | 13000 | a = 1.763 ± 0.00037 | 0 | yes |
| logistic | 22 | c = 854 ± 300000, k = -0.129 ± 0.095, x0 = -47.08 ± 2800 | 0.9981 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Held-out settings chosen: u, the same for a grid on its side = 0.471, where relaxation, shifted_power disagree most.

Can these settings decide between relaxation and shifted_power? Not in expectation: a BIC difference of 0.33 over all 11 settings, against a margin of 10; about 31x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 51) started

| Law | u, the same for a grid on its side | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| relaxation | 0.471 | 1.85 | 1.85 to 1.85 | 43 `1f80ed790db1` |
| shifted_power | 0.471 | 1.85 | 1.84 to 1.85 | 44 `bde581171326` |
| exponential | 0.471 | 1.85 | 1.84 to 1.85 | 45 `6a703598803f` |
| linear | 0.471 | 1.85 | 1.84 to 1.85 | 46 `89e354a99415` |
| logarithmic | 0.471 | 1.85 | 1.84 to 1.85 | 47 `53e87e18248d` |
| power | 0.471 | 1.85 | 1.84 to 1.85 | 48 `676bebcb170f` |
| exponential_area | 0.471 | 1.84 | 1.84 to 1.84 | 49 `5a1696ba4892` |
| constant | 0.471 | 1.76 | 1.76 to 1.76 | 50 `caab5d436227` |

### Held-out measurements

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.471 | 1 | 1.85 | ± 0.00172 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| relaxation | consistent | 0.33 | 1 of 1 |
| shifted_power | consistent | 0.23 | 1 of 1 |
| exponential | consistent | 0.13 | 1 of 1 |
| linear | consistent | 0.081 | 1 of 1 |
| logarithmic | consistent | 0.19 | 1 of 1 |
| power | consistent | 0.13 | 1 of 1 |
| exponential_area | rejected | 3.2e-05 | 0 of 1 |
| constant | rejected | 0 | 0 of 1 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| relaxation | 0 | c = 1.39 ± 0.063, a = 0.602 ± 0.056, tau = 1.713 ± 0.27 |
| shifted_power | 1.3 | c = 2.05 ± 0.024, a = -0.3241 ± 0.024, b = 0.623 ± 0.06 |
| exponential | 21 | a = 1.962 ± 0.0017, b = -0.1294 ± 0.001 |
| linear | 36 | a = -0.231 ± 0.0019, b = 1.955 ± 0.0016 |
| logarithmic | 120 | a = -0.1567 ± 0.0013, b = 1.729 ± 0.00047 |
| power | 150 | a = 1.729 ± 0.00047, b = -0.08705 ± 0.0007 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| relaxation | 0 | c = 1.39 ± 0.063, a = 0.602 ± 0.056, tau = 1.713 ± 0.27 | yes |
| shifted_power | 1.3 | c = 2.05 ± 0.024, a = -0.3241 ± 0.024, b = 0.623 ± 0.06 | yes |
| exponential | 21 | a = 1.962 ± 0.0017, b = -0.1294 ± 0.001 | yes |
| linear | 36 | a = -0.231 ± 0.0019, b = 1.955 ± 0.0016 | yes |
| logarithmic | 120 | a = -0.1567 ± 0.0013, b = 1.729 ± 0.00047 | yes |
| power | 150 | a = 1.729 ± 0.00047, b = -0.08705 ± 0.0007 | yes |
| exponential_area | 370 | a = 1.879 ± 0.001, b = -0.08794 ± 0.00072 | yes |
| constant | 15000 | a = 1.767 ± 0.00037 | yes |
| logistic | 24 | c = 668.3 ± 180000, k = -0.1298 ± 0.094, x0 = -44.91 ± 2100 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Verdict entry 53 `437db404b878`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
