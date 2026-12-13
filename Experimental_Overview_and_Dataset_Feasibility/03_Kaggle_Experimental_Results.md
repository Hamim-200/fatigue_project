# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Kaggle Experimental Results

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

The secondary experiment retained 60 pre-rating windows from two participants [26]. The two held-out folds have 21 and 39 windows, respectively, with eight and three positive ratings. Overall, 49 ratings were below average and 11 were at least average. Three feature groups were evaluated on identical rows and held-out groups. The mouse predictors summarize recorded speed samples in undocumented source units. Positive outcomes include the average category.

TABLE I. Kaggle common-cohort scores
| Group | Model | Acc. | BA | Prec. | Recall | Macro F1 | Mean BA |
| --- | --- | --- | --- | --- | --- | --- | --- |
| keyboard | LR | 0.550 | 0.548 | 0.214 | 0.545 | 0.487 | 0.489 |
| keyboard | RF | 0.633 | 0.423 | 0.077 | 0.091 | 0.427 | 0.500 |
| keyboard | SVM | 0.583 | 0.392 | 0.062 | 0.091 | 0.403 | 0.442 |
| keyboard | Dummy | 0.817 | 0.500 | 0.000 | 0.000 | 0.450 | 0.500 |
| mouse | LR | 0.700 | 0.605 | 0.294 | 0.455 | 0.581 | 0.438 |
| mouse | RF | 0.800 | 0.490 | 0.000 | 0.000 | 0.444 | 0.493 |
| mouse | SVM | 0.800 | 0.490 | 0.000 | 0.000 | 0.444 | 0.493 |
| mouse | Dummy | 0.817 | 0.500 | 0.000 | 0.000 | 0.450 | 0.500 |
| combined | LR | 0.383 | 0.446 | 0.158 | 0.545 | 0.362 | 0.382 |
| combined | RF | 0.700 | 0.464 | 0.111 | 0.091 | 0.460 | 0.528 |
| combined | SVM | 0.650 | 0.433 | 0.083 | 0.091 | 0.435 | 0.507 |
| combined | Dummy | 0.817 | 0.500 | 0.000 | 0.000 | 0.450 | 0.500 |

TABLE II. Kaggle pooled confusion counts
| Group | Model | TN | FP | FN | TP |
| --- | --- | --- | --- | --- | --- |
| keyboard | LR | 27 | 22 | 5 | 6 |
| keyboard | RF | 37 | 12 | 10 | 1 |
| keyboard | SVM | 34 | 15 | 10 | 1 |
| keyboard | Dummy | 49 | 0 | 11 | 0 |
| mouse | LR | 37 | 12 | 6 | 5 |
| mouse | RF | 48 | 1 | 11 | 0 |
| mouse | SVM | 48 | 1 | 11 | 0 |
| mouse | Dummy | 49 | 0 | 11 | 0 |
| combined | LR | 17 | 32 | 5 | 6 |
| combined | RF | 41 | 8 | 10 | 1 |
| combined | SVM | 38 | 11 | 10 | 1 |
| combined | Dummy | 49 | 0 | 11 | 0 |

The dummy correctly predicted the 49 negatives and missed all 11 positives. Mouse-only random forest and SVM each missed all positives and produced one false positive. Keyboard logistic regression found six positives with 22 false positives, whereas combined logistic regression found the same number with 32 false positives. An accuracy near 0.8 can therefore coexist with zero positive recall. The fold-specific scores appear in the participant analysis. They describe two people and cannot establish reliable performance in new populations.

![Fig. 1. Pooled confusion matrices for the 60-window Kaggle common cohort. Cells count windows.](figures/06_confusion_kaggle.png)

Fig. 1. Pooled confusion matrices for the 60-window Kaggle common cohort. Cells count windows.

TABLE III. Kaggle participant results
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

## References

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes
