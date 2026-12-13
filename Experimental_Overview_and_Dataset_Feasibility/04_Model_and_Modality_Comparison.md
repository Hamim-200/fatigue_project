# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Model and Modality Comparison

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Kaggle provides the controlled comparison across feature groups in this study. Each modality uses the same 60 windows and two participant holdouts. Figshare supplies a separate mouse exploration with different labels and eligibility. Comparing their scores as a modality experiment would confound dataset and cohort differences.

Among secondary configurations, mouse logistic regression has the highest pooled BA (0.605) and macro F1 (0.581). The dummy has the highest accuracy (0.817). Keyboard SVM has the lowest pooled BA (0.392), and combined logistic regression has the lowest accuracy (0.383) and macro F1 (0.362). These rankings depend on the metric. Mouse logistic regression records both held-out BA scores below 0.5. Its pooled advantage therefore does not translate into an equal-participant advantage.

Combined random forest has the highest equal-participant BA (0.528) in the secondary comparison. Its pooled BA (0.464) remains below the dummy's 0.500. Its macro F1 (0.460) exceeds that of the mouse-only forest (0.444), while its pooled BA is lower. With combined features, SVM also has a slightly higher participant mean than its mouse-only counterpart. The comparison shows isolated improvements alongside losses. Fusion has no consistent advantage across measures or learners. The observed ranking does not select a universal model.

![Fig. 1. Pooled balanced accuracy by model on the 60 common Kaggle windows from two participants.](figures/03_model_comparison.png)

Fig. 1. Pooled balanced accuracy by model on the 60 common Kaggle windows from two participants.

![Fig. 2. Keyboard, mouse and combined scores for each Kaggle model on the same windows and folds.](figures/07_modality_comparison.png)

Fig. 2. Keyboard, mouse and combined scores for each Kaggle model on the same windows and folds.
