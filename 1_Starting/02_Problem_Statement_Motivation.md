# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Problem Statement and Research Motivation

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

### F. Problem Statement
A dataset may contain keyboard events, mouse events and fatigue-related labels without containing enough events from both devices during the labeled intervals. Even where timing overlaps, protocol position and a person's fatigue rating represent different targets. With repeated observations, evaluating unseen rows can also answer a different question from evaluating an unseen person [21], [22]. Finally, uncertainty grows when few independent units are available [23], and class imbalance can obscure poor positive-class detection [24]. The problem is to determine which comparisons remain interpretable after accounting for these conditions.

### G. Research Motivation
A useful outcome for a small feasibility study is a decision about what can be estimated. If a label occurs during a quiet baseline, a missing burst of typing is evidence about the recording design, not evidence that a typist is fatigued. Conversely, if two people provide many ratings, those ratings permit a detailed description of those two cases. They offer little basis for deployment to unfamiliar users. Recording those distinctions helps a later study decide whether it needs more people, different labeling intervals or different sensors.

In Figshare [25], none of the 60 candidate windows met the keyboard requirement. Kaggle [26] permits comparison, but all 60 eligible windows came from two people.

## References cited in this document

[21] Sohrab Saeb, Luca Lonini, Arun Jayaraman, David C. Mohr, Konrad P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] Elias Chaibub Neto, Abhishek Pratap, Thanneer M. Perumal, Meghasyam Tummalacherla, Phil Snyder, Brian M. Bot, Andrew D. Trister, Stephen H. Friend, Lara Mangravite, Larsson Omberg, “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] Gaël Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[24] Takaya Saito, Marc Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432

[25] Rui Varandas, Inês Silveira, Hugo Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes