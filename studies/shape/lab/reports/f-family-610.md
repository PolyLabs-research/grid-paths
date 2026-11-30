# How does limit of the reading depend on rows over columns?

**Verdict: inconclusive** (leading: logarithmic)

logarithmic leads, but 1 rival(s) that also passed are too close to rule out on all the data (BIC power +0.2).

| | |
| --- | --- |
| Question | `f-family`, ledger entry 610 `95053cd70b3a` |
| Asked | 2026-11-30T02:11:44+00:00 |
| x, y | rows over columns; limit of the reading |
| Experiment | the table `/home/michael/Documents/dev/grid-paths/studies/shape/lab/questions/f-family.csv`; every row at each setting |
| Laws considered | constant, logarithmic, linear, power, exponential, exponential_area, relaxation, logistic, shifted_power |
| Code | commit `8558c70d09` (with uncommitted changes); Python 3.13.14; kepler 0.1.0, numpy 2.5.5, scipy 1.18.1 |
| Records | `records/f-family-610.jsonl` |
| Questions in this ledger | 36 (this was number 36); every one asked is counted, since asking many questions turns up chance fits |
| Runs of the experiment | 0 |

## The fit settings

| rows over columns | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.0312 | 1 | 2.05 | ± 0.00292 (given) | 0 |  |
| 0.0442 | 1 | 2.05 | ± 0.00281 (given) | 0 |  |
| 0.0884 | 1 | 2.06 | ± 0.00248 (given) | 0 |  |
| 0.125 | 1 | 2.07 | ± 0.00235 (given) | 0 |  |
| 0.177 | 1 | 2.07 | ± 0.00233 (given) | 0 |  |
| 0.354 | 1 | 2.08 | ± 0.0021 (given) | 0 |  |
| 0.5 | 1 | 2.08 | ± 0.00212 (given) | 0 |  |

## Round 1: inconclusive

### Fits to 7 settings (log space)

best fit by BIC: logarithmic (r2=0.9616); chosen over a richer law within the 6-point Occam window.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| logarithmic | 1.5 | a = 0.01198 ± 0.00099, b = 2.091 ± 0.0021 | 0.9616 | yes |
| power | 1.6 | a = 2.091 ± 0.0021, b = 0.005792 ± 0.00048 | 0.9609 | yes |
| relaxation | 0 | c = 2.081 ± 0.0019, a = -0.04395 ± 0.0044, tau = 0.1031 ± 0.021 | 0.984 | yes |
| logistic | 0.0074 | c = 2.081 ± 0.0019, k = 9.795 ± 2, x0 = -0.392 ± 0.086 | 0.9839 | yes |
| shifted_power | 0.53 | c = 2.105 ± 0.023, a = -0.01868 ± 0.02, b = -0.3258 ± 0.2 | 0.9805 | yes |
| linear | 33 | a = 0.05776 ± 0.0054, b = 2.056 ± 0.0015 | 0.7525 | yes |
| exponential | 33 | a = 2.056 ± 0.0015, b = 0.02783 ± 0.0026 | 0.7511 | yes |
| exponential_area | 63 | a = 2.062 ± 0.0012, b = 0.04358 ± 0.0047 | 0.5597 | yes |
| constant | 150 | a = 2.069 ± 0.0009 | 0 | yes |

Held-out settings chosen: rows over columns = 0.25, 0.707, 1, where logarithmic, power, relaxation, logistic, shifted_power disagree most.

Can these settings decide between logarithmic and power? Not in expectation: a BIC difference of 0.0024 over all 10 settings, against a margin of 10; about 4200x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 623) started

| Law | rows over columns | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| logarithmic | 0.25 | 2.07 | 2.07 to 2.08 | 614 `7bf25f9af801` |
| logarithmic | 0.707 | 2.09 | 2.08 to 2.09 | 614 `7bf25f9af801` |
| logarithmic | 1 | 2.09 | 2.09 to 2.1 | 614 `7bf25f9af801` |
| power | 0.25 | 2.07 | 2.07 to 2.08 | 615 `98cd442c436a` |
| power | 0.707 | 2.09 | 2.08 to 2.09 | 615 `98cd442c436a` |
| power | 1 | 2.09 | 2.09 to 2.1 | 615 `98cd442c436a` |
| relaxation | 0.25 | 2.08 | 2.07 to 2.08 | 616 `bb9d60afaf41` |
| relaxation | 0.707 | 2.08 | 2.08 to 2.08 | 616 `bb9d60afaf41` |
| relaxation | 1 | 2.08 | 2.08 to 2.08 | 616 `bb9d60afaf41` |
| logistic | 0.25 | 2.08 | 2.07 to 2.08 | 617 `1005cef9581f` |
| logistic | 0.707 | 2.08 | 2.08 to 2.08 | 617 `1005cef9581f` |
| logistic | 1 | 2.08 | 2.08 to 2.08 | 617 `1005cef9581f` |
| shifted_power | 0.25 | 2.08 | 2.07 to 2.08 | 618 `4d64e8498e12` |
| shifted_power | 0.707 | 2.08 | 2.08 to 2.09 | 618 `4d64e8498e12` |
| shifted_power | 1 | 2.09 | 2.08 to 2.09 | 618 `4d64e8498e12` |
| linear | 0.25 | 2.07 | 2.07 to 2.07 | 619 `717dc57e6a75` |
| linear | 0.707 | 2.1 | 2.09 to 2.1 | 619 `717dc57e6a75` |
| linear | 1 | 2.11 | 2.11 to 2.12 | 619 `717dc57e6a75` |
| exponential | 0.25 | 2.07 | 2.07 to 2.07 | 620 `6f1d4c216f17` |
| exponential | 0.707 | 2.1 | 2.09 to 2.1 | 620 `6f1d4c216f17` |
| exponential | 1 | 2.11 | 2.11 to 2.12 | 620 `6f1d4c216f17` |
| exponential_area | 0.25 | 2.07 | 2.07 to 2.07 | 621 `1d938f0586d4` |
| exponential_area | 0.707 | 2.11 | 2.1 to 2.12 | 621 `1d938f0586d4` |
| exponential_area | 1 | 2.15 | 2.14 to 2.17 | 621 `1d938f0586d4` |
| constant | 0.25 | 2.07 | 2.07 to 2.07 | 622 `2f3b9ad0051e` |
| constant | 0.707 | 2.07 | 2.07 to 2.07 | 622 `2f3b9ad0051e` |
| constant | 1 | 2.07 | 2.07 to 2.07 | 622 `2f3b9ad0051e` |

### Held-out measurements

| rows over columns | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.25 | 1 | 2.07 | ± 0.00219 (given) | 0 |  |
| 0.707 | 1 | 2.08 | ± 0.00211 (given) | 0 |  |
| 1 | 1 | 2.08 | ± 0.00212 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| logarithmic | consistent | 0.069 | 2 of 3 |
| power | consistent | 0.066 | 2 of 3 |
| relaxation | consistent | 0.19 | 3 of 3 |
| logistic | consistent | 0.19 | 3 of 3 |
| shifted_power | consistent | 0.59 | 3 of 3 |
| linear | rejected | 4.9e-10 | 1 of 3 |
| exponential | rejected | 5.5e-10 | 1 of 3 |
| exponential_area | rejected | 0 | 0 of 3 |
| constant | rejected | 0 | 1 of 3 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| logarithmic | 5.7 | a = 0.01045 ± 0.00071, b = 2.088 ± 0.0012 |
| power | 6 | a = 2.088 ± 0.0012, b = 0.00504 ± 0.00034 |
| shifted_power | 0 | c = 2.1 ± 0.011, a = -0.01542 ± 0.0098, b = -0.3593 ± 0.13 |
| relaxation | 1.8 | c = 2.083 ± 0.0013, a = -0.04191 ± 0.0034, tau = 0.1362 ± 0.022 |
| logistic | 1.9 | c = 2.083 ± 0.0013, k = 7.415 ± 1.2, x0 = -0.5245 ± 0.092 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| logarithmic | 5.7 | a = 0.01045 ± 0.00071, b = 2.088 ± 0.0012 | yes |
| power | 6 | a = 2.088 ± 0.0012, b = 0.00504 ± 0.00034 | yes |
| shifted_power | 0 | c = 2.1 ± 0.011, a = -0.01542 ± 0.0098, b = -0.3593 ± 0.13 | yes |
| relaxation | 1.8 | c = 2.083 ± 0.0013, a = -0.04191 ± 0.0034, tau = 0.1362 ± 0.022 | yes |
| logistic | 1.9 | c = 2.083 ± 0.0013, k = 7.415 ± 1.2, x0 = -0.5245 ± 0.092 | yes |
| linear | 76 | a = 0.02846 ± 0.0024, b = 2.062 ± 0.0012 | yes |
| exponential | 77 | a = 2.062 ± 0.0011, b = 0.01367 ± 0.0011 | yes |
| exponential_area | 130 | a = 2.068 ± 0.00091, b = 0.01042 ± 0.0011 | yes |
| constant | 220 | a = 2.073 ± 0.00073 | yes |

Verdict entry 625 `d69a6bf72a05`.

## Round 2: inconclusive

### Fits to 10 settings (log space)

best fit by BIC: logarithmic (r2=0.9432); chosen over a richer law within the 6-point Occam window.

| Law | ΔBIC | Constants | R² | Eligible |
| --- | --- | --- | --- | --- |
| logarithmic | 5.7 | a = 0.01045 ± 0.00071, b = 2.088 ± 0.0012 | 0.9432 | yes |
| power | 6 | a = 2.088 ± 0.0012, b = 0.00504 ± 0.00034 | 0.9422 | yes |
| shifted_power | 0 | c = 2.1 ± 0.011, a = -0.01542 ± 0.0098, b = -0.3593 ± 0.13 | 0.9785 | yes |
| relaxation | 1.8 | c = 2.083 ± 0.0013, a = -0.04191 ± 0.0034, tau = 0.1362 ± 0.022 | 0.9706 | yes |
| logistic | 1.9 | c = 2.083 ± 0.0013, k = 7.415 ± 1.2, x0 = -0.5245 ± 0.092 | 0.9703 | yes |
| linear | 76 | a = 0.02846 ± 0.0024, b = 2.062 ± 0.0012 | 0.6324 | yes |
| exponential | 77 | a = 2.062 ± 0.0011, b = 0.01367 ± 0.0011 | 0.6309 | yes |
| exponential_area | 130 | a = 2.068 ± 0.00091, b = 0.01042 ± 0.0011 | 0.3985 | yes |
| constant | 220 | a = 2.073 ± 0.00073 | 0 | yes |

Held-out settings chosen: rows over columns = 0.0625, where logarithmic, power, shifted_power, relaxation, logistic disagree most.

Can these settings decide between logarithmic and power? Not in expectation: a BIC difference of 0.0015 over all 11 settings, against a margin of 10; about 6800x the repeats would reach it. The round can still reject laws, but is unlikely to name one.

### Predictions, recorded before the run (entry 636) started

| Law | rows over columns | Predicted | 95% band | Entry |
| --- | --- | --- | --- | --- |
| logarithmic | 0.0625 | 2.06 | 2.06 to 2.06 | 627 `65ab2f06438c` |
| power | 0.0625 | 2.06 | 2.06 to 2.06 | 628 `290bd976db52` |
| shifted_power | 0.0625 | 2.06 | 2.06 to 2.06 | 629 `a40a996e043d` |
| relaxation | 0.0625 | 2.06 | 2.05 to 2.06 | 630 `d0c440df4764` |
| logistic | 0.0625 | 2.06 | 2.05 to 2.06 | 631 `3d80b4da3a4b` |
| linear | 0.0625 | 2.06 | 2.06 to 2.07 | 632 `708dd97bc60a` |
| exponential | 0.0625 | 2.06 | 2.06 to 2.07 | 633 `c467cdd8b90b` |
| exponential_area | 0.0625 | 2.07 | 2.07 to 2.07 | 634 `87f7de511891` |
| constant | 0.0625 | 2.07 | 2.07 to 2.07 | 635 `5ece7fa52748` |

### Held-out measurements

| rows over columns | Runs | limit of the reading (mean) | Scatter of the runs (sd) | Failed | Note |
| --- | --- | --- | --- | --- | --- |
| 0.0625 | 1 | 2.06 | ± 0.00257 (given) | 0 |  |

### Held-out tests

| Law | Result | p (joint test) | Inside 95% band |
| --- | --- | --- | --- |
| logarithmic | consistent | 0.53 | 1 of 1 |
| power | consistent | 0.54 | 1 of 1 |
| shifted_power | consistent | 0.52 | 1 of 1 |
| relaxation | consistent | 0.17 | 1 of 1 |
| logistic | consistent | 0.17 | 1 of 1 |
| linear | consistent | 0.2 | 1 of 1 |
| exponential | consistent | 0.19 | 1 of 1 |
| exponential_area | rejected | 0.0061 | 0 of 1 |
| constant | rejected | 3e-06 | 0 of 1 |

The errors are the ones each measurement reported, taken as exact.

### Laws that passed, refitted to every setting

| Law | ΔBIC | Constants |
| --- | --- | --- |
| logarithmic | 5.6 | a = 0.0103 ± 0.00067, b = 2.088 ± 0.0012 |
| power | 5.8 | a = 2.088 ± 0.0012, b = 0.004968 ± 0.00032 |
| shifted_power | 0 | c = 2.1 ± 0.01, a = -0.0146 ± 0.0092, b = -0.3678 ± 0.13 |
| relaxation | 3.3 | c = 2.083 ± 0.0013, a = -0.04026 ± 0.0032, tau = 0.1382 ± 0.023 |
| logistic | 3.4 | c = 2.083 ± 0.0013, k = 7.303 ± 1.2, x0 = -0.5381 ± 0.097 |
| linear | 78 | a = 0.02928 ± 0.0023, b = 2.062 ± 0.0011 |
| exponential | 78 | a = 2.062 ± 0.0011, b = 0.01407 ± 0.0011 |

### Context: every law refitted to every setting

Not part of the verdict, which rests on the pre-registered predictions. It shows whether a rejected law fails in shape or only in its reach beyond the fit settings.

| Law | ΔBIC | Constants | Eligible |
| --- | --- | --- | --- |
| logarithmic | 5.6 | a = 0.0103 ± 0.00067, b = 2.088 ± 0.0012 | yes |
| power | 5.8 | a = 2.088 ± 0.0012, b = 0.004968 ± 0.00032 | yes |
| shifted_power | 0 | c = 2.1 ± 0.01, a = -0.0146 ± 0.0092, b = -0.3678 ± 0.13 | yes |
| relaxation | 3.3 | c = 2.083 ± 0.0013, a = -0.04026 ± 0.0032, tau = 0.1382 ± 0.023 | yes |
| logistic | 3.4 | c = 2.083 ± 0.0013, k = 7.303 ± 1.2, x0 = -0.5381 ± 0.097 | yes |
| linear | 78 | a = 0.02928 ± 0.0023, b = 2.062 ± 0.0011 | yes |
| exponential | 78 | a = 2.062 ± 0.0011, b = 0.01407 ± 0.0011 | yes |
| exponential_area | 140 | a = 2.067 ± 0.00085, b = 0.011 ± 0.0011 | yes |
| constant | 240 | a = 2.072 ± 0.0007 | yes |

Verdict entry 638 `15c990389bd5`.

## Checking this report

`lab verify <lab>` checks that no ledger entry was edited, that every prediction was written before the run that tested it and that every held-out record was appended after it, and, for an experiment that gives the same result for the same x and seed, makes sample records again to confirm they come out the same.
