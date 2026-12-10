# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Dataset Sources and Descriptions

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

The feasibility question begins with the unit of observation. A file can contain thousands of actions yet contribute no usable training example if those actions occur outside a labeled interval. We therefore examined the correspondence between records, time windows and people before selecting predictors.

The primary source is Cognitive Fatigue, version 3, by Rui Varandas, Inês Silveira and Hugo Gamboa [25]. The associated physiological study [4] used user-specific models. The associated protocol included a digital lesson and cognitive tasks [4]. The publisher describes ten recruited volunteers and an exclusion for insufficient duration in its original analysis. Ten keyboard–mouse file pairs are available. The identity of the excluded volunteer was not established for this reconstruction, so all ten released pairs entered the coverage audit.

The secondary source is Stress Detection by Keystroke,App & Mouse Changes, version 1, credited to the Kaggle account chaminduweerasinghe [26]. Its description reports two users and subjective ratings every 5–30 minutes. Recruitment, original collection authorship, questionnaire calibration and timezone remain unverified. The available inputs support a smaller, differently defined comparison.

TABLE I. Data available for the two analyses
|Property|Figshare [25]|Kaggle [26]|
|---|---|---|
|Keyboard|4,772 keydowns, no keyups|27,233 paired keystrokes|
|Mouse|496,178 browser and pointer events|62,013 sampled speeds|
|Outcome|First and last protocol baselines|98 subjective fatigue ratings|
|Usable cohort|No common windows. A separate mouse analysis retained 12 windows from three people.|60 common windows from two people|
|Time basis|Epoch seconds aligned with baseline metadata|Naive within-person date and time|

The Figshare keyboard rows include time, event type, tab, key code, modifier flags and a browser timestamp. Mouse rows additionally describe button, screen and page positions, scroll changes and XPath. The event_timestamp clock is distinct from the epoch-second time field used for alignment. Kaggle records paired press and release times, source mouse speeds and time-stamped ratings. The shared modality names do not make the observational units or targets interchangeable. Neither sample establishes population representativeness.

## References

[4] R. Varandas, R. Lima, S. Bermúdez I Badia, H. Silva, and H. Gamboa, “Automatic Cognitive Fatigue Detection Using Wearable fNIRS and Machine Learning,” *Sensors*, vol. 22, no. 11, Art. no. 4010, 2022. https://doi.org/10.3390/s22114010

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes