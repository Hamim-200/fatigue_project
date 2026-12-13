# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Privacy Methodology and Experimental Design

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Raw logs and derived measurements have different disclosure risks. Key identities used transiently for pairing, absolute coordinates used for primary geometry, XPath, tab identifiers, absolute time, demographics, other ratings and typed content are excluded from the predictor matrix. Participant identifiers are used for grouping, never prediction. The selector admits keyboard and mouse feature prefixes and excludes the mouse usability flag. Raw material remains locally accessible. Timing and movement can distinguish users in authentication research [10], [15]. Aggregation limits direct exposure without demonstrating anonymity. The implementation has no randomized privacy mechanism or privacy budget [20].

For each estimable feature set, logistic regression uses balanced class weights, max_iter = 3000 and seed 498. Random forest uses 200 trees, a minimum leaf size of two, balanced weights, one worker and seed 498. The support vector classifier uses an RBF kernel, C = 1, balanced weights and the library's default scale setting for gamma. A most-frequent-class dummy provides the reference prediction. Configurations were fixed. No tuning, cross-source training or external validation was performed.

LeaveOneGroupOut holds out one entire participant per fold. A group-disjointness assertion precedes fitting. Row-level splitting could place person-specific behavior on both sides [21], [22]. Each training fold fits median imputation with missingness indicators and retention of entirely empty columns, followed by standard scaling and the estimator. The fitted transformations are applied to the held-out participant. All included people must supply both labels. The primary evaluation requires at least three people; the explicitly exploratory secondary evaluation permits two. Missing coverage yields a not-estimable result rather than a fabricated score.

Pooled out-of-fold predictions yield a confusion matrix with true labels in rows, predictions in columns and class order 0, 1. Accuracy is (TP + TN)/N. Balanced accuracy averages sensitivity and specificity. Positive precision is TP/(TP + FP) and recall is TP/(TP + FN). Macro F1 averages the two class-specific harmonic means of precision and recall. Undefined precision, recall or F1 terms use zero. In particular, a model predicting no positives has positive precision zero under this convention. The 49:11 secondary imbalance makes a majority-class comparison essential [24].

Results are also calculated within each held-out participant and averaged with equal participant weights. The pooled and participant-mean summaries need not agree. For at least three folds, seed 498 generates 2,000 resamples of the participant balanced-accuracy values, with replacement and the original participant count. The 2.5th and 97.5th percentiles of resampled means form a descriptive interval. Models are not refitted. With three people the interval is unstable, and overlapping training sets do not yield independent replications [23]. With two people, only fold results and descriptive summaries are defensible; no population confidence interval is reported.

## References

[10] K. S. Killourhy and R. A. Maxion, “Comparing anomaly-detection algorithms for keystroke dynamics,” *2009 IEEE/IFIP International Conference on Dependable Systems and Networks*, pp. 125-134, 2009. https://doi.org/10.1109/dsn.2009.5270346

[15] M. Antal and E. Egyed-Zsigmond, “Intrusion detection using mouse dynamics,” *IET Biometrics*, vol. 8, no. 5, pp. 285-294, 2019. https://doi.org/10.1049/iet-bmt.2018.5126

[20] C. Dwork and A. Roth, “The Algorithmic Foundations of Differential Privacy,” *Foundations and Trends® in Theoretical Computer Science*, vol. 9, no. 3-4, pp. 211-487, 2014. https://doi.org/10.1561/0400000042

[21] S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, and K. P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] E. Chaibub Neto et al., “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] G. Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[24] T. Saito and M. Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432