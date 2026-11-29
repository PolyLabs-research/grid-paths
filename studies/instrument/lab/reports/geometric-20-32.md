# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; relaxation also passed but fits all the data 12.7 BIC points worse; logistic also passed but fits all the data 14.3 BIC points worse; logarithmic also passed but fits all the data 123.7 BIC points worse; power also passed but fits all the data 135.0 BIC points worse.

- Fitted to the fit settings (what was pre-registered): c = 2.009 ± 0.0094, a = -3.104 ± 0.75, b = -0.5729 ± 0.058.
- Refitted to every measured setting: c = 2.009 ± 0.0088, a = -3.108 ± 0.73, b = -0.5741 ± 0.056.
- Held out: 1 of 1 settings inside the 95% band; joint test p = 0.56.
- Robustness: 13 of 13 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-20`, ledger entry 32 `8130ea6e1201` |
| Asked | 2026-11-29T17:06:44+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-20.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-20-32.jsonl` |
| Questions in this ledger | 3 (this was number 3); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,200 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.8 | 0.115 | 0 |  |
| 150 | 100 | 1.83 | 0.0897 | 0 |  |
| 200 | 100 | 1.85 | 0.0733 | 0 |  |
| 300 | 100 | 1.89 | 0.0574 | 0 |  |
| 400 | 100 | 1.91 | 0.0417 | 0 |  |
| 600 | 100 | 1.94 | 0.0353 | 0 |  |
| 800 | 100 | 1.95 | 0.032 | 0 |  |
| 1200 | 100 | 1.96 | 0.0221 | 0 |  |

## Round 1: inconclusive

### Fits to 8 settings (log space)

best fit by BIC: relaxation (r2=0.9972).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| relaxation | 0 | c = 1.955 ± 0.0058, a = -0.2484 ± 0.015, tau = 228.2 ± 27 | 0.9972 | yes |
| logistic | 0.3 | c = 1.955 ± 0.0056, k = 0.004647 ± 0.00053, x0 = -421.5 ± 59 | 0.9967 | yes |
| shifted_power | 0.35 | c = 2.048 ± 0.044, a = -1.98 ± 0.82, b = -0.4425 ± 0.12 | 0.9966 | yes |
| logarithmic | 13 | a = 0.06895 ± 0.003, b = 1.486 ± 0.017 | 0.9709 | yes |
| power | 15 | a = 1.527 ± 0.014, b = 0.03635 ± 0.0016 | 0.9665 | yes |
| linear | 130 | a = 0.0001405 ± 6.8e-06, b = 1.823 ± 0.0039 | 0.765 | yes |
| exponential | 130 | a = 1.825 ± 0.0038, b = 7.267e-05 ± 3.5e-06 | 0.7559 | yes |
| exponential_area | 260 | a = 1.858 ± 0.0029, b = 4.712e-08 ± 2.7e-09 | 0.5361 | yes |
| constant | 550 | a = 1.889 ± 0.0024 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where relaxation, logistic, shifted_power disagree most.

Can these settings decide between relaxation and logistic? Not in expectation: a BIC difference of 0.03 over all 11 settings, against a margin of 10; about 340x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 45) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| relaxation | 2400 | 1.96 | 1.94 to 1.97 | 36 `7fef13de8667` |
| relaxation | 3200 | 1.96 | 1.94 to 1.97 | 36 `7fef13de8667` |
| relaxation | 4800 | 1.96 | 1.94 to 1.97 | 36 `7fef13de8667` |
| logistic | 2400 | 1.95 | 1.94 to 1.97 | 37 `8e2436643d5d` |
| logistic | 3200 | 1.95 | 1.94 to 1.97 | 37 `8e2436643d5d` |
| logistic | 4800 | 1.95 | 1.94 to 1.97 | 37 `8e2436643d5d` |
| shifted_power | 2400 | 1.98 | 1.96 to 2 | 38 `abe3a4bc8fc3` |
| shifted_power | 3200 | 1.99 | 1.97 to 2.02 | 38 `abe3a4bc8fc3` |
| shifted_power | 4800 | 2 | 1.97 to 2.03 | 38 `abe3a4bc8fc3` |
| logarithmic | 2400 | 2.02 | 2.01 to 2.04 | 39 `dd6866337859` |
| logarithmic | 3200 | 2.04 | 2.03 to 2.06 | 39 `dd6866337859` |
| logarithmic | 4800 | 2.07 | 2.05 to 2.09 | 39 `dd6866337859` |
| power | 2400 | 2.03 | 2.01 to 2.04 | 40 `f27261089872` |
| power | 3200 | 2.05 | 2.03 to 2.06 | 40 `f27261089872` |
| power | 4800 | 2.08 | 2.06 to 2.1 | 40 `f27261089872` |
| linear | 2400 | 2.16 | 2.13 to 2.19 | 41 `4b6927412fc1` |
| linear | 3200 | 2.27 | 2.24 to 2.31 | 41 `4b6927412fc1` |
| linear | 4800 | 2.5 | 2.44 to 2.56 | 41 `4b6927412fc1` |
| exponential | 2400 | 2.17 | 2.14 to 2.2 | 42 `3c88ce62715b` |
| exponential | 3200 | 2.3 | 2.26 to 2.35 | 42 `3c88ce62715b` |
| exponential | 4800 | 2.59 | 2.51 to 2.67 | 42 `3c88ce62715b` |
| exponential_area | 2400 | 2.44 | 2.37 to 2.51 | 43 `cbb9780877dd` |
| exponential_area | 3200 | 3.01 | 2.85 to 3.17 | 43 `cbb9780877dd` |
| exponential_area | 4800 | 5.5 | 4.87 to 6.21 | 43 `cbb9780877dd` |
| constant | 2400 | 1.89 | 1.88 to 1.89 | 44 `67ac32c05f6e` |
| constant | 3200 | 1.89 | 1.88 to 1.89 | 44 `67ac32c05f6e` |
| constant | 4800 | 1.89 | 1.88 to 1.89 | 44 `67ac32c05f6e` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.97 | 0.0135 | 0 |  |
| 3200 | 100 | 1.98 | 0.0108 | 0 |  |
| 4800 | 100 | 1.98 | 0.00843 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| relaxation | consistent | 0.014 | 0 of 3 |
| logistic | rejected | 0.0088 | 0 of 3 |
| shifted_power | consistent | 0.7 | 3 of 3 |
| logarithmic | rejected | 0 | 0 of 3 |
| power | rejected | 0 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors come from the scatter of the runs about their own setting's mean, pooled over the fit settings, and each test allows for how few runs that is (F(3, 792)).

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | c = 2.009 ± 0.0094, a = -3.104 ± 0.75, b = -0.5729 ± 0.058 |
| relaxation | 9.5 | c = 1.972 ± 0.003, a = -0.2408 ± 0.0096, tau = 299 ± 22 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.009 ± 0.0094, a = -3.104 ± 0.75, b = -0.5729 ± 0.058 | yes |
| relaxation | 9.5 | c = 1.972 ± 0.003, a = -0.2408 ± 0.0096, tau = 299 ± 22 | yes |
| logistic | 11 | c = 1.972 ± 0.003, k = 0.003543 ± 0.00026, x0 = -564 ± 50 | yes |
| logarithmic | 110 | a = 0.04858 ± 0.0014, b = 1.599 ± 0.0093 | yes |
| power | 120 | a = 1.626 ± 0.008, b = 0.02512 ± 0.00075 | yes |
| linear | 580 | a = 3.169e-05 ± 1.2e-06, b = 1.872 ± 0.0023 | yes |
| exponential | 590 | a = 1.873 ± 0.0023, b = 1.61e-05 ± 6.3e-07 | yes |
| exponential_area | 840 | a = 1.893 ± 0.002, b = 2.72e-09 ± 1.3e-10 | yes |
| constant | 1300 | a = 1.912 ± 0.0018 | yes |

Verdict entry 47 `2a4d5933cdbf`.

## Round 2: found

### Fits to 11 settings (log space)

best fit by BIC: shifted_power (r2=0.9961).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.009 ± 0.0094, a = -3.104 ± 0.75, b = -0.5729 ± 0.058 | 0.9961 | yes |
| relaxation | 9.5 | c = 1.972 ± 0.003, a = -0.2408 ± 0.0096, tau = 299 ± 22 | 0.9886 | yes |
| logistic | 11 | c = 1.972 ± 0.003, k = 0.003543 ± 0.00026, x0 = -564 ± 50 | 0.9874 | yes |
| logarithmic | 110 | a = 0.04858 ± 0.0014, b = 1.599 ± 0.0093 | 0.9036 | yes |
| power | 120 | a = 1.626 ± 0.008, b = 0.02512 ± 0.00075 | 0.8955 | yes |
| linear | 580 | a = 3.169e-05 ± 1.2e-06, b = 1.872 ± 0.0023 | 0.5318 | yes |
| exponential | 590 | a = 1.873 ± 0.0023, b = 1.61e-05 ± 6.3e-07 | 0.5248 | yes |
| exponential_area | 840 | a = 1.893 ± 0.002, b = 2.72e-09 ± 1.3e-10 | 0.3253 | yes |
| constant | 1300 | a = 1.912 ± 0.0018 | 0 | yes |

Held-out settings chosen: side of the grid = 1600, where shifted_power, relaxation disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 31 over all 12 settings, against a margin of 10.

### Predictions, recorded before the run (entry 58) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 1600 | 1.96 | 1.96 to 1.97 | 49 `6b2f121c773c` |
| relaxation | 1600 | 1.97 | 1.97 to 1.98 | 50 `ae2bd9a3a58b` |
| logistic | 1600 | 1.97 | 1.97 to 1.98 | 51 `5394c1573450` |
| logarithmic | 1600 | 1.96 | 1.95 to 1.96 | 52 `b5fe5b4aedb1` |
| power | 1600 | 1.96 | 1.95 to 1.96 | 53 `bdf3bac8e16b` |
| linear | 1600 | 1.92 | 1.92 to 1.93 | 54 `7d9dd29c8a02` |
| exponential | 1600 | 1.92 | 1.92 to 1.93 | 55 `7deca8fb7235` |
| exponential_area | 1600 | 1.91 | 1.9 to 1.91 | 56 `da4974f7c6f1` |
| constant | 1600 | 1.91 | 1.91 to 1.92 | 57 `d2d303eeaf85` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 1600 | 100 | 1.96 | 0.017 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.56 | 1 of 1 |
| relaxation | consistent | 0.11 | 1 of 1 |
| logistic | consistent | 0.11 | 1 of 1 |
| logarithmic | consistent | 0.68 | 1 of 1 |
| power | consistent | 0.58 | 1 of 1 |
| linear | rejected | 1.9e-09 | 0 of 1 |
| exponential | rejected | 8.2e-10 | 0 of 1 |
| exponential_area | rejected | 0 | 0 of 1 |
| constant | rejected | 0 | 0 of 1 |

The errors come from the scatter of the runs about their own setting's mean, pooled over the fit settings, and each test allows for how few runs that is (F(1, 1089)).

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | c = 2.009 ± 0.0088, a = -3.108 ± 0.73, b = -0.5741 ± 0.056 |
| relaxation | 13 | c = 1.97 ± 0.0026, a = -0.2409 ± 0.0095, tau = 289.9 ± 20 |
| logistic | 14 | c = 1.97 ± 0.0026, k = 0.003653 ± 0.00025, x0 = -546.5 ± 47 |
| logarithmic | 120 | a = 0.04872 ± 0.0013, b = 1.599 ± 0.0088 |
| power | 140 | a = 1.625 ± 0.0076, b = 0.02521 ± 0.0007 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.009 ± 0.0088, a = -3.108 ± 0.73, b = -0.5741 ± 0.056 | yes |
| relaxation | 13 | c = 1.97 ± 0.0026, a = -0.2409 ± 0.0095, tau = 289.9 ± 20 | yes |
| logistic | 14 | c = 1.97 ± 0.0026, k = 0.003653 ± 0.00025, x0 = -546.5 ± 47 | yes |
| logarithmic | 120 | a = 0.04872 ± 0.0013, b = 1.599 ± 0.0088 | yes |
| power | 140 | a = 1.625 ± 0.0076, b = 0.02521 ± 0.0007 | yes |
| linear | 670 | a = 3.228e-05 ± 1.2e-06, b = 1.875 ± 0.0022 | yes |
| exponential | 680 | a = 1.876 ± 0.0022, b = 1.634e-05 ± 6e-07 | yes |
| exponential_area | 1000 | a = 1.898 ± 0.0018, b = 2.658e-09 ± 1.3e-10 | yes |
| constant | 1400 | a = 1.916 ± 0.0016 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | found | yes |
| without the 2 smallest | shifted_power | found | yes |
| without 100 | shifted_power | found | yes |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | found | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | inconclusive | yes |
| without 1200 | shifted_power | inconclusive | yes |
| without 2400 | shifted_power | found | yes |
| without 3200 | shifted_power | found | yes |
| without 4800 | shifted_power | inconclusive | yes |

Verdict entry 60 `b89775e883b8`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
