# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Model Training and Validation Implementation

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

feature_columns selects kb_ and/or mouse_ prefixes and excludes mouse_usable. It removes grouping and label information from X through the schema convention. The primary common comparison applies the same eligibility intersection to every modality. It stops before training on the empty cohort. The separate Figshare mouse exploration applies mouse eligibility and retains people who contribute both classes. Kaggle applies the common filter and permits two participants. The design guard checks the minimum cohort size and verifies both labels per person.

For each model and modality, LeaveOneGroupOut partitions by person. The code checks that the train and test group sets are disjoint, fits a new pipeline on training rows, predicts the held-out rows and writes those predictions into their original positions. A final check rejects incomplete out-of-fold coverage. A row split could allow identity-linked signals to cross sides [21], [22]. Fitting medians and scaling on the full dataset would expose held-out distributions. The fold pipeline fits median imputation, training-observed missingness indicators, retention of empty columns and standard scaling before estimating the classifier. Held-out rows use the previously fitted transformations.

In confusion matrices, rows are true classes, columns predicted classes and order is 0 then 1. Accuracy = (TP + TN)/N. Balanced accuracy = (TP/(TP + FN) + TN/(TN + FP))/2. Positive precision = TP/(TP + FP) and recall = TP/(TP + FN). Macro F1 averages classwise 2PR/(P + R). Metrics with a zero denominator use zero under the configured precision, recall and F1 conventions. A classifier that predicts no positives therefore gets zero positive precision.

The implementation reports pooled out-of-fold metrics and separate participant metrics. Equal-participant means average scalar fold scores. When at least three participants are present, it samples their existing balanced-accuracy scores with replacement 2,000 times using seed 498, then takes the 2.5th and 97.5th percentiles of resampled means. This descriptive procedure does not refit models or account for overlapping training sets. Small-sample validation uncertainty remains severe [23]. No interval is generated in the two-person comparison. Figshare and Kaggle use separate targets and separate models throughout.

## References

[21] S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, and K. P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] E. Chaibub Neto et al., “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] G. Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061