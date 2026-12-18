# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Experimental Overview and Dataset Feasibility

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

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

## References

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes
