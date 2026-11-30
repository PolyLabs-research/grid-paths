# How does limit of the reading depend on u, the same for a grid on its side?

**Verdict: inconclusive** (leading: relaxation)

relaxation leads, but 1 rival(s) that also passed are too close to rule out on all the data (BIC shifted_power +0.1).

| | |
| --- | --- |
| Question | `n-turned`, ledger entry 0 `4fffad34b5c6` |
| Asked | 2026-11-30T02:12:10+00:00 |
| x, y | u, the same for a grid on its side; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/shape-turned/lab/questions/n-turned.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `6f879fcebf` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/n-turned-0.jsonl` |
| Questions in this ledger | 1 (this was number 1); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.403 | 1 | 1.87 | ± 0.00201 (given) | 0 |  |
| 0.471 | 1 | 1.85 | ± 0.00178 (given) | 0 |  |
| 0.629 | 1 | 1.81 | ± 0.00145 (given) | 0 |  |
| 0.715 | 1 | 1.79 | ± 0.00135 (given) | 0 |  |
| 0.879 | 1 | 1.76 | ± 0.00119 (given) | 0 |  |

## Round 1: inconclusive

### Fits to 5 settings (log space)

best fit by BIC: logarithmic (r2=0.9977); chosen over a richer law within the 6-point Occam window.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| logarithmic | 5.4 | a = -0.1384 ± 0.0025, b = 1.744 ± 0.0012 | 0.9977 | yes |
| relaxation | 0 | c = 1.573 ± 0.061, a = 0.431 ± 0.046, tau = 1.059 ± 0.28 | 1 | yes |
| shifted_power | 0.056 | c = 2.154 ± 0.13, a = -0.4148 ± 0.13, b = 0.4063 ± 0.15 | 1 | yes |
| power | 8.2 | a = 1.745 ± 0.0012, b = -0.07627 ± 0.0014 | 0.9968 | yes |
| exponential | 9.5 | a = 1.958 ± 0.003, b = -0.122 ± 0.0022 | 0.9964 | yes |
| linear | 13 | a = -0.2202 ± 0.004, b = 1.952 ± 0.0028 | 0.9952 | yes |
| exponential_area | 88 | a = 1.884 ± 0.0017, b = -0.09127 ± 0.0017 | 0.9709 | yes |
| constant | 3100 | a = 1.804 ± 0.00066 | 0 | yes |
| logistic | 11 | c = 621.9 ± 430000, k = -0.1224 ± 0.25, x0 = -47.06 ± 5800 | 0.9964 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Held-out settings chosen: u, the same for a grid on its side = 0.943, 0.985, 1, where logarithmic, relaxation, shifted_power, power, exponential disagree most.

Can these settings decide between logarithmic and relaxation? Not in expectation: a BIC difference of 2.5 over all 8 settings, against a margin of 10; about 19x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 12) started

| Law | u, the same for a grid on its side | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| logarithmic | 0.943 | 1.75 | 1.75 to 1.75 | 4 `7e8569b954d6` |
| logarithmic | 0.985 | 1.75 | 1.74 to 1.75 | 4 `7e8569b954d6` |
| logarithmic | 1 | 1.74 | 1.74 to 1.75 | 4 `7e8569b954d6` |
| relaxation | 0.943 | 1.75 | 1.75 to 1.75 | 5 `b04c744f4aed` |
| relaxation | 0.985 | 1.74 | 1.74 to 1.75 | 5 `b04c744f4aed` |
| relaxation | 1 | 1.74 | 1.74 to 1.75 | 5 `b04c744f4aed` |
| shifted_power | 0.943 | 1.75 | 1.75 to 1.75 | 6 `1c597e695d1e` |
| shifted_power | 0.985 | 1.74 | 1.74 to 1.75 | 6 `1c597e695d1e` |
| shifted_power | 1 | 1.74 | 1.73 to 1.74 | 6 `1c597e695d1e` |
| power | 0.943 | 1.75 | 1.75 to 1.76 | 7 `af813579beec` |
| power | 0.985 | 1.75 | 1.75 to 1.75 | 7 `af813579beec` |
| power | 1 | 1.75 | 1.74 to 1.75 | 7 `af813579beec` |
| exponential | 0.943 | 1.75 | 1.74 to 1.75 | 8 `9ba1299800b5` |
| exponential | 0.985 | 1.74 | 1.73 to 1.74 | 8 `9ba1299800b5` |
| exponential | 1 | 1.73 | 1.73 to 1.74 | 8 `9ba1299800b5` |
| linear | 0.943 | 1.74 | 1.74 to 1.75 | 9 `62b22a254ab8` |
| linear | 0.985 | 1.74 | 1.73 to 1.74 | 9 `62b22a254ab8` |
| linear | 1 | 1.73 | 1.73 to 1.73 | 9 `62b22a254ab8` |
| exponential_area | 0.943 | 1.74 | 1.73 to 1.74 | 10 `6ec94e27c925` |
| exponential_area | 0.985 | 1.72 | 1.72 to 1.73 | 10 `6ec94e27c925` |
| exponential_area | 1 | 1.72 | 1.72 to 1.72 | 10 `6ec94e27c925` |
| constant | 0.943 | 1.8 | 1.8 to 1.8 | 11 `ab765e145040` |
| constant | 0.985 | 1.8 | 1.8 to 1.8 | 11 `ab765e145040` |
| constant | 1 | 1.8 | 1.8 to 1.8 | 11 `ab765e145040` |

### Held-out measurements

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.943 | 1 | 1.75 | ± 0.00105 (given) | 0 |  |
| 0.985 | 1 | 1.74 | ± 0.00102 (given) | 0 |  |
| 1 | 1 | 1.74 | ± 0.00105 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| logarithmic | consistent | 0.087 | 2 of 3 |
| relaxation | consistent | 0.81 | 3 of 3 |
| shifted_power | consistent | 0.79 | 3 of 3 |
| power | consistent | 0.016 | 1 of 3 |
| exponential | rejected | 3.3e-05 | 0 of 3 |
| linear | rejected | 2.3e-06 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| relaxation | 0 | c = 1.582 ± 0.031, a = 0.4236 ± 0.02, tau = 1.023 ± 0.15 |
| shifted_power | 0.11 | c = 2.218 ± 0.12, a = -0.477 ± 0.12, b = 0.3402 ± 0.098 |
| logarithmic | 11 | a = -0.1426 ± 0.0017, b = 1.742 ± 0.00056 |
| power | 17 | a = 1.742 ± 0.00056, b = -0.07924 ± 0.00092 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| relaxation | 0 | c = 1.582 ± 0.031, a = 0.4236 ± 0.02, tau = 1.023 ± 0.15 | yes |
| shifted_power | 0.11 | c = 2.218 ± 0.12, a = -0.477 ± 0.12, b = 0.3402 ± 0.098 | yes |
| logarithmic | 11 | a = -0.1426 ± 0.0017, b = 1.742 ± 0.00056 | yes |
| power | 17 | a = 1.742 ± 0.00056, b = -0.07924 ± 0.00092 | yes |
| exponential | 31 | a = 1.948 ± 0.0022, b = -0.1135 ± 0.0013 | yes |
| linear | 41 | a = -0.2032 ± 0.0024, b = 1.942 ± 0.0021 | yes |
| exponential_area | 210 | a = 1.873 ± 0.0013, b = -0.07566 ± 0.00089 | yes |
| constant | 7400 | a = 1.772 ± 0.00044 | yes |
| logistic | 34 | c = 801.4 ± 470000, k = -0.1138 ± 0.15, x0 = -52.88 ± 5300 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Verdict entry 14 `c21f49c5122a`.

## Round 2: inconclusive

### Fits to 8 settings (log space)

best fit by BIC: relaxation (r2=0.9999).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| relaxation | 0 | c = 1.582 ± 0.031, a = 0.4236 ± 0.02, tau = 1.023 ± 0.15 | 0.9999 | yes |
| shifted_power | 0.11 | c = 2.218 ± 0.12, a = -0.477 ± 0.12, b = 0.3402 ± 0.098 | 0.9998 | yes |
| logarithmic | 11 | a = -0.1426 ± 0.0017, b = 1.742 ± 0.00056 | 0.9982 | yes |
| power | 17 | a = 1.742 ± 0.00056, b = -0.07924 ± 0.00092 | 0.9973 | yes |
| exponential | 31 | a = 1.948 ± 0.0022, b = -0.1135 ± 0.0013 | 0.9954 | yes |
| linear | 41 | a = -0.2032 ± 0.0024, b = 1.942 ± 0.0021 | 0.9941 | yes |
| exponential_area | 210 | a = 1.873 ± 0.0013, b = -0.07566 ± 0.00089 | 0.9709 | yes |
| constant | 7400 | a = 1.772 ± 0.00044 | 0 | yes |
| logistic | 34 | c = 801.4 ± 470000, k = -0.1138 ± 0.15, x0 = -52.88 ± 5300 | 0.9954 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Held-out settings chosen: u, the same for a grid on its side = 0.546, where relaxation, shifted_power disagree most.

Can these settings decide between relaxation and shifted_power? Not in expectation: a BIC difference of 0.29 over all 9 settings, against a margin of 10; about 34x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 24) started

| Law | u, the same for a grid on its side | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| relaxation | 0.546 | 1.83 | 1.83 to 1.83 | 16 `2bb068d620d8` |
| shifted_power | 0.546 | 1.83 | 1.83 to 1.83 | 17 `d84b48dddddd` |
| logarithmic | 0.546 | 1.83 | 1.83 to 1.83 | 18 `1dd965abe2cf` |
| power | 0.546 | 1.83 | 1.83 to 1.83 | 19 `1d642755df28` |
| exponential | 0.546 | 1.83 | 1.83 to 1.83 | 20 `1bde725e6afb` |
| linear | 0.546 | 1.83 | 1.83 to 1.83 | 21 `5fb7e6f021f9` |
| exponential_area | 0.546 | 1.83 | 1.83 to 1.83 | 22 `48b19ea5c457` |
| constant | 0.546 | 1.77 | 1.77 to 1.77 | 23 `cc903c067387` |

### Held-out measurements

| u, the same for a grid on its side | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.546 | 1 | 1.83 | ± 0.0016 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| relaxation | consistent | 0.95 | 1 of 1 |
| shifted_power | consistent | 0.86 | 1 of 1 |
| logarithmic | consistent | 0.35 | 1 of 1 |
| power | consistent | 0.25 | 1 of 1 |
| exponential | consistent | 0.53 | 1 of 1 |
| linear | consistent | 0.52 | 1 of 1 |
| exponential_area | consistent | 0.46 | 1 of 1 |
| constant | rejected | 0 | 0 of 1 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| relaxation | 0 | c = 1.582 ± 0.031, a = 0.4233 ± 0.019, tau = 1.022 ± 0.15 |
| shifted_power | 0.14 | c = 2.214 ± 0.12, a = -0.4735 ± 0.12, b = 0.3434 ± 0.096 |
| logarithmic | 11 | a = -0.1431 ± 0.0016, b = 1.742 ± 0.00056 |
| power | 18 | a = 1.742 ± 0.00056, b = -0.07963 ± 0.00086 |
| exponential | 32 | a = 1.948 ± 0.002, b = -0.1132 ± 0.0012 |
| linear | 41 | a = -0.2026 ± 0.0022, b = 1.941 ± 0.0019 |
| exponential_area | 210 | a = 1.873 ± 0.0012, b = -0.07541 ± 0.00082 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| relaxation | 0 | c = 1.582 ± 0.031, a = 0.4233 ± 0.019, tau = 1.022 ± 0.15 | yes |
| shifted_power | 0.14 | c = 2.214 ± 0.12, a = -0.4735 ± 0.12, b = 0.3434 ± 0.096 | yes |
| logarithmic | 11 | a = -0.1431 ± 0.0016, b = 1.742 ± 0.00056 | yes |
| power | 18 | a = 1.742 ± 0.00056, b = -0.07963 ± 0.00086 | yes |
| exponential | 32 | a = 1.948 ± 0.002, b = -0.1132 ± 0.0012 | yes |
| linear | 41 | a = -0.2026 ± 0.0022, b = 1.941 ± 0.0019 | yes |
| exponential_area | 210 | a = 1.873 ± 0.0012, b = -0.07541 ± 0.00082 | yes |
| constant | 8700 | a = 1.776 ± 0.00043 | yes |
| logistic | 34 | c = 693 ± 350000, k = -0.1135 ± 0.15, x0 = -51.72 ± 4600 | no: ill-conditioned fit (cancelling terms or unidentifiable constants) |

Verdict entry 26 `c819516a1f29`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
