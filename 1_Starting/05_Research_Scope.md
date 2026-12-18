# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Research Scope

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

### K. Research Scope
The primary analysis uses version 3 of the Figshare Cognitive Fatigue dataset [25]. Thirty-second windows with a ten-second end guard use early and late protocol baselines. The secondary analysis uses version 1 of a separately published Kaggle collection [26]. Its available fatigue ratings were grouped into below-average versus at-least-average categories. Each window ends at its rating and reaches back at most five minutes without crossing the preceding rating. “Average” belongs to the positive category under this exploratory rule. Neither definition establishes clinical fatigue. There is no pooling, label harmonization or training on one dataset to predict the other.

Fixed logistic regression, random forest and radial-basis support vector machines are compared with a most-frequent-class rule. Each held-out fold excludes one participant from training, including fitting imputation and scaling. The study does not include prospective monitoring, personalized calibration, clinical diagnosis, domain transfer or a deployment trial. Only aggregate project evidence is reported here.

### Measurement and privacy boundaries
Figshare supplies mouse coordinates and press events without releases. Kaggle supplies paired keystroke timings and mouse-speed samples with undocumented units. Raw content, coordinates, identifiers and application context are excluded from predictors. Local raw records remain sensitive. The primary common cohort is empty and the secondary cohort contains only two people. No formal privacy mechanism was evaluated [20].

## References cited in this document

[20] Cynthia Dwork, Aaron Roth, “The Algorithmic Foundations of Differential Privacy,” *Foundations and Trends® in Theoretical Computer Science*, vol. 9, no. 3-4, pp. 211-487, 2014. https://doi.org/10.1561/0400000042

[25] Rui Varandas, Inês Silveira, Hugo Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes