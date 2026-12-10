# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Part 2 — Dataset and Research Methodology

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

This chapter follows the observations from source selection to participant-held-out evaluation. Each decision is applied within its source. The purpose is to establish which comparisons the data permit before interpreting predictive performance.

## I. Dataset Sources and Descriptions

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

## II. Data Acquisition and Selection

The historical acquisition selected files for a behavioral analysis rather than mirroring either repository. The Figshare version-specific API identifies version 3 and supplies filenames, byte counts, download URLs and computed MD5 values [25]. Of 171 release files (approximately 3.20 GB), the recorded acquisition retained 10 keyboard CSVs, 10 mouse CSVs and 41 participant/task metadata or result files. These 61 files total 52,270,233 bytes. All 61 matched publisher MD5 values. Screenshots and physiological signals were outside the analysis and were excluded.

The current reproduction function selects a narrower core of 31 files: ten keyboard CSVs, ten mouse CSVs, ten baseline-description JSONs and one subject-information CSV. The function checks the release version, available space and filename safety. It compares local or newly downloaded bytes with the published MD5 before accepting a file. This core selector does not recreate the entire historical selection. The release manifest records file sizes and membership in the core.

For Kaggle [26], the saved version-1 metadata and manifest identify twelve listed files. Eight individual files, comprising four types for each person, total 5,863,949 uncompressed bytes. Keyboard, mouse-speed, inactivity and rating files were selected. Raw coordinates and application-window logs were excluded to reduce exposure and because the secondary design uses speed summaries. The loader accepts plain TSV or a one-member ZIP wrapper. Acquisition checks uncompressed member size against the manifest for wrapped downloads and byte length for plain downloads. The loader also checks the expected member name. No upstream cryptographic digest was available. The download function uses the dataset slug without an immutable version parameter. Reproduction therefore requires comparing the returned metadata and manifest with the archived version-1 evidence.

Raw inputs were retained locally in the project's data directory. Locally recorded SHA-256 values identify the acquired artifacts for later comparison. They do not authenticate Kaggle files against a publisher digest. The dataset card records CC BY 4.0 for Figshare and CC BY-SA 4.0 for Kaggle. Attribution follows the records above. These metadata do not establish individual consent for additional uses.

## III. Data Preprocessing and Segmentation

For Figshare [25], the loader enumerates participants from baseline-description files and validates each keyboard/mouse CSV schema. It requires finite numeric epoch-second times and stably sorts each stream. The baseline reader requires finite increasing bounds for First and Last and rejects overlapping or reversed intervals. The two event streams share baseline boundaries on the recorded time scale. No clock offset, interpolation or alignment by browser event_timestamp is applied.

For a baseline starting at b and ending at e, the number of complete windows is max(0, floor((e − b − 10)/30)). Window j is [b + 30j, b + 30(j + 1)), in seconds. The right endpoint is excluded to avoid double assignment. The final ten seconds and any incomplete remainder do not enter the analysis. A window needs at least five keydowns for keyboard eligibility and ten Mouse Move events for mouse eligibility. The primary comparison intersects those conditions. Both classes must be present per person. Of 60 candidates, zero passed the keyboard rule and 16 passed the mouse rule. Filtering the separate mouse-only cohort for both classes retained 12 windows from three people. Absent timing summaries remain missing.

For Kaggle [26], tab-separated files are read with UTF-8 BOM handling. Entirely empty columns are removed; the audit found no remaining missing input values. Missing or invalid timestamps raise an error. Timestamps are parsed with fractional seconds as naive local times. The audit counts duplicates, negative durations and backward steps before temporal selection. It recorded 3,372 backward keyboard steps and 943 backward inactivity starts. Keyboard presses, mouse samples and ratings are sorted for windowing; inactivity records are audited but do not enter feature construction. Duplicate rating times and unknown fatigue categories require adjudication.

For a rating at r, the window ends just before r and starts at the later of r − 300 seconds and the preceding rating, if present. This prevents overlap and excludes actions taken after the outcome was reported. Presses are selected by press time. Negative holds and releases outside the window cannot contribute paired timing. Nonnegative mouse speeds count toward eligibility. Windows require at least 30 seconds, five presses and five valid speeds. All 98 rating windows are constructed and flagged before selection. Thirty-eight fail the common rule, leaving 60. The thresholds are design choices, not physiological cutoffs.

## IV. Fatigue Label Construction

Figshare [25] defines a binary protocol contrast. Every complete eligible window within Baseline.First receives label 0 (protocol absence of fatigue). Within Baseline.Last it receives label 1 (protocol fatigue). The classification target is the position of the baseline under an assumed change in state. Independent subjective or clinical confirmation is unavailable. Intervening lesson and task records have no corresponding binary annotation under this rule. Assigning them the nearest baseline's label would manufacture ground truth.

Label availability and device coverage are separate requirements. Across the complete first baselines there is one keyboard event, and across the complete final baselines there are none. The 60 candidate windows divide evenly between labels, but no primary window is keyboard-eligible. An empty comparison has no score.

Kaggle [26] records self-ratings. No, Low and Below_Avg map to 0. Avg, Above_Avg, High and V_High map to 1. Thus a positive example includes an average rating and should be described as “at least average,” not “severe.” Neither questionnaire calibration nor a clinical threshold has been verified. Of 98 ratings, 60 have an eligible preceding observation interval under the pre-rating design. Of the retained windows, 49 are negative and 11 positive. They come from just two people; repeated reports increase the number of observations without increasing the number of independent participants.

One outcome contrasts protocol phases and the other contrasts reported categories. The two studies estimate different relationships. No shared binary target, pooled training set or Figshare-to-Kaggle transfer test is defined.

## V. Keyboard and Mouse Feature Engineering

Feature construction retains numerical summaries for a single observation interval of duration T seconds. For N press events, the press rate is R = N/T. In chronological order, IKIᵢ = tᵢ₊₁ − tᵢ. For n finite intervals, the mean is Σ IKIᵢ/n. Each family of moments below includes the arithmetic mean, population standard deviation (divisor n) and median. No finite values produce missing moments. A single finite observation has standard deviation zero.

In Figshare [25], inter-press differences span successive presses in the sorted window without a same-tab restriction. For holds, the pending key is indexed by tab and key code. Repeated downs count as presses but leave the first pending time unchanged. A matching release closes that hold. Every release updates the tab's last-release time, even without a match. Subsequent downs in that tab can reuse that release reference until another release occurs. This is not a one-to-one flight-time pairing. No releases occur in the acquired data. In Kaggle [26], each source row already pairs a press with a release. The next eligible pair's press minus the previous eligible pair's release may be negative when keys overlap.

For adjacent Figshare moves, dᵢ = √((Δxᵢ)² + (Δyᵢ)²) in screen pixels. A segment is valid only for the same tab, finite distance and 0 < Δtᵢ ≤ 2 seconds. Then vᵢ = dᵢ/Δtᵢ. For two consecutive valid segments, aᵢ = (vᵢ − vᵢ₋₁)/Δtᵢ. This is signed change in scalar speed. Event gaps include both window boundaries and all mouse event types. The inactivity proxy sums only the excess over two seconds in each gap. It measures silence in the recording, which can also occur during reading or device switching.

TABLE II. Implemented predictor families (M denotes mean, population SD and median)
|Feature or prefix|Figshare|Kaggle|
|---|---|---|
|kb_press_count|Window keydown count|Window press-row count|
|kb_press_hz|Press count / T|Press count / T|
|kb_pause_count|Count of inter-press gaps > 2 s|Same rule|
|kb_release_count|Count of release events (zero observed)|Number of valid pairs|
|kb_pair_count|Matched holds (zero observed)|Valid holds|
|kb_hold_seconds (M)|Paired hold duration; unavailable|Release minus press, valid pairs only|
|kb_interkey_seconds (M)|Successive press-time differences|Successive press-time differences|
|kb_release_to_press_seconds (M)|Press minus last release in tab; unavailable|Press minus preceding valid pair release|
|mouse_move_count|Count of Mouse Move events|Unavailable|
|mouse_event_hz|All mouse events / T|Unavailable|
|mouse_distance_pixels|Sum of valid segment lengths|Unavailable|
|mouse_click_hz|Explicit Left Click and Right Click count / T|Unavailable|
|mouse_idle_seconds|Sum of max(gap − 2 s, 0)|Unavailable|
|mouse_pause_count|Number of event gaps > 2 s|Unavailable|
|mouse_speed_pixels_s (M)|Valid segment speeds, pixels/s|Unavailable|
|mouse_acceleration_pixels_s2 (M)|Successive valid speed differences / current Δt, pixels/s²|Unavailable|
|mouse_sample_count|Unavailable|Nonnegative speed sample count|
|mouse_sample_hz|Unavailable|Valid speed samples / T|
|mouse_speed_source_units (M)|Unavailable|Nonnegative speeds, source units|

Kaggle provides speed samples in undocumented source units. No verified secondary distance, acceleration, clicks or coordinate-based path can be derived from the selected files. Conversely, the primary release permits geometric summaries but does not support hold or release-to-press measurements. A zero count of releases records what was observed; it does not imply zero dwell time.

## VI. Privacy Methodology and Experimental Design

Raw logs and derived measurements have different disclosure risks. Key identities used transiently for pairing, absolute coordinates used for primary geometry, XPath, tab identifiers, absolute time, demographics, other ratings and typed content are excluded from the predictor matrix. Participant identifiers are used for grouping, never prediction. The selector admits keyboard and mouse feature prefixes and excludes the mouse usability flag. Raw material remains locally accessible. Timing and movement can distinguish users in authentication research [10], [15]. Aggregation limits direct exposure without demonstrating anonymity. The implementation has no randomized privacy mechanism or privacy budget [20].

For each estimable feature set, logistic regression uses balanced class weights, max_iter = 3000 and seed 498. Random forest uses 200 trees, a minimum leaf size of two, balanced weights, one worker and seed 498. The support vector classifier uses an RBF kernel, C = 1, balanced weights and the library's default scale setting for gamma. A most-frequent-class dummy provides the reference prediction. Configurations were fixed. No tuning, cross-source training or external validation was performed.

LeaveOneGroupOut holds out one entire participant per fold. A group-disjointness assertion precedes fitting. Row-level splitting could place person-specific behavior on both sides [21], [22]. Each training fold fits median imputation with missingness indicators and retention of entirely empty columns, followed by standard scaling and the estimator. The fitted transformations are applied to the held-out participant. All included people must supply both labels. The primary evaluation requires at least three people; the explicitly exploratory secondary evaluation permits two. Missing coverage yields a not-estimable result rather than a fabricated score.

Pooled out-of-fold predictions yield a confusion matrix with true labels in rows, predictions in columns and class order 0, 1. Accuracy is (TP + TN)/N. Balanced accuracy averages sensitivity and specificity. Positive precision is TP/(TP + FP) and recall is TP/(TP + FN). Macro F1 averages the two class-specific harmonic means of precision and recall. Undefined precision, recall or F1 terms use zero. In particular, a model predicting no positives has positive precision zero under this convention. The 49:11 secondary imbalance makes a majority-class comparison essential [24].

Results are also calculated within each held-out participant and averaged with equal participant weights. The pooled and participant-mean summaries need not agree. For at least three folds, seed 498 generates 2,000 resamples of the participant balanced-accuracy values, with replacement and the original participant count. The 2.5th and 97.5th percentiles of resampled means form a descriptive interval. Models are not refitted. With three people the interval is unstable, and overlapping training sets do not yield independent replications [23]. With two people, only fold results and descriptive summaries are defensible; no population confidence interval is reported.

## References

[4] R. Varandas, R. Lima, S. Bermúdez I Badia, H. Silva, and H. Gamboa, “Automatic Cognitive Fatigue Detection Using Wearable fNIRS and Machine Learning,” *Sensors*, vol. 22, no. 11, Art. no. 4010, 2022. https://doi.org/10.3390/s22114010

[10] K. S. Killourhy and R. A. Maxion, “Comparing anomaly-detection algorithms for keystroke dynamics,” *2009 IEEE/IFIP International Conference on Dependable Systems and Networks*, pp. 125-134, 2009. https://doi.org/10.1109/dsn.2009.5270346

[15] M. Antal and E. Egyed-Zsigmond, “Intrusion detection using mouse dynamics,” *IET Biometrics*, vol. 8, no. 5, pp. 285-294, 2019. https://doi.org/10.1049/iet-bmt.2018.5126

[20] C. Dwork and A. Roth, “The Algorithmic Foundations of Differential Privacy,” *Foundations and Trends® in Theoretical Computer Science*, vol. 9, no. 3-4, pp. 211-487, 2014. https://doi.org/10.1561/0400000042

[21] S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, and K. P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] E. Chaibub Neto et al., “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] G. Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[24] T. Saito and M. Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes