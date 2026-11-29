# How does limit of the reading depend on skewness of the numbers?

**Verdict: inconclusive** (leading: relaxation)

relaxation leads, but 1 rival(s) that also passed are too close to rule out on all the data (BIC logistic +0.2).

| | |
| --- | --- |
| Question | `skewness-with-bell`, ledger entry 281 `b4e5d22622a8` |
| Asked | 2026-11-29T19:35:20+00:00 |
| x, y | skewness of the numbers; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/questions/skewness-with-bell.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `330d1e27ed`; Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/skewness-with-bell-281.jsonl` |
| Questions in this ledger | 17 (this was number 17); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| skewness of the numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1.74 | ± 0.00374 (given) | 0 |  |
| 0.354 | 1 | 1.8 | ± 0.00447 (given) | 0 |  |
| 0.5 | 1 | 1.83 | ± 0.00519 (given) | 0 |  |
| 0.595 | 1 | 1.84 | ± 0.00499 (given) | 0 |  |
| 0.707 | 1 | 1.85 | ± 0.00369 (given) | 0 |  |
| 1 | 1 | 1.9 | ± 0.00581 (given) | 0 |  |
| 1.19 | 1 | 1.92 | ± 0.00636 (given) | 0 |  |
| 1.41 | 1 | 1.94 | ± 0.00541 (given) | 0 |  |
| 2 | 1 | 2 | ± 0.00668 (given) | 0 |  |

## Round 1: inconclusive

### Fits to 9 settings (log space)

best fit by BIC: relaxation (r2=0.9987).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| relaxation | 0 | c = 2.245 ± 0.075, a = -0.5048 ± 0.073, tau = 2.779 ± 0.55 | 0.9987 | yes |
| logistic | 0.045 | c = 2.185 ± 0.052, k = 0.5048 ± 0.071, x0 = -2.706 ± 0.17 | 0.9986 | yes |
| linear | 25 | a = 0.1343 ± 0.0031, b = 1.752 ± 0.0027 | 0.985 | yes |
| exponential | 37 | a = 1.755 ± 0.0026, b = 0.07132 ± 0.0016 | 0.979 | yes |
| exponential_area | 430 | a = 1.8 ± 0.002, b = 0.03262 ± 0.00083 | 0.7778 | yes |
| constant | 2000 | a = 1.849 ± 0.0016 | 0 | yes |
| logarithmic | - | a = 1 ± -, b = 1 ± - | - | no: logarithmic needs every x > 0 |
| power | - | a = 1 ± -, b = 1 ± - | - | no: power needs every x > 0 |
| shifted_power | - | c = 1.742 ± -, a = 0.1483 ± -, b = 0.8297 ± - | - | no: shifted_power needs every x > 0 |

Held-out settings chosen: skewness of the numbers = 2.38, 2.83, 3.36, where relaxation, logistic disagree most.

Can these settings decide between relaxation and logistic? Not in expectation: a BIC difference of 0.23 over all 12 settings, against a margin of 10; about 43x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 291) started

| Law | skewness of the numbers | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| relaxation | 2.38 | 2.03 | 2.01 to 2.05 | 285 `b892ab208861` |
| relaxation | 2.83 | 2.06 | 2.04 to 2.09 | 285 `b892ab208861` |
| relaxation | 3.36 | 2.09 | 2.06 to 2.13 | 285 `b892ab208861` |
| logistic | 2.38 | 2.03 | 2.01 to 2.05 | 286 `1a96cb30bd13` |
| logistic | 2.83 | 2.06 | 2.03 to 2.08 | 286 `1a96cb30bd13` |
| logistic | 3.36 | 2.09 | 2.05 to 2.12 | 286 `1a96cb30bd13` |
| linear | 2.38 | 2.07 | 2.06 to 2.08 | 287 `6c4d7d976d0b` |
| linear | 2.83 | 2.13 | 2.12 to 2.15 | 287 `6c4d7d976d0b` |
| linear | 3.36 | 2.2 | 2.19 to 2.22 | 287 `6c4d7d976d0b` |
| exponential | 2.38 | 2.08 | 2.07 to 2.09 | 288 `28bf2e6a6601` |
| exponential | 2.83 | 2.15 | 2.13 to 2.16 | 288 `28bf2e6a6601` |
| exponential | 3.36 | 2.23 | 2.21 to 2.25 | 288 `28bf2e6a6601` |
| exponential_area | 2.38 | 2.16 | 2.15 to 2.18 | 289 `1fa520dd5399` |
| exponential_area | 2.83 | 2.34 | 2.31 to 2.36 | 289 `1fa520dd5399` |
| exponential_area | 3.36 | 2.6 | 2.56 to 2.65 | 289 `1fa520dd5399` |
| constant | 2.38 | 1.85 | 1.85 to 1.85 | 290 `3839cb6df71a` |
| constant | 2.83 | 1.85 | 1.85 to 1.85 | 290 `3839cb6df71a` |
| constant | 3.36 | 1.85 | 1.85 to 1.85 | 290 `3839cb6df71a` |

### Held-out measurements

| skewness of the numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2.38 | 1 | 2.04 | ± 0.0088 (given) | 0 |  |
| 2.83 | 1 | 2.06 | ± 0.0076 (given) | 0 |  |
| 3.36 | 1 | 2.09 | ± 0.0101 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| relaxation | consistent | 0.93 | 3 of 3 |
| logistic | consistent | 0.96 | 3 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| logistic | 0 | c = 2.194 ± 0.023, k = 0.4946 ± 0.037, x0 = -2.722 ± 0.12 |
| relaxation | 0.1 | c = 2.236 ± 0.031, a = -0.4954 ± 0.029, tau = 2.704 ± 0.26 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| logistic | 0 | c = 2.194 ± 0.023, k = 0.4946 ± 0.037, x0 = -2.722 ± 0.12 | yes |
| relaxation | 0.1 | c = 2.236 ± 0.031, a = -0.4954 ± 0.029, tau = 2.704 ± 0.26 | yes |
| linear | 110 | a = 0.1132 ± 0.0019, b = 1.764 ± 0.0023 | yes |
| exponential | 150 | a = 1.769 ± 0.0022, b = 0.05817 ± 0.00097 | yes |
| exponential_area | 930 | a = 1.821 ± 0.0018, b = 0.01661 ± 0.00031 | yes |
| constant | 3700 | a = 1.872 ± 0.0015 | yes |
| logarithmic | - | a = 1 ± -, b = 1 ± - | no: logarithmic needs every x > 0 |
| power | - | a = 1 ± -, b = 1 ± - | no: power needs every x > 0 |
| shifted_power | - | c = 1.727 ± -, a = 0.1672 ± -, b = 0.6627 ± - | no: shifted_power needs every x > 0 |

Verdict entry 293 `e00530317872`.

## Round 2: inconclusive

### Fits to 12 settings (log space)

best fit by BIC: logistic (r2=0.9992).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| logistic | 0 | c = 2.194 ± 0.023, k = 0.4946 ± 0.037, x0 = -2.722 ± 0.12 | 0.9992 | yes |
| relaxation | 0.1 | c = 2.236 ± 0.031, a = -0.4954 ± 0.029, tau = 2.704 ± 0.26 | 0.9992 | yes |
| linear | 110 | a = 0.1132 ± 0.0019, b = 1.764 ± 0.0023 | 0.9687 | yes |
| exponential | 150 | a = 1.769 ± 0.0022, b = 0.05817 ± 0.00097 | 0.9581 | yes |
| exponential_area | 930 | a = 1.821 ± 0.0018, b = 0.01661 ± 0.00031 | 0.7492 | yes |
| constant | 3700 | a = 1.872 ± 0.0015 | 0 | yes |
| logarithmic | - | a = 1 ± -, b = 1 ± - | - | no: logarithmic needs every x > 0 |
| power | - | a = 1 ± -, b = 1 ± - | - | no: power needs every x > 0 |
| shifted_power | - | c = 1.727 ± -, a = 0.1672 ± -, b = 0.6627 ± - | - | no: shifted_power needs every x > 0 |

Held-out settings chosen: skewness of the numbers = 0.42, 0.841, 1.68, where logistic, relaxation disagree most.

Can these settings decide between logistic and relaxation? Not in expectation: a BIC difference of 0.2 over all 15 settings, against a margin of 10; about 49x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 301) started

| Law | skewness of the numbers | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| logistic | 0.42 | 1.81 | 1.81 to 1.81 | 295 `63fadb50242e` |
| logistic | 0.841 | 1.87 | 1.87 to 1.88 | 295 `63fadb50242e` |
| logistic | 1.68 | 1.97 | 1.97 to 1.98 | 295 `63fadb50242e` |
| relaxation | 0.42 | 1.81 | 1.81 to 1.82 | 296 `a9bbccabcdd3` |
| relaxation | 0.841 | 1.87 | 1.87 to 1.88 | 296 `a9bbccabcdd3` |
| relaxation | 1.68 | 1.97 | 1.96 to 1.97 | 296 `a9bbccabcdd3` |
| linear | 0.42 | 1.81 | 1.81 to 1.82 | 297 `a3ab7dff35b7` |
| linear | 0.841 | 1.86 | 1.86 to 1.86 | 297 `a3ab7dff35b7` |
| linear | 1.68 | 1.95 | 1.95 to 1.96 | 297 `a3ab7dff35b7` |
| exponential | 0.42 | 1.81 | 1.81 to 1.82 | 298 `1106ad6f1266` |
| exponential | 0.841 | 1.86 | 1.85 to 1.86 | 298 `1106ad6f1266` |
| exponential | 1.68 | 1.95 | 1.95 to 1.96 | 298 `1106ad6f1266` |
| exponential_area | 0.42 | 1.83 | 1.82 to 1.83 | 299 `02be8c268290` |
| exponential_area | 0.841 | 1.84 | 1.84 to 1.85 | 299 `02be8c268290` |
| exponential_area | 1.68 | 1.91 | 1.91 to 1.91 | 299 `02be8c268290` |
| constant | 0.42 | 1.87 | 1.87 to 1.87 | 300 `8c78c406b006` |
| constant | 0.841 | 1.87 | 1.87 to 1.87 | 300 `8c78c406b006` |
| constant | 1.68 | 1.87 | 1.87 to 1.87 | 300 `8c78c406b006` |

### Held-out measurements

| skewness of the numbers | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.42 | 1 | 1.81 | ± 0.00528 (given) | 0 |  |
| 0.841 | 1 | 1.87 | ± 0.00481 (given) | 0 |  |
| 1.68 | 1 | 1.97 | ± 0.00548 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| logistic | consistent | 0.81 | 3 of 3 |
| relaxation | consistent | 0.89 | 3 of 3 |
| linear | consistent | 0.03 | 2 of 3 |
| exponential | rejected | 0.0038 | 1 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 1 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| relaxation | 0 | c = 2.237 ± 0.031, a = -0.496 ± 0.029, tau = 2.73 ± 0.26 |
| logistic | 0.22 | c = 2.195 ± 0.023, k = 0.4896 ± 0.035, x0 = -2.75 ± 0.12 |
| linear | 120 | a = 0.1139 ± 0.0018, b = 1.766 ± 0.0021 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| relaxation | 0 | c = 2.237 ± 0.031, a = -0.496 ± 0.029, tau = 2.73 ± 0.26 | yes |
| logistic | 0.22 | c = 2.195 ± 0.023, k = 0.4896 ± 0.035, x0 = -2.75 ± 0.12 | yes |
| linear | 120 | a = 0.1139 ± 0.0018, b = 1.766 ± 0.0021 | yes |
| exponential | 160 | a = 1.77 ± 0.0021, b = 0.0586 ± 0.00093 | yes |
| exponential_area | 1100 | a = 1.825 ± 0.0016, b = 0.01696 ± 0.00031 | yes |
| constant | 4200 | a = 1.875 ± 0.0014 | yes |
| logarithmic | - | a = 1 ± -, b = 1 ± - | no: logarithmic needs every x > 0 |
| power | - | a = 1 ± -, b = 1 ± - | no: power needs every x > 0 |
| shifted_power | - | c = 1.725 ± -, a = 0.1682 ± -, b = 0.6627 ± - | no: shifted_power needs every x > 0 |

Verdict entry 303 `ceb4739ec2c3`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
