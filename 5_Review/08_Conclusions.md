Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

North South University · Department of Electrical and Computer Engineering · CSE498R · Fall 2026

# Chapter 8 Conclusions
## 8.1 Summary
This work examined whether ordinary keyboard and mouse behavior can support exploratory cognitive-fatigue classification while limiting direct content exposure. The literature spans fatigue, workload, stress and authentication. Its varied labels and validation designs motivated a study of source feasibility and participant-separated comparisons. The implementation converts source-specific event windows into numerical aggregates, evaluates fixed classifiers and documents how inclusion decisions and aggregation affect interpretation.

RQ1. Under each source's labeling and event rules, which candidate behavioral indicators can be computed, and how many windows and people support each comparison?

Answered for the implemented rules. Figshare yielded zero common windows and a separate mouse-only cohort of 12 windows from three people. Kaggle supported 60 common windows from two people. Keyboard release features were unavailable in Figshare. Eligibility under other collection conditions remains unknown.

RQ2. Where both modalities are available, how do keyboard-only, mouse-only and combined classifiers compare on the same held-out participants and windows?

Answered descriptively on the matched Kaggle cohort. Combined features showed isolated gains without consistent improvement. Figshare could not support the corresponding comparison, and the Kaggle sample is too small for model selection at population level.

RQ3. How does interpretation change when positive-class errors and equal-participant summaries are considered alongside pooled scores?

Answered for the observed folds. Kaggle mouse-only logistic regression had pooled balanced accuracy of 0.605 and equal-participant mean of 0.438. Both held-out fold values were below 0.5. The pooled weighting by class and the positive-class errors weaken any generalization claim.

RQ4. Which content and context fields can be omitted in the implemented comparison, and what exposure remains in locally retained records and numerical features?

Answered as a processing inventory. Content, key identities, absolute locations, context and identifiers were excluded from predictors. The raw files and aggregate patterns still carry potential exposure, and no disclosure attack or formal privacy test measured it.

The main contribution is the verified boundary of what these sources permit. The primary comparison is unavailable under the recorded rules. The secondary comparison executes on a common cohort but provides limited evidence about new participants. These findings support better data collection and evaluation design.

## 8.2 Limitations
Participant counts were small, the primary source lacked release events and adequate keyboard coverage in the labeled baselines, and the secondary source measured subjective fatigue with an uncalibrated category threshold. The outcomes and available predictors differ across sources. Secondary class imbalance and small folds make metrics sensitive to individual errors. Fixed models were compared without hyperparameter optimization and without independent external validation. The project did not establish population reliability, clinical validity, formal differential privacy or operational performance in deployment.

## 8.3 Future improvement
A prospective study should recruit a larger, more diverse cohort and record synchronized keyboard and mouse events under consistent measurement protocols. A validated fatigue instrument and prespecified timing rules would help separate state changes from task and device effects. Participant-separated validation should include a sufficiently sized external cohort and an explicit evaluation of personalization and calibration. Future work could test differences across devices, demographic groups and interaction contexts. A privacy study should define a threat model, test residual disclosure and assess any proposed privacy mechanism jointly with utility.