# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Figshare Experimental Results

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

The complete Figshare release subset included 4,772 keydown events and 496,178 mouse events across ten HCI pairs [25]. The complete first baselines contained one keyboard event and the last baselines contained none. No releases were recorded. A keyboard window required at least five keydowns, and a mouse window required at least ten movements. None of the explicitly labeled candidate windows met the keyboard threshold. This is an eligibility failure before training. It does not establish model failure or lack of a keyboard signal in a more suitable recording.

The evaluated cohort contains 12 mouse-only windows from three participants, six per class. Each model used three held-out folds. Table II reports pooled window metrics and a separate equal-participant mean BA. Precision and recall use class 1. The complete fold metrics appear in the participant analysis.

TABLE I. Figshare mouse-only scores
| Group | Model | Acc. | BA | Prec. | Recall | Macro F1 | Mean BA |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mouse exploration | LR | 0.750 | 0.750 | 1.000 | 0.500 | 0.733 | 0.806 |
| mouse exploration | RF | 0.583 | 0.583 | 0.600 | 0.500 | 0.580 | 0.556 |
| mouse exploration | SVM | 0.750 | 0.750 | 0.714 | 0.833 | 0.748 | 0.778 |
| mouse exploration | Dummy | 0.333 | 0.333 | 0.375 | 0.500 | 0.314 | 0.500 |

TABLE II. Figshare pooled confusion counts
| Group | Model | TN | FP | FN | TP |
| --- | --- | --- | --- | --- | --- |
| mouse exploration | LR | 6 | 0 | 3 | 3 |
| mouse exploration | RF | 4 | 2 | 3 | 3 |
| mouse exploration | SVM | 4 | 2 | 1 | 5 |
| mouse exploration | Dummy | 1 | 5 | 3 | 3 |

The SVM detected five of six positive windows and misclassified two negatives. Logistic regression detected three positives with zero false positives. The accuracy and BA tie conceals these different errors. The dummy's pooled BA differs from its mean fold BA because its predictions and class distributions vary across folds. None of these results estimates a matched keyboard–mouse contrast.

![Fig. 1. Pooled confusion matrices for the 12-window Figshare mouse exploration. Cells count windows.](figures/06_confusion_figshare.png)

Fig. 1. Pooled confusion matrices for the 12-window Figshare mouse exploration. Cells count windows.

TABLE III. Figshare participant results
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

## References

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3
