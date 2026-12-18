# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Research Questions

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

### J. Research Questions
RQ1. Under each source's labeling and event rules, which candidate behavioral indicators can be computed, and how many windows and people support each comparison?

RQ2. Where both modalities are available, how do keyboard-only, mouse-only and combined classifiers compare on the same held-out participants and windows?

RQ3. How does interpretation change when positive-class errors and equal-participant summaries are considered alongside pooled scores?

RQ4. Which content and context fields can be omitted in the implemented comparison, and what exposure remains in locally retained records and numerical features?

RQ4 is an inventory of processing decisions, with no claim to have measured disclosure risk.

### Evidence and adequacy
RQ1 is fully addressed for the audited versions and eligibility rules by the event inventory and window counts [25], [26]. It does not establish feasibility under other rules.
 
RQ2 is partially addressed. The same 60 secondary windows support comparison across three feature sets in two held-out folds. The primary common cohort is empty.

RQ3 is addressed descriptively for the observed folds. Mouse logistic regression gave 0.605 pooled balanced accuracy and 0.438 when the two people were weighted equally. Evidence for population performance is inadequate.

RQ4 is addressed for the implemented field inventory. Identifiers are needed for grouping but excluded from predictors. No experiment estimates residual identification risk.

## References cited in this document

[25] Rui Varandas, Inês Silveira, Hugo Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes