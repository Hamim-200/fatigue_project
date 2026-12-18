# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Data Preprocessing and Segmentation

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

For Figshare [25], the loader enumerates participants from baseline-description files and validates each keyboard/mouse CSV schema. It requires finite numeric epoch-second times and stably sorts each stream. The baseline reader requires finite increasing bounds for First and Last and rejects overlapping or reversed intervals. The two event streams share baseline boundaries on the recorded time scale. No clock offset, interpolation or alignment by browser event_timestamp is applied.

For a baseline starting at b and ending at e, the number of complete windows is max(0, floor((e − b − 10)/30)). Window j is [b + 30j, b + 30(j + 1)), in seconds. The right endpoint is excluded to avoid double assignment. The final ten seconds and any incomplete remainder do not enter the analysis. A window needs at least five keydowns for keyboard eligibility and ten Mouse Move events for mouse eligibility. The primary comparison intersects those conditions. Both classes must be present per person. Of 60 candidates, zero passed the keyboard rule and 16 passed the mouse rule. Filtering the separate mouse-only cohort for both classes retained 12 windows from three people. Absent timing summaries remain missing.

For Kaggle [26], tab-separated files are read with UTF-8 BOM handling. Entirely empty columns are removed; the audit found no remaining missing input values. Missing or invalid timestamps raise an error. Timestamps are parsed with fractional seconds as naive local times. The audit counts duplicates, negative durations and backward steps before temporal selection. It recorded 3,372 backward keyboard steps and 943 backward inactivity starts. Keyboard presses, mouse samples and ratings are sorted for windowing; inactivity records are audited but do not enter feature construction. Duplicate rating times and unknown fatigue categories require adjudication.

For a rating at r, the window ends just before r and starts at the later of r − 300 seconds and the preceding rating, if present. This prevents overlap and excludes actions taken after the outcome was reported. Presses are selected by press time. Negative holds and releases outside the window cannot contribute paired timing. Nonnegative mouse speeds count toward eligibility. Windows require at least 30 seconds, five presses and five valid speeds. All 98 rating windows are constructed and flagged before selection. Thirty-eight fail the common rule, leaving 60. The thresholds are design choices, not physiological cutoffs.

## References

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes