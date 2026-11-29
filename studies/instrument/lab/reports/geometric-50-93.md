# How does reading depend on side of the grid?

**Verdict: found**: shifted_power, `y = c + a*x**b`

shifted_power passed its held-out test; every other law was rejected.

- Fitted to the fit settings (what was pre-registered): c = 2.025 ± 0.034, a = -1.837 ± 0.86, b = -0.4752 ± 0.13.
- Refitted to every measured setting: c = 2.009 ± 0.0091, a = -2.334 ± 0.58, b = -0.5438 ± 0.061.
- Held out: 3 of 3 settings inside the 95% band; joint test p = 0.93.
- Robustness: 10 of 10 reduced fits (smallest settings dropped, each setting left out) lead with the same law.

| | |
| --- | --- |
| Question | `geometric-50`, ledger entry 93 `4434694f5f83` |
| Asked | 2026-11-29T17:13:51+00:00 |
| x, y | side of the grid; reading |
| Experiment | `/home/michael/Documents/dev/grid-paths/studies/instrument/lab/questions/geometric-50.py:run`; 100 runs per setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `88b4922b27` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/geometric-50-93.jsonl` |
| Questions in this ledger | 6 (this was number 6); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 1,100 |

## The fit settings

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 100 | 100 | 1.82 | 0.104 | 0 |  |
| 150 | 100 | 1.86 | 0.0802 | 0 |  |
| 200 | 100 | 1.87 | 0.0686 | 0 |  |
| 300 | 100 | 1.9 | 0.0468 | 0 |  |
| 400 | 100 | 1.92 | 0.0365 | 0 |  |
| 600 | 100 | 1.94 | 0.0287 | 0 |  |
| 800 | 100 | 1.95 | 0.0256 | 0 |  |
| 1200 | 100 | 1.96 | 0.0223 | 0 |  |

## Round 1: found

### Fits to 8 settings (log space)

best fit by BIC: shifted_power (r2=0.9971).

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| shifted_power | 0 | c = 2.025 ± 0.034, a = -1.837 ± 0.86, b = -0.4752 ± 0.13 | 0.9971 | yes |
| relaxation | 2.2 | c = 1.957 ± 0.005, a = -0.2072 ± 0.014, tau = 223 ± 28 | 0.9925 | yes |
| logistic | 2.5 | c = 1.956 ± 0.0049, k = 0.004703 ± 0.00058, x0 = -459.3 ± 69 | 0.9918 | yes |
| logarithmic | 12 | a = 0.057 ± 0.0026, b = 1.57 ± 0.016 | 0.9686 | yes |
| power | 13 | a = 1.598 ± 0.013, b = 0.02986 ± 0.0014 | 0.9649 | yes |
| linear | 110 | a = 0.0001159 ± 6.1e-06, b = 1.848 ± 0.0035 | 0.7637 | yes |
| exponential | 110 | a = 1.85 ± 0.0034, b = 5.975e-05 ± 3.1e-06 | 0.7564 | yes |
| exponential_area | 220 | a = 1.877 ± 0.0026, b = 3.89e-08 ± 2.4e-09 | 0.5407 | yes |
| constant | 470 | a = 1.902 ± 0.0021 | 0 | yes |

Held-out settings chosen: side of the grid = 2400, 3200, 4800, where shifted_power, relaxation, logistic disagree most.

Can these settings decide between shifted_power and relaxation? Yes, in expectation: a BIC difference of 15 over all 11 settings, against a margin of 10.

### Predictions, recorded before the run (entry 106) started

| Law | side of the grid | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| shifted_power | 2400 | 1.98 | 1.96 to 2 | 97 `b2b8f6b7538c` |
| shifted_power | 3200 | 1.99 | 1.97 to 2.01 | 97 `b2b8f6b7538c` |
| shifted_power | 4800 | 1.99 | 1.97 to 2.02 | 97 `b2b8f6b7538c` |
| relaxation | 2400 | 1.96 | 1.95 to 1.97 | 98 `8a524e413524` |
| relaxation | 3200 | 1.96 | 1.95 to 1.97 | 98 `8a524e413524` |
| relaxation | 4800 | 1.96 | 1.95 to 1.97 | 98 `8a524e413524` |
| logistic | 2400 | 1.96 | 1.95 to 1.97 | 99 `35839ffaffaa` |
| logistic | 3200 | 1.96 | 1.95 to 1.97 | 99 `35839ffaffaa` |
| logistic | 4800 | 1.96 | 1.95 to 1.97 | 99 `35839ffaffaa` |
| logarithmic | 2400 | 2.01 | 2 to 2.02 | 100 `8bf580f1c4a9` |
| logarithmic | 3200 | 2.03 | 2.02 to 2.04 | 100 `8bf580f1c4a9` |
| logarithmic | 4800 | 2.05 | 2.04 to 2.07 | 100 `8bf580f1c4a9` |
| power | 2400 | 2.02 | 2 to 2.03 | 101 `80cab97d948e` |
| power | 3200 | 2.03 | 2.02 to 2.05 | 101 `80cab97d948e` |
| power | 4800 | 2.06 | 2.04 to 2.07 | 101 `80cab97d948e` |
| linear | 2400 | 2.13 | 2.1 to 2.15 | 102 `ef89a858369a` |
| linear | 3200 | 2.22 | 2.19 to 2.25 | 102 `ef89a858369a` |
| linear | 4800 | 2.4 | 2.35 to 2.46 | 102 `ef89a858369a` |
| exponential | 2400 | 2.14 | 2.11 to 2.16 | 103 `80191849a9bd` |
| exponential | 3200 | 2.24 | 2.2 to 2.28 | 103 `80191849a9bd` |
| exponential | 4800 | 2.46 | 2.4 to 2.53 | 103 `80191849a9bd` |
| exponential_area | 2400 | 2.35 | 2.29 to 2.41 | 104 `09234dc6c67c` |
| exponential_area | 3200 | 2.8 | 2.67 to 2.93 | 104 `09234dc6c67c` |
| exponential_area | 4800 | 4.6 | 4.13 to 5.12 | 104 `09234dc6c67c` |
| constant | 2400 | 1.9 | 1.9 to 1.91 | 105 `173bcbc0837b` |
| constant | 3200 | 1.9 | 1.9 to 1.91 | 105 `173bcbc0837b` |
| constant | 4800 | 1.9 | 1.9 to 1.91 | 105 `173bcbc0837b` |

### Held-out measurements

| side of the grid | Runs | reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 2400 | 100 | 1.98 | 0.0135 | 0 |  |
| 3200 | 100 | 1.98 | 0.0107 | 0 |  |
| 4800 | 100 | 1.98 | 0.00848 | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| shifted_power | consistent | 0.93 | 3 of 3 |
| relaxation | rejected | 0.0023 | 0 of 3 |
| logistic | rejected | 0.0014 | 0 of 3 |
| logarithmic | rejected | 1.2e-11 | 0 of 3 |
| power | rejected | 3.2e-12 | 0 of 3 |
| linear | rejected | 0 | 0 of 3 |
| exponential | rejected | 0 | 0 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 0 of 3 |

The errors come from the scatter of the runs about their own setting's mean, pooled over the fit settings, and each test allows for how few runs that is (F(3, 792)).

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| shifted_power | 0 | c = 2.009 ± 0.0091, a = -2.334 ± 0.58, b = -0.5438 ± 0.061 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| shifted_power | 0 | c = 2.009 ± 0.0091, a = -2.334 ± 0.58, b = -0.5438 ± 0.061 | yes |
| relaxation | 18 | c = 1.975 ± 0.0028, a = -0.198 ± 0.0081, tau = 320.1 ± 25 | yes |
| logistic | 19 | c = 1.975 ± 0.0027, k = 0.003275 ± 0.00025, x0 = -676 ± 62 | yes |
| logarithmic | 90 | a = 0.04128 ± 0.0013, b = 1.657 ± 0.0084 | yes |
| power | 97 | a = 1.676 ± 0.0073, b = 0.02127 ± 0.00066 | yes |
| linear | 500 | a = 2.726e-05 ± 1.1e-06, b = 1.889 ± 0.0021 | yes |
| exponential | 500 | a = 1.889 ± 0.002, b = 1.383e-05 ± 5.6e-07 | yes |
| exponential_area | 730 | a = 1.906 ± 0.0018, b = 2.356e-09 ± 1.2e-10 | yes |
| constant | 1100 | a = 1.923 ± 0.0016 | yes |

### Robustness

| Variant | Leading law | Verdict | Same law |
| --- | --- | --- | --- |
| without the 1 smallest | shifted_power | inconclusive | yes |
| without the 2 smallest | shifted_power | found | yes |
| without 100 | shifted_power | inconclusive | yes |
| without 150 | shifted_power | found | yes |
| without 200 | shifted_power | found | yes |
| without 300 | shifted_power | found | yes |
| without 400 | shifted_power | found | yes |
| without 600 | shifted_power | found | yes |
| without 800 | shifted_power | found | yes |
| without 1200 | shifted_power | found | yes |

Verdict entry 108 `820b7a4f2525`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
