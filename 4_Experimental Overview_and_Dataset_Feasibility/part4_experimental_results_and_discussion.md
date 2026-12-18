# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Part 4 — Experimental Results, Analysis and Discussion

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

## I. Experimental Overview and Dataset Feasibility

The experiments assess whether each source supports participant-held-out comparison of keyboard, mouse and combined numerical features. Figshare uses the first and last protocol baselines [25]. Kaggle uses below-average versus at-least-average subjective fatigue [26]. The analyses use separate labels and model fits.

TABLE I. Recorded window eligibility and exclusions
| Source | Stage | Windows | People | Neg. | Pos. | Excluded |
| --- | --- | --- | --- | --- | --- | --- |
| Figshare | Candidates | 60 | 10 | 30 | 30 | 0 |
| Figshare | Keyboard eligible | 0 | 0 | 0 | 0 | 60 |
| Figshare | Mouse eligible | 16 | 7 | 9 | 7 | 44 |
| Figshare | Common | 0 | 0 | 0 | 0 | 60 |
| Figshare | Separate mouse-only | 12 | 3 | 6 | 6 | 48 |
| Kaggle | Candidates | 98 | 2 | 78 | 20 | 0 |
| Kaggle | Keyboard eligible | 60 | 2 | 49 | 11 | 38 |
| Kaggle | Mouse eligible | 98 | 2 | 78 | 20 | 0 |
| Kaggle | Common | 60 | 2 | 49 | 11 | 38 |

The exclusion column is relative to each source's candidate total. Figshare excludes all 60 candidates from the primary comparison. Of 16 mouse-eligible candidates, the both-class requirement removes four more from the separate mouse analysis. Kaggle excludes 38 of its 98 pre-rating candidates under the joint eligibility rule. Thus, the primary comparison is not estimable. The primary mouse exploration and the secondary common comparison support only small-cohort descriptions.

![Fig. 1. Separate cohort flows from event records to eligible windows. Figshare uses protocol labels and Kaggle uses subjective ratings.](figures/01_cohort_flow.png)

Fig. 1. Separate cohort flows from event records to eligible windows. Figshare uses protocol labels and Kaggle uses subjective ratings.

![Fig. 2. Class distributions in the evaluated cohorts. The same class number represents different outcomes across the two sources.](figures/02_class_distribution.png)

Fig. 2. Class distributions in the evaluated cohorts. The same class number represents different outcomes across the two sources.

## II. Figshare Experimental Results

The complete Figshare release subset included 4,772 keydown events and 496,178 mouse events across ten HCI pairs [25]. The complete first baselines contained one keyboard event and the last baselines contained none. No releases were recorded. A keyboard window required at least five keydowns, and a mouse window required at least ten movements. None of the explicitly labeled candidate windows met the keyboard threshold. This is an eligibility failure before training. It does not establish model failure or lack of a keyboard signal in a more suitable recording.

The evaluated cohort contains 12 mouse-only windows from three participants, six per class. Each model used three held-out folds. Table II reports pooled window metrics and a separate equal-participant mean BA. Precision and recall use class 1. The complete fold metrics appear in the participant analysis.

TABLE II. Figshare mouse-only scores
| Group | Model | Acc. | BA | Prec. | Recall | Macro F1 | Mean BA |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mouse exploration | LR | 0.750 | 0.750 | 1.000 | 0.500 | 0.733 | 0.806 |
| mouse exploration | RF | 0.583 | 0.583 | 0.600 | 0.500 | 0.580 | 0.556 |
| mouse exploration | SVM | 0.750 | 0.750 | 0.714 | 0.833 | 0.748 | 0.778 |
| mouse exploration | Dummy | 0.333 | 0.333 | 0.375 | 0.500 | 0.314 | 0.500 |

TABLE III. Figshare pooled confusion counts
| Group | Model | TN | FP | FN | TP |
| --- | --- | --- | --- | --- | --- |
| mouse exploration | LR | 6 | 0 | 3 | 3 |
| mouse exploration | RF | 4 | 2 | 3 | 3 |
| mouse exploration | SVM | 4 | 2 | 1 | 5 |
| mouse exploration | Dummy | 1 | 5 | 3 | 3 |

The SVM detected five of six positive windows and misclassified two negatives. Logistic regression detected three positives with zero false positives. The accuracy and BA tie conceals these different errors. The dummy's pooled BA differs from its mean fold BA because its predictions and class distributions vary across folds. None of these results estimates a matched keyboard–mouse contrast.

![Fig. 3. Pooled confusion matrices for the 12-window Figshare mouse exploration. Cells count windows.](figures/06_confusion_figshare.png)

Fig. 3. Pooled confusion matrices for the 12-window Figshare mouse exploration. Cells count windows.

## III. Kaggle Experimental Results

The secondary experiment retained 60 pre-rating windows from two participants [26]. The two held-out folds have 21 and 39 windows, respectively, with eight and three positive ratings. Overall, 49 ratings were below average and 11 were at least average. Three feature groups were evaluated on identical rows and held-out groups. The mouse predictors summarize recorded speed samples in undocumented source units. Positive outcomes include the average category.

TABLE IV. Kaggle common-cohort scores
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

TABLE V. Kaggle pooled confusion counts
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

![Fig. 4. Pooled confusion matrices for the 60-window Kaggle common cohort. Cells count windows.](figures/06_confusion_kaggle.png)

Fig. 4. Pooled confusion matrices for the 60-window Kaggle common cohort. Cells count windows.

## IV. Model and Modality Comparison

Kaggle provides the controlled comparison across feature groups in this study. Each modality uses the same 60 windows and two participant holdouts. Figshare supplies a separate mouse exploration with different labels and eligibility. Comparing their scores as a modality experiment would confound dataset and cohort differences.

Among secondary configurations, mouse logistic regression has the highest pooled BA (0.605) and macro F1 (0.581). The dummy has the highest accuracy (0.817). Keyboard SVM has the lowest pooled BA (0.392), and combined logistic regression has the lowest accuracy (0.383) and macro F1 (0.362). These rankings depend on the metric. Mouse logistic regression records both held-out BA scores below 0.5. Its pooled advantage therefore does not translate into an equal-participant advantage.

Combined random forest has the highest equal-participant BA (0.528) in the secondary comparison. Its pooled BA (0.464) remains below the dummy's 0.500. Its macro F1 (0.460) exceeds that of the mouse-only forest (0.444), while its pooled BA is lower. With combined features, SVM also has a slightly higher participant mean than its mouse-only counterpart. The comparison shows isolated improvements alongside losses. Fusion has no consistent advantage across measures or learners. The observed ranking does not select a universal model.

![Fig. 5. Pooled balanced accuracy by model on the 60 common Kaggle windows from two participants.](figures/03_model_comparison.png)

Fig. 5. Pooled balanced accuracy by model on the 60 common Kaggle windows from two participants.

![Fig. 6. Keyboard, mouse and combined scores for each Kaggle model on the same windows and folds.](figures/07_modality_comparison.png)

Fig. 6. Keyboard, mouse and combined scores for each Kaggle model on the same windows and folds.

## V. Participant Level Performance and Error Analysis

Pooled balanced accuracy averages class recalls after summing fold confusion counts. Equal-participant balanced accuracy averages fold balanced accuracies, giving each person equal weight [23]. Because each class can be distributed differently across people, pooling gives different weights to each person's sensitivity and specificity. For Kaggle mouse logistic regression, the pooled value is 0.605 while the equal-person value is 0.438. The two folds are 0.389 and 0.486. This difference follows from aggregation and the opposing class prevalences, without evidence about psychological causes.

TABLE VI. Figshare mouse-only participant folds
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

TABLE VII. Kaggle common-cohort participant folds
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

TABLE VIII. Pooled errors and correct predictions by source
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

TABLE IX. Figshare descriptive bootstrap of mean held-out BA
| Model | Mean BA | 2.5th percentile | 97.5th percentile |
| --- | --- | --- | --- |
| LR | 0.806 | 0.667 | 1.000 |
| RF | 0.556 | 0.250 | 0.833 |
| SVM | 0.778 | 0.583 | 1.000 |
| Dummy | 0.500 | 0.500 | 0.500 |

The bootstrap resamples the three saved participant BA values 2,000 times with replacement and takes percentile bounds without fitting new models. A constant dummy fold BA yields a degenerate descriptive interval. Window-level variation differs from variation among participants, and overlapping training folds do not provide independent replications. Small-sample validation can understate uncertainty [23]. No population interval is available for the two-person secondary experiment, and the primary intervals should be read only as descriptions of these folds.

![Fig. 7. Pooled and equally weighted participant balanced accuracy for the Kaggle common cohort.](figures/04_pooled_vs_participant.png)

Fig. 7. Pooled and equally weighted participant balanced accuracy for the Kaggle common cohort.

![Fig. 8. Held-out balanced accuracy for the separate mouse-only evaluations. Panels use different targets and cohorts.](figures/05_participant_performance.png)

Fig. 8. Held-out balanced accuracy for the separate mouse-only evaluations. Panels use different targets and cohorts.

## VI. Discussion Interpretation and Limitations

The first finding is a mismatch between the available event streams and explicitly labeled baseline periods. The second is that a matched comparison can be executed in the secondary source, but neither pooled scores nor the variation of two folds establishes useful reliability across people. Weak positive recall and disagreement between aggregation choices warrant particular caution.

### Research questions
RQ1 is answered for the selected releases and thresholds. Figshare provides coordinate-based mouse features where movement is available, but keyup-dependent features are absent and no common keyboard–mouse observations qualify. Kaggle supplies paired keystrokes and mouse-speed samples for a matched comparison, with no calibrated speed unit or acquired trajectory data. RQ2 is addressed descriptively only in Kaggle. The three feature sets were compared on the same windows, and fusion offered isolated metric improvements without a consistent advantage. RQ3 is answered for the saved cohorts. Positive errors and the equal-person mean change the reading of pooled accuracy and BA. Reliable population uncertainty remains unresolved. RQ4 is answered as an inventory of excluded fields and retained records. The implementation did not measure disclosure risk.

### Relation to prior work
Typing behavior has been studied under sleep inertia and naturalistic office work [5], [6]. Our primary absence of keyboard windows is a coverage result under protocol baselines, so it does not contradict sensitivity of typing measures in those settings. Mouse-based fatigue studies using vertical movement and clicks have access to signals absent from the selected secondary data [11]. Multimodal affect work shares the secondary source but uses a different outcome and does not serve as an independent replication [18]. Record-wise identity confounding observed in repeated-measures studies motivates testing on people absent from training [21], [22].

### Threats to validity
For internal validity, participant separation and training-fold preprocessing reduce leakage. Selection into eligibility may still track activity level or tasks. Explicit baselines operationalize a protocol contrast, while subjective ratings can have different meanings across participants. Label calibration and cross-device synchronization remain unverified. The available streams also differ in event granularity and in the type of mouse information they preserve. These are measurement and construct limitations. Generalization is limited by two or three people, fixed baseline models, no hyperparameter search and no external validation. Class imbalance and sparse positive windows increase metric sensitivity to individual predictions. No significance test supports claims of superiority.

### Privacy and practical implications
Key identities, typed content, raw positions, timestamps and contextual fields are excluded from model inputs. Local raw files and aggregate patterns still carry exposure. The project demonstrates minimization and does not implement a differential privacy mechanism [20] or establish anonymity. A future consented study could predefine a validated outcome, record synchronized input events in labeled intervals, collect more participants and reserve an external cohort. A registered analysis could compare modalities on common observations, examine sensitivity to the window rules and separately test disclosure risk. The present evidence supports feasibility assessment and data-design improvements. Clinical deployment remains outside the evidence base.

## References

[5] A. Acien, A. Morales, R. Vera-Rodriguez, J. Fierrez, I. Mondesire-Crump, and T. Arroyo-Gallego, “Detection of Mental Fatigue in the General Population: Feasibility Study of Keystroke Dynamics as a Real-world Biomarker,” *JMIR Biomedical Engineering*, vol. 7, no. 2, Art. no. e41003, 2022. https://doi.org/10.2196/41003

[6] M. de Jong, A. M. Bonvanie, J. Jolij, and M. M. Lorist, “Dynamics in typewriting performance reflect mental fatigue during real-life office work,” *PLOS ONE*, vol. 15, no. 10, Art. no. e0239984, 2020. https://doi.org/10.1371/journal.pone.0239984

[11] R. Hagimoto, E. Kamioka, C. M. Tran, and P. X. Tan, “Fatigue Detection Using Computer Mouse Operation Patterns,” *2025 the 15th International Workshop on Computer Science and Engineering (WCSE 2025)*, pp. 195–200, 2025. https://doi.org/10.18178/wcse.2025.06.031

[18] R. Gautam, B. Lin, and M. Yang, “Few-Shot Learning for Detecting Affective States from Keyboard and Mouse Data,” *2024 IEEE 11th International Conference on Data Science and Advanced Analytics (DSAA)*, pp. 1-7, 2024. https://doi.org/10.1109/dsaa61799.2024.10722795

[20] C. Dwork and A. Roth, “The Algorithmic Foundations of Differential Privacy,” *Foundations and Trends® in Theoretical Computer Science*, vol. 9, no. 3-4, pp. 211-487, 2014. https://doi.org/10.1561/0400000042

[21] S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, and K. P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] E. Chaibub Neto et al., “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] G. Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes
