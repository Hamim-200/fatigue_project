# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Fatigue Label Construction

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Figshare [25] defines a binary protocol contrast. Every complete eligible window within Baseline.First receives label 0 (protocol absence of fatigue). Within Baseline.Last it receives label 1 (protocol fatigue). The classification target is the position of the baseline under an assumed change in state. Independent subjective or clinical confirmation is unavailable. Intervening lesson and task records have no corresponding binary annotation under this rule. Assigning them the nearest baseline's label would manufacture ground truth.

Label availability and device coverage are separate requirements. Across the complete first baselines there is one keyboard event, and across the complete final baselines there are none. The 60 candidate windows divide evenly between labels, but no primary window is keyboard-eligible. An empty comparison has no score.

Kaggle [26] records self-ratings. No, Low and Below_Avg map to 0. Avg, Above_Avg, High and V_High map to 1. Thus a positive example includes an average rating and should be described as “at least average,” not “severe.” Neither questionnaire calibration nor a clinical threshold has been verified. Of 98 ratings, 60 have an eligible preceding observation interval under the pre-rating design. Of the retained windows, 49 are negative and 11 positive. They come from just two people; repeated reports increase the number of observations without increasing the number of independent participants.

One outcome contrasts protocol phases and the other contrasts reported categories. The two studies estimate different relationships. No shared binary target, pooled training set or Figshare-to-Kaggle transfer test is defined.

## References

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes