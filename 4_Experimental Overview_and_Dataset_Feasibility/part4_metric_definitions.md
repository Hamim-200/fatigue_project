# Metric and cohort definitions

Scores use held-out windows from leave-one-participant-out validation. The positive class is the final protocol baseline for Figshare and the at-least-average self-rating for Kaggle. Confusion matrix rows are true classes and columns predicted classes, in order 0 then 1. TN and TP are correct negative and positive classifications. FP is a negative classified as positive and FN is a missed positive.

Accuracy = (TN + TP)/N. Balanced accuracy (BA) = (sensitivity + specificity)/2, with sensitivity = TP/(TP + FN) and specificity = TN/(TN + FP). Positive precision = TP/(TP + FP). Recall equals sensitivity. Macro F1 averages the harmonic means of precision and recall calculated separately for both classes. Undefined precision, recall and F1 use zero in the implementation.

Pooled metrics use the sum of fold matrices. The participant mean gives each held-out person's scalar metric equal weight. F1–F3 and K1–K2 denote ordinal folds within source. Fold counts and class marginals were reconciled with the sorted group order used in the feature tables. No raw participant identifiers are included. Missing comparisons and intervals are marked unavailable.

The primary bootstrap resamples three saved participant BA values 2,000 times with replacement, without model refitting. Its 2.5th and 97.5th percentiles describe this restricted resampling distribution. The secondary two-person experiment supplies no bootstrap interval.
