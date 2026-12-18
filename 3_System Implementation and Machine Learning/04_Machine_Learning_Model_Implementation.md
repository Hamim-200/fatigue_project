# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Machine Learning Model Implementation

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Each supervised observation is a vector x of window aggregates paired with an outcome y. In the primary source y denotes protocol baseline position [25]. In the secondary source it denotes below-average versus at-least-average subjective fatigue [26]. Fit and prediction occur inside a source and a participant holdout fold.

Logistic regression uses a linear score z = wᵀx + b. The fitted probability is σ(z) = 1/(1 + exp(−z)), and log(p/(1 − p)) = z. Its boundary is linear in the transformed feature space. Balanced class weights alter the training loss contribution of each class. It provides a compact baseline whose linearity may miss interactions.

The random forest combines trees trained on bootstrap samples under the library defaults. Each split considers a random subset of features, and the classifier predicts from mean tree class probabilities. Minimum leaf size constrains very small partitions. Ensemble averaging can reduce variance relative to a single tree, while a small number of independent participants still limits the evidence.

The support vector classifier uses a soft margin with an RBF kernel K(x,z) = exp(−γ‖x − z‖²). Support vectors determine the boundary, and C controls the penalty for margin violations. The default gamma setting is scale. Scaling is fitted inside the fold because feature magnitudes affect the kernel. The dummy classifier predicts the training fold's most frequent class, providing a reference for the effect of class imbalance on accuracy. Saito and Rehmsmeier compare precision–recall and ROC displays for evaluating binary classifiers on imbalanced datasets [24].

TABLE III. Model configurations
| Model | Library | Explicit settings | Fold preprocessing and fit | Purpose |
| --- | --- | --- | --- | --- |
| Logistic regression | sklearn.linear_model | max_iter=3000, class_weight=balanced, random_state=498 | Median + indicators, scale, fit training people | Linear baseline |
| Random forest | sklearn.ensemble | n_estimators=200, min_samples_leaf=2, class_weight=balanced, random_state=498, n_jobs=1 | Same pipeline and folds | Tree ensemble |
| RBF SVM | sklearn.svm | C=1, kernel=rbf, class_weight=balanced | Same pipeline and folds | Nonlinear margin |
| Dummy | sklearn.dummy | strategy=most_frequent | Same pipeline and folds | Training majority |

These configurations compare linear, tree-based and nonlinear decision rules with a simple baseline. Configuration selection was fixed. The implementation contains no hyperparameter search.

## References

[24] T. Saito and M. Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes