# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Participant Level Performance and Error Analysis

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Pooled balanced accuracy averages class recalls after summing fold confusion counts. Equal-participant balanced accuracy averages fold balanced accuracies, giving each person equal weight [23]. Because each class can be distributed differently across people, pooling gives different weights to each person's sensitivity and specificity. For Kaggle mouse logistic regression, the pooled value is 0.605 while the equal-person value is 0.438. The two folds are 0.389 and 0.486. This difference follows from aggregation and the opposing class prevalences, without evidence about psychological causes.

TABLE I. Figshare mouse-only participant folds
| Group | Model | Fold | N | Neg. | Pos. | Acc. | BA | Prec. | Recall | Macro F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mouse exploration | LR | F1 | 4 | 1 | 3 | 0.500 | 0.667 | 1.000 | 0.333 | 0.500 |
| mouse exploration | LR | F2 | 3 | 2 | 1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| mouse exploration | LR | F3 | 5 | 3 | 2 | 0.800 | 0.750 | 1.000 | 0.500 | 0.762 |
| mouse exploration | RF | F1 | 4 | 1 | 3 | 0.750 | 0.833 | 1.000 | 0.667 | 0.733 |
| mouse exploration | RF | F2 | 3 | 2 | 1 | 0.333 | 0.250 | 0.000 | 0.000 | 0.250 |
| mouse exploration | RF | F3 | 5 | 3 | 2 | 0.600 | 0.583 | 0.500 | 0.500 | 0.583 |
| mouse exploration | SVM | F1 | 4 | 1 | 3 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| mouse exploration | SVM | F2 | 3 | 2 | 1 | 0.667 | 0.750 | 0.500 | 1.000 | 0.667 |
| mouse exploration | SVM | F3 | 5 | 3 | 2 | 0.600 | 0.583 | 0.500 | 0.500 | 0.583 |
| mouse exploration | Dummy | F1 | 4 | 1 | 3 | 0.250 | 0.500 | 0.000 | 0.000 | 0.200 |
| mouse exploration | Dummy | F2 | 3 | 2 | 1 | 0.333 | 0.500 | 0.333 | 1.000 | 0.250 |
| mouse exploration | Dummy | F3 | 5 | 3 | 2 | 0.400 | 0.500 | 0.400 | 1.000 | 0.286 |

TABLE II. Kaggle common-cohort participant folds
| Group | Model | Fold | N | Neg. | Pos. | Acc. | BA | Prec. | Recall | Macro F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| keyboard | LR | K1 | 21 | 13 | 8 | 0.476 | 0.505 | 0.385 | 0.625 | 0.476 |
| keyboard | LR | K2 | 39 | 36 | 3 | 0.590 | 0.472 | 0.067 | 0.333 | 0.422 |
| keyboard | RF | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| keyboard | RF | K2 | 39 | 36 | 3 | 0.641 | 0.500 | 0.077 | 0.333 | 0.450 |
| keyboard | SVM | K1 | 21 | 13 | 8 | 0.476 | 0.385 | 0.000 | 0.000 | 0.323 |
| keyboard | SVM | K2 | 39 | 36 | 3 | 0.641 | 0.500 | 0.077 | 0.333 | 0.450 |
| keyboard | Dummy | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| keyboard | Dummy | K2 | 39 | 36 | 3 | 0.923 | 0.500 | 0.000 | 0.000 | 0.480 |
| mouse | LR | K1 | 21 | 13 | 8 | 0.333 | 0.389 | 0.312 | 0.625 | 0.319 |
| mouse | LR | K2 | 39 | 36 | 3 | 0.897 | 0.486 | 0.000 | 0.000 | 0.473 |
| mouse | RF | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| mouse | RF | K2 | 39 | 36 | 3 | 0.897 | 0.486 | 0.000 | 0.000 | 0.473 |
| mouse | SVM | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| mouse | SVM | K2 | 39 | 36 | 3 | 0.897 | 0.486 | 0.000 | 0.000 | 0.473 |
| mouse | Dummy | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| mouse | Dummy | K2 | 39 | 36 | 3 | 0.923 | 0.500 | 0.000 | 0.000 | 0.480 |
| combined | LR | K1 | 21 | 13 | 8 | 0.333 | 0.389 | 0.312 | 0.625 | 0.319 |
| combined | LR | K2 | 39 | 36 | 3 | 0.410 | 0.375 | 0.045 | 0.333 | 0.323 |
| combined | RF | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| combined | RF | K2 | 39 | 36 | 3 | 0.744 | 0.556 | 0.111 | 0.333 | 0.508 |
| combined | SVM | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| combined | SVM | K2 | 39 | 36 | 3 | 0.667 | 0.514 | 0.083 | 0.333 | 0.463 |
| combined | Dummy | K1 | 21 | 13 | 8 | 0.619 | 0.500 | 0.000 | 0.000 | 0.382 |
| combined | Dummy | K2 | 39 | 36 | 3 | 0.923 | 0.500 | 0.000 | 0.000 | 0.480 |

F and K identifiers are ordinal held-out folds. The matrix convention is true labels in rows and predicted labels in columns. A false positive is a negative window predicted positive. A false negative is a positive window predicted negative. The pooled matrices are reproduced below for comparison. The companion numerical file also contains every fold matrix. Precision is zero if there are no positive predictions, and all scores shown are rounded only for display.

TABLE III. Pooled errors and correct predictions by source
| Source | Group | Model | TN | FP | FN | TP |
| --- | --- | --- | --- | --- | --- | --- |
| Figshare | mouse exploration | LR | 6 | 0 | 3 | 3 |
| Figshare | mouse exploration | RF | 4 | 2 | 3 | 3 |
| Figshare | mouse exploration | SVM | 4 | 2 | 1 | 5 |
| Figshare | mouse exploration | Dummy | 1 | 5 | 3 | 3 |
| Kaggle | keyboard | LR | 27 | 22 | 5 | 6 |
| Kaggle | keyboard | RF | 37 | 12 | 10 | 1 |
| Kaggle | keyboard | SVM | 34 | 15 | 10 | 1 |
| Kaggle | keyboard | Dummy | 49 | 0 | 11 | 0 |
| Kaggle | mouse | LR | 37 | 12 | 6 | 5 |
| Kaggle | mouse | RF | 48 | 1 | 11 | 0 |
| Kaggle | mouse | SVM | 48 | 1 | 11 | 0 |
| Kaggle | mouse | Dummy | 49 | 0 | 11 | 0 |
| Kaggle | combined | LR | 17 | 32 | 5 | 6 |
| Kaggle | combined | RF | 41 | 8 | 10 | 1 |
| Kaggle | combined | SVM | 38 | 11 | 10 | 1 |
| Kaggle | combined | Dummy | 49 | 0 | 11 | 0 |

TABLE IV. Figshare descriptive bootstrap of mean held-out BA
| Model | Mean BA | 2.5th percentile | 97.5th percentile |
| --- | --- | --- | --- |
| LR | 0.806 | 0.667 | 1.000 |
| RF | 0.556 | 0.250 | 0.833 |
| SVM | 0.778 | 0.583 | 1.000 |
| Dummy | 0.500 | 0.500 | 0.500 |

The bootstrap resamples the three saved participant BA values 2,000 times with replacement and takes percentile bounds without fitting new models. A constant dummy fold BA yields a degenerate descriptive interval. Window-level variation differs from variation among participants, and overlapping training folds do not provide independent replications. Small-sample validation can understate uncertainty [23]. No population interval is available for the two-person secondary experiment, and the primary intervals should be read only as descriptions of these folds.

![Fig. 1. Pooled and equally weighted participant balanced accuracy for the Kaggle common cohort.](figures/04_pooled_vs_participant.png)

Fig. 1. Pooled and equally weighted participant balanced accuracy for the Kaggle common cohort.

![Fig. 2. Held-out balanced accuracy for the separate mouse-only evaluations. Panels use different targets and cohorts.](figures/05_participant_performance.png)

Fig. 2. Held-out balanced accuracy for the separate mouse-only evaluations. Panels use different targets and cohorts.

## References

[23] G. Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061
