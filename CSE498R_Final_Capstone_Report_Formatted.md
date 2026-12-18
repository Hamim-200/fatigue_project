# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

**Department of Electrical and Computer Engineering**  
**North South University**  
**CSE498R Research Project Report**

---

## Project Authors

**Most. Tasnima Nasrin**  
ID: 2131454642

**A.B.M Fuad Ahmed Nur**  
ID: 2132742042

**Kazi Hamim Ahmed**  
ID: 2121665042

## Faculty Advisor

[FACULTY ADVISOR NAME]  
[ADVISOR DESIGNATION]  
Department of Electrical and Computer Engineering

**Semester:** Fall 2026

---


# Letter Of Transmittal

[SUBMISSION DATE]

To

[CHAIRMAN NAME]

Chairman

Department of Electrical and Computer Engineering

North South University

Subject: Submission of CSE498R Capstone Project Report on Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

Dear Chairman,

We submit this capstone project report for CSE498R, Fall 2026, in the Department of Electrical and Computer Engineering at North South University. The project investigates the feasibility of cognitive-fatigue analysis using keyboard and mouse dynamics while limiting predictor content. It reports separate public-source audits and exploratory experiments, including unavailable comparisons and limitations of participant-independent inference.

All three members contributed collaboratively to research and implementation. We request review of the report and guidance on the remaining scientific and administrative requirements.

Sincerely,

Most. Tasnima Nasrin — 2131454642
[STUDENT SIGNATURE]    [DATE]

A.B.M Fuad Ahmed Nur — 2132742042
[STUDENT SIGNATURE]    [DATE]

Kazi Hamim Ahmed — 2121665042
[STUDENT SIGNATURE]    [DATE]

# Approval

Project: Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

Prepared by Most. Tasnima Nasrin (2131454642), A.B.M Fuad Ahmed Nur (2132742042), Kazi Hamim Ahmed (2121665042), Department of Electrical and Computer Engineering, North South University, for CSE498R, Fall 2026.

[OFFICIAL APPROVAL WORDING AND DEGREE PROGRAM TO BE CONFIRMED]

Approval status: Pending. The signature and date fields below are uncompleted.

Supervisor's Signature: [SIGNATURE]

[FACULTY ADVISOR NAME]

[ADVISOR DESIGNATION]

Department of Electrical and Computer Engineering

North South University

[APPROVAL DATE]

Chairman's Signature: [SIGNATURE]

[CHAIRMAN NAME]

[CHAIRMAN DESIGNATION]

Department of Electrical and Computer Engineering

North South University

[APPROVAL DATE]

# Declaration

[STUDENT DECLARATION TEXT PENDING CONFIRMATION BY ALL THREE AUTHORS]

The following declaration is proposed for student review and is unsigned. Its statements are not certified by preparation of this draft.

Proposed declaration: We declare that the project work presented in this report is our original collaborative work; that it has not been submitted elsewhere, in whole or in part, for another degree or diploma; and that relevant prior work and reused datasets have been acknowledged and cited. We will comply with the applicable institutional plagiarism, confidentiality and data-use requirements. [STUDENTS AND SUPERVISOR TO CONFIRM REQUIRED WORDING.]

1. Most. Tasnima Nasrin — 2131454642

[STUDENT SIGNATURE]                         [DATE]

2. A.B.M Fuad Ahmed Nur — 2132742042

[STUDENT SIGNATURE]                         [DATE]

3. Kazi Hamim Ahmed — 2121665042

[STUDENT SIGNATURE]                         [DATE]

# Acknowledgements

We thank the Department of Electrical and Computer Engineering at North South University and acknowledge the dataset publishers and research community whose resources supported this work.

[ACKNOWLEDGEMENT OF FACULTY ADVISOR TO BE CONFIRMED]

# Abstract

Everyday computer interactions offer a possible way to study cognitive fatigue. This project examined whether two existing datasets support a comparison of keyboard and mouse features for people excluded from training. Separate analyses used protocol baseline periods in one dataset and subjective fatigue ratings in the other. The first source contained no eligible common keyboard and mouse windows under the implemented rules. Its separate mouse analysis retained twelve windows from three people. The second source retained sixty common windows from two people. Mouse logistic regression performed better when balanced accuracy was pooled across windows than when participants were weighted equally. Combining features did not consistently improve performance. The small samples and incompatible label definitions limit generalization. Data minimization reduced direct exposure in the model inputs, while residual disclosure risk remains unmeasured. The study documents where existing recordings support analysis and where improved measurement is necessary.

Automatic contents, figures and tables are generated in Word.

## Contents

- [Letter of Transmittal](#letter-of-transmittal)
- [Approval](#approval)
- [Declaration](#declaration)
- [Acknowledgements](#acknowledgements)
- [Abstract](#abstract)
- [Chapter 1 — Introduction](#chapter-1-introduction)
- [Chapter 2 — Research Literature Review](#chapter-2-research-literature-review)
- [Chapter 3 — Methodology](#chapter-3-methodology)
- [Chapter 4 — Investigation, Experiment, Results, Analysis and Discussion](#chapter-4-investigationexperiment-result-analysis-and-discussion)
- [Chapter 5 — Impacts of the Project](#chapter-5-impacts-of-the-project)
- [Chapter 6 — Project Planning and Budget](#chapter-6-project-planning-and-budget)
- [Chapter 7 — Complex Engineering Problems and Activities](#chapter-7-complex-engineering-problems-and-activities)
- [Chapter 8 — Conclusions](#chapter-8-conclusions)
- [References](#references)

---

# Chapter 1 Introduction
## 1.1 Background of the Study
Cognitive or mental fatigue describes changes in perceived effort and in the ability or willingness to sustain cognitive performance after demanding activity. Its effects depend on what a task requires. During prolonged visual attention, responses slowed and both missed targets and false alarms increased [1]. Following sustained cognitive work, performance deteriorated on planning and flexibility tasks while a simple memory task showed no comparable decrement [2]. Interruptions can make these changes consequential at a workstation. In a multitasking experiment, fatigue affected how rapidly participants resumed their primary task [3]. Physical fatigue, by comparison, concerns the capacity to sustain muscular activity. During typing, discomfort, motor effort and attention can vary together. A pause or a slow movement cannot identify which changed.

Researchers have assessed fatigue through ratings, performance tests, electrophysiological measurements and wearable functional near-infrared spectroscopy (fNIRS) [1], [3], [4]. A physiological signal provides another observation of the task, but the experimental label still requires scrutiny. In the fNIRS study, early and late protocol periods defined the classification target. Effectiveness varied across personalized models [4]. Routine input devices offer a different opportunity. They can measure the timing of actions during ordinary work, subject to the condition that a person is actually using the observed device [5], [6].

## 1.2 Keystroke Dynamics
Keystroke dynamics describe the timing and sequence of keyboard actions. Dwell time runs from pressing a key to releasing it. A press-to-press interval runs between successive presses and includes any intervening hold or overlap. Release-to-next-press timing answers a different question. A press rate counts events per unit of observation time. The spread of intervals, long gaps and changes in rate describe variability that a mean can conceal. Symptoms can increase during sustained typing even when average speed remains stable [7]. Smartphone results also suggest a nonlinear relationship between typing performance and time awake [8]. Release-based daytime fatigue classification [9] and fixed-password authentication [10] illustrate two different uses of similar timing observations.

The primary Figshare keyboard stream contains presses but no releases. Inter-press intervals are possible where sufficient events occur. Dwell is unobserved, and no primary labeled window qualifies for keyboard modeling. The secondary source supplies paired times, allowing summaries of holds for valid pairs inside the observation window. Neither rate is a words-per-minute estimate. The implementation omits typed text, and it does not reconstruct words to estimate typing accuracy.

## 1.3 Mouse Dynamics
Mouse dynamics describe how a pointer moves and how buttons are used. Given successive timestamped coordinates, path distance is the sum of valid segment lengths, speed divides segment length by elapsed time, and acceleration measures change in velocity or speed per unit time according to the chosen definition. Click frequency counts observed button events per unit time. A gap in the event stream can mark reading, device switching or missing capture. The present analysis calls it an event gap without assuming the user was resting. A mouse-fatigue study used vertical movement and left clicks [11]. Other studies linked trajectories to experimentally manipulated workload [12] and examined their association with stress, with mixed findings [13], [14]. Cursor actions have also been used to recognize impostors [15].

Figshare provides timestamped coordinates and action types. The feature extractor excludes segments crossing tabs, gaps longer than two seconds and invalid time increments. Kaggle supplies sampled mouse speed of undocumented physical units. The secondary model summarizes these samples and their frequency. Coordinates and click histories were not acquired for that comparison, so the model cannot reproduce the movement–click correlation in [11].

## 1.4 Multimodal Behavioral Analysis
Typing and pointing can sample different phases of one task. A person may alternate between composing text and selecting objects, so one channel may be sparse precisely when the other is active. Combining their summaries is meaningful only if the streams refer to the same person, interval and outcome. A simulated office study compared behavioral and cardiac features for stress and affect [16]. Instrumented-peripheral work tested pressure and timing under induced stress [17]. Few-shot classification of photographic affect categories used keyboard and mouse data from two people [18]. A break-scheduling framework explicitly includes typing rhythm and mouse movement among its fatigue-related inputs [19]. These studies motivate a matched comparison. They provide no general ordering of keyboard-only, mouse-only and combined fatigue classifiers.

## 1.5 Privacy Considerations
Input logs can contain text, timestamps, window context, positions and stable movement rhythms. Even with identical typed content, timing can distinguish users [10]. Mouse-action sequences also supported impostor detection [15]. One concrete alternative is to retain timing and a limited correction marker at collection, as in the office typing study [6]. Our retrospective analysis has a different boundary. It excludes key identities, text, raw coordinates, application context, absolute times and participant identifiers from the predictor matrix. Identifiers remain necessary to keep a person's windows together during evaluation. Raw source files already retained locally remain sensitive.

Minimizing predictors limits direct exposure and can also remove useful context, such as target geometry or the reason for a pause. No experiment here measures the privacy–utility trade-off or an attacker's success. Differential privacy requires a specified randomized mechanism with a bound on how its output distribution changes between neighboring datasets [20]. This project specifies neither a privacy budget nor such a mechanism. Its title identifies a research direction. The demonstrated measure is data minimization.

## 1.6 Problem Statement
A dataset may contain keyboard events, mouse events and fatigue-related labels without containing enough events from both devices during the labeled intervals. Even where timing overlaps, protocol position and a person's fatigue rating represent different targets. With repeated observations, evaluating unseen rows can also answer a different question from evaluating an unseen person [21], [22]. Finally, uncertainty grows when few independent units are available [23], and class imbalance can obscure poor positive-class detection [24]. The problem is to determine which comparisons remain interpretable after accounting for these conditions.

## 1.7 Research Motivation
A useful outcome for a small feasibility study is a decision about what can be estimated. If a label occurs during a quiet baseline, a missing burst of typing is evidence about the recording design, not evidence that a typist is fatigued. Conversely, if two people provide many ratings, those ratings permit a detailed description of those two cases. They offer little basis for deployment to unfamiliar users. Recording those distinctions helps a later study decide whether it needs more people, different labeling intervals or different sensors.

## 1.8 Research Aim
Determine whether two existing sources support participant-separated comparisons of fatigue-related labels using content-free numerical keyboard and mouse summaries, and characterize the limitations of the comparisons they permit.

## 1.9 Research Objectives
First, enumerate labeled windows, event coverage and eligible participants for each modality. Second, map candidate timing and motion features to measurements present in each source. Third, compare fixed keyboard-only, mouse-only and combined baselines on identical observations wherever possible. Fourth, contrast pooled performance with participant-fold performance and a majority baseline. Finally, document the excluded predictor fields and the sensitive information retained elsewhere in the workflow.

## 1.10 Research Questions
RQ1. Under each source's labeling and event rules, which candidate behavioral indicators can be computed, and how many windows and people support each comparison? RQ2. Where both modalities are available, how do keyboard-only, mouse-only and combined classifiers compare on the same held-out participants and windows? RQ3. How does interpretation change when positive-class errors and equal-participant summaries are considered alongside pooled scores? RQ4. Which content and context fields can be omitted in the implemented comparison, and what exposure remains in locally retained records and numerical features? RQ4 is an inventory of processing decisions, with no claim to have measured disclosure risk.

## 1.11 Research Scope
The primary analysis uses version 3 of the Figshare Cognitive Fatigue dataset [25]. Thirty-second windows with a ten-second end guard use early and late protocol baselines. The secondary analysis uses version 1 of a separately published Kaggle collection [26]. Its available fatigue ratings were grouped into below-average versus at-least-average categories. Each window ends at its rating and reaches back at most five minutes without crossing the preceding rating. “Average” belongs to the positive category under this exploratory rule. Neither definition establishes clinical fatigue. There is no pooling, label harmonization or training on one dataset to predict the other.

Fixed logistic regression, random forest and radial-basis support vector machines are compared with a most-frequent-class rule. Each held-out fold excludes one participant from training, including fitting imputation and scaling. The study does not include prospective monitoring, personalized calibration, clinical diagnosis, domain transfer or a deployment trial. Only aggregate project evidence is reported here.

## 1.12 Research Contributions
The intended comparison spans three feature sets. The implementation supports an eligibility audit in both sources, a separate mouse-only primary exploration and a matched three-way secondary comparison. The main evidence is a documented boundary on what the recordings permit. A larger prospective cohort with synchronized measurements and prospectively defined labels would address a different question and remains future work.

# Chapter 2 Research Literature Review
## 2.1 Fatigue depends on how the outcome is defined
A useful distinction across the literature is between a state, the exposure expected to induce it and the observation used to measure it. Boksem and colleagues recorded subjective fatigue and changes in attention during prolonged work [1]. Van der Linden and colleagues compared performance across tasks after cognitive exertion [2]. Chen and colleagues manipulated interruptions as well as task complexity and fatigue [3]. These designs allow narrower inferences than a universal claim that mental fatigue slows every action. An individual can preserve performance on a simple task while planning or resumption becomes less efficient.

The distinction also affects interpretation of physiological models. Varandas and colleagues fitted models within each of ten volunteers and observed marked differences between people [4]. Their early and late labels depend on a protocol assumption. A successful within-person classifier can distinguish changes during a session even if its features are unsuitable for a new participant. Conversely, a lack of keyboard events in those periods says nothing about whether the physiological response exists. Reusing the associated HCI release requires an independent assessment of its event coverage.

## 2.2 Typing studies agree on sensitivity but differ on the meaning of change
Acien and colleagues adapted a representation originally developed for authentication and tested it on sleep-inertia sessions [5]. This shows how a learned timing representation can distinguish particular conditions. Unlabeled habitual typing in the same paper supported a study of daily trends, with weaker evidence about a person's fatigue at a particular instant. Ulinskas and colleagues used press and release information to recognize three qualitative daytime-fatigue classes [9]. Their reported accuracy concerns that particular classification task. It is not a benchmark for a binary self-rating task or for a dataset with presses alone.

Naturalistic and controlled studies also differ on the role of speed. In six weeks of office work, de Jong and colleagues observed that the balance between typing speed and correction changed with time of day [6]. Only 22 of 45 enrolled workers had sufficient continuous typing for analysis. Liang and colleagues found increasing symptoms and hand-specific interval changes during a 90-minute typing task despite stable average speed [7]. In 366 medical interns, Fang and colleagues linked smartphone typing speed nonlinearly to elapsed time since waking [8]. Task, device and time reference therefore change what one can infer from a slowing or speeding typist. The office study's exclusion count is particularly relevant here. A system that requires enough typing may systematically omit people or activities generating the least typing.

## 2.3 Mouse evidence ranges from direct fatigue reports to null stress results
Hagimoto and colleagues compared recent mouse behavior with an early personal reference, relating vertical movement and left clicks to hourly reports of fatigue in ten students [11]. Their correlation rule achieved precision of 0.54 and recall of 0.53. Its precision advantage over the reported baselines came with lower recall than the random forest. Their comparison models used an 80/20 split of data points. A participant-held-out estimate is not established by that description. The early reference and the need for click and trajectory data are material differences from the present study.

Different tasks can produce opposing movement changes. Adding arithmetic demand reduced trajectory deviation in a pointing experiment, whereas decreasing the target size increased deviation [12]. In seven weeks of ordinary office work, a Bayesian analysis of 70 people found an association between self-reported stress and the speed–accuracy trade-off [13]. By contrast, four cursor tasks in a 994-person stress experiment showed little systematic discrimination despite a difference in reported stress [14]. The field study estimated an association under natural task selection. The experiment asked whether an induced condition could be recognized across people. Neither is a direct validation of mouse speed as an indicator of fatigue.

## 2.4 Combining inputs changes the measurement question
Naegelin and colleagues compared keyboard, mouse and heart-rate variability features from 90 participants in a simulated office. Gradient boosting with behavioral features performed well relative to the cardiac alternatives for the studied stress and affect targets [16]. Silva and colleagues evaluated instrumented keyboards and mice with participant holdout. Adding pressure to keyboard timing improved classification of induced stress relative to timing alone [17]. Pressure plus timing on one keyboard is a different comparison from combining ordinary mouse speed and keyboard timing. The feature set, availability of instrumentation and target all matter.

Gautam and colleagues used few-shot learning for sparsely represented photographic affect categories [18]. Their source overlaps with the present secondary study. Different labels and evaluation protocols prevent treating that work as independent replication. Mescarenhas and colleagues explicitly proposed multimodal fatigue-aware break scheduling [19]. The accessible abstract describes a system design without establishing participant-independent accuracy or the contribution of each peripheral. Together these publications establish precedents for multimodal monitoring, including fatigue-oriented designs. They leave open whether adding a sparse channel helps when all models must use the same people and intervals.

## 2.5 Identity signal, content minimization and evaluation
The shared-password experiment of Killourhy and Maxion is useful because lexical content is held constant across users [10]. Timing differences remain useful to an authentication system in that setting. Antal and Egyed-Zsigmond obtained impostor discrimination from mouse actions, with differences across action types and session lengths [15]. Neither study measures re-identification from this project's aggregate features. Both give a reason to withhold any anonymity claim. De Jong and colleagues' selective key marking [6] illustrates a collection-level intervention. Our implementation can restrict modeling inputs after acquisition, but that cannot retroactively minimize the original collection. Nor can dropping columns certify differential privacy [20].

Validation has a related unit-of-analysis problem. Saeb and colleagues compared record-wise and subject-wise splits using real and simulated data [21]. Chaibub Neto and colleagues used permutations to show how repeated observations can carry identity signal into record-wise diagnostic estimates [22]. Diagnosis may be constant for a person while fatigue varies, so their numerical results do not quantify bias here. The design implication is to state the intended test unit and prevent the same individual appearing on both sides. Varoquaux's experiments further show why dispersion across folds can understate prediction uncertainty [23]. Holding people apart is necessary for the present question, but two independent test people remain two people.

With 49 negative and 11 positive secondary windows, always predicting the majority is correct on 49 of 60 windows while missing every positive. Saito and Rehmsmeier showed how evaluation under class imbalance changes when attention shifts to precision and recall [24]. Here we report positive-class errors, macro F1 and balanced accuracy, the mean of sensitivity and specificity. We do not infer a precision–recall curve from a single confusion matrix. Pooled class recalls weight people according to the number of examples they supply for each class. Equal-participant averaging answers a different question.

## 2.6 Research Gap Analysis

Table I compares the inferential questions that are closest to this project. Existing work already covers keyboard-based fatigue, mouse-based fatigue, joint behavioral stress monitoring and participant-independent testing. The gap addressed here concerns the compatibility of labels, timestamps, events and evaluation units in two specific reusable sources. Its importance is empirical. The presence of two streams in a release does not establish that a matched comparison can be made during the labeled periods.

**TABLE I. Comparison of prior designs with the present feasibility question**

| Evidence | What it establishes | What remains open here |
|---|---|---|
| Typing [5], [6], [9] | Timing can distinguish selected states or vary across work periods. | Are there enough labeled presses or releases? |
| Mouse [11], [12] | Personal click–motion changes and task geometry can affect interpretation. | Can sampled speed recover either measure? |
| Joint inputs [16]–[19] | Multiple channels have been studied for stress, affect or fatigue-oriented scheduling. | Does fusion help on identical fatigue-labeled windows? |
| Evaluation [21]–[24] | Participant overlap, sample size and prevalence change interpretation. | Do pooled and per-person results agree? |
| Identity [10], [15] | Timing and movement can distinguish users in authentication tasks. | Which identifying inputs or residual traces remain? |

For Figshare, 60 candidate windows yielded no keyboard-eligible windows and 16 mouse-eligible windows. The common cohort was empty. After additionally requiring both classes per person, the separate mouse-only exploration contained 12 windows from three people. Reporting an accuracy of zero for the common cohort would imply a test that never occurred. For Kaggle, 60 of 98 rating windows survived the stated rules and came from two people. These different denominators answer different questions about feasibility.

The gap extends to interpretation after a model can be fitted. On the secondary common cohort, mouse-only logistic regression had pooled balanced accuracy of 0.605, whereas equal weighting of the two participant-fold balanced accuracies gave 0.438. Both participant-fold scores were below 0.5. The difference follows from the weighting of class-specific counts and does not demonstrate transferable discrimination. Combined features showed no consistent advantage. Published work on other targets supplies reasons to test the comparison, but no basis for changing this result.

## 2.7 Research Novelty and Expected Contributions

The study's distinctive contribution is a reproducible decision about eligibility before performance is interpreted. Under the specified primary rules, it records why a seemingly available comparison is not estimable. Under a separate self-report definition, it keeps people and windows fixed across three feature sets and shows how the summary changes with the unit of aggregation. Reporting an empty cohort and discrepant pooled and per-person results preserves evidence that would disappear from a table containing only the best-performing configuration.

The privacy contribution is a documented distinction between fields acquired, fields used to construct aggregates and fields admitted to prediction. In particular, excluding raw coordinates from the secondary acquisition differs from using primary coordinates locally to derive a summary. The project has not tested whether an adversary can link those summaries to a person. A subsequent study could minimize fields at collection, independently validate the outcome and enroll enough people to estimate between-person variation. The present contribution is restricted to feasibility in the two sources under the stated rules. It introduces no new classifier and provides no evidence for clinical diagnosis, population-wide detection or formal differential privacy.

# Chapter 3 Methodology
## 3.1 Dataset Sources and Descriptions

The feasibility question begins with the unit of observation. A file can contain thousands of actions yet contribute no usable training example if those actions occur outside a labeled interval. We therefore examined the correspondence between records, time windows and people before selecting predictors.

The primary source is Cognitive Fatigue, version 3, by Rui Varandas, Inês Silveira and Hugo Gamboa [25]. The associated physiological study [4] used user-specific models. The associated protocol included a digital lesson and cognitive tasks [4]. The publisher describes ten recruited volunteers and an exclusion for insufficient duration in its original analysis. Ten keyboard–mouse file pairs are available. The identity of the excluded volunteer was not established for this reconstruction, so all ten released pairs entered the coverage audit.

The secondary source is Stress Detection by Keystroke,App & Mouse Changes, version 1, credited to the Kaggle account chaminduweerasinghe [26]. Its description reports two users and subjective ratings every 5–30 minutes. Recruitment, original collection authorship, questionnaire calibration and timezone remain unverified. The available inputs support a smaller, differently defined comparison.

**TABLE II. Data available for the two analyses**
|Property|Figshare [25]|Kaggle [26]|
|---|---|---|
|Keyboard|4,772 keydowns, no keyups|27,233 paired keystrokes|
|Mouse|496,178 browser and pointer events|62,013 sampled speeds|
|Outcome|First and last protocol baselines|98 subjective fatigue ratings|
|Usable cohort|No common windows. A separate mouse analysis retained 12 windows from three people.|60 common windows from two people|
|Time basis|Epoch seconds aligned with baseline metadata|Naive within-person date and time|

The Figshare keyboard rows include time, event type, tab, key code, modifier flags and a browser timestamp. Mouse rows additionally describe button, screen and page positions, scroll changes and XPath. The event_timestamp clock is distinct from the epoch-second time field used for alignment. Kaggle records paired press and release times, source mouse speeds and time-stamped ratings. The shared modality names do not make the observational units or targets interchangeable. Neither sample establishes population representativeness.

## 3.2 Data Acquisition and Selection

The historical acquisition selected files for a behavioral analysis rather than mirroring either repository. The Figshare version-specific API identifies version 3 and supplies filenames, byte counts, download URLs and computed MD5 values [25]. Of 171 release files (approximately 3.20 GB), the recorded acquisition retained 10 keyboard CSVs, 10 mouse CSVs and 41 participant/task metadata or result files. These 61 files total 52,270,233 bytes. All 61 matched publisher MD5 values. Screenshots and physiological signals were outside the analysis and were excluded.

The current reproduction function selects a narrower core of 31 files: ten keyboard CSVs, ten mouse CSVs, ten baseline-description JSONs and one subject-information CSV. The function checks the release version, available space and filename safety. It compares local or newly downloaded bytes with the published MD5 before accepting a file. This core selector does not recreate the entire historical selection. The release manifest records file sizes and membership in the core.

For Kaggle [26], the saved version-1 metadata and manifest identify twelve listed files. Eight individual files, comprising four types for each person, total 5,863,949 uncompressed bytes. Keyboard, mouse-speed, inactivity and rating files were selected. Raw coordinates and application-window logs were excluded to reduce exposure and because the secondary design uses speed summaries. The loader accepts plain TSV or a one-member ZIP wrapper. Acquisition checks uncompressed member size against the manifest for wrapped downloads and byte length for plain downloads. The loader also checks the expected member name. No upstream cryptographic digest was available. The download function uses the dataset slug without an immutable version parameter. Reproduction therefore requires comparing the returned metadata and manifest with the archived version-1 evidence.

Raw inputs were retained locally in the project's data directory. Locally recorded SHA-256 values identify the acquired artifacts for later comparison. They do not authenticate Kaggle files against a publisher digest. The dataset card records CC BY 4.0 for Figshare and CC BY-SA 4.0 for Kaggle. Attribution follows the records above. These metadata do not establish individual consent for additional uses.

## 3.3 Data Preprocessing and Segmentation

For Figshare [25], the loader enumerates participants from baseline-description files and validates each keyboard/mouse CSV schema. It requires finite numeric epoch-second times and stably sorts each stream. The baseline reader requires finite increasing bounds for First and Last and rejects overlapping or reversed intervals. The two event streams share baseline boundaries on the recorded time scale. No clock offset, interpolation or alignment by browser event_timestamp is applied.

For a baseline starting at b and ending at e, the number of complete windows is max(0, floor((e − b − 10)/30)). Window j is [b + 30j, b + 30(j + 1)), in seconds. The right endpoint is excluded to avoid double assignment. The final ten seconds and any incomplete remainder do not enter the analysis. A window needs at least five keydowns for keyboard eligibility and ten Mouse Move events for mouse eligibility. The primary comparison intersects those conditions. Both classes must be present per person. Of 60 candidates, zero passed the keyboard rule and 16 passed the mouse rule. Filtering the separate mouse-only cohort for both classes retained 12 windows from three people. Absent timing summaries remain missing.

For Kaggle [26], tab-separated files are read with UTF-8 BOM handling. Entirely empty columns are removed; the audit found no remaining missing input values. Missing or invalid timestamps raise an error. Timestamps are parsed with fractional seconds as naive local times. The audit counts duplicates, negative durations and backward steps before temporal selection. It recorded 3,372 backward keyboard steps and 943 backward inactivity starts. Keyboard presses, mouse samples and ratings are sorted for windowing; inactivity records are audited but do not enter feature construction. Duplicate rating times and unknown fatigue categories require adjudication.

For a rating at r, the window ends just before r and starts at the later of r − 300 seconds and the preceding rating, if present. This prevents overlap and excludes actions taken after the outcome was reported. Presses are selected by press time. Negative holds and releases outside the window cannot contribute paired timing. Nonnegative mouse speeds count toward eligibility. Windows require at least 30 seconds, five presses and five valid speeds. All 98 rating windows are constructed and flagged before selection. Thirty-eight fail the common rule, leaving 60. The thresholds are design choices, not physiological cutoffs.

## 3.4 Fatigue Label Construction

Figshare [25] defines a binary protocol contrast. Every complete eligible window within Baseline.First receives label 0 (protocol absence of fatigue). Within Baseline.Last it receives label 1 (protocol fatigue). The classification target is the position of the baseline under an assumed change in state. Independent subjective or clinical confirmation is unavailable. Intervening lesson and task records have no corresponding binary annotation under this rule. Assigning them the nearest baseline's label would manufacture ground truth.

Label availability and device coverage are separate requirements. Across the complete first baselines there is one keyboard event, and across the complete final baselines there are none. The 60 candidate windows divide evenly between labels, but no primary window is keyboard-eligible. An empty comparison has no score.

Kaggle [26] records self-ratings. No, Low and Below_Avg map to 0. Avg, Above_Avg, High and V_High map to 1. Thus a positive example includes an average rating and should be described as “at least average,” not “severe.” Neither questionnaire calibration nor a clinical threshold has been verified. Of 98 ratings, 60 have an eligible preceding observation interval under the pre-rating design. Of the retained windows, 49 are negative and 11 positive. They come from just two people; repeated reports increase the number of observations without increasing the number of independent participants.

One outcome contrasts protocol phases and the other contrasts reported categories. The two studies estimate different relationships. No shared binary target, pooled training set or Figshare-to-Kaggle transfer test is defined.

## 3.5 Keyboard and Mouse Feature Engineering

Feature construction retains numerical summaries for a single observation interval of duration T seconds. For N press events, the press rate is R = N/T. In chronological order, IKIᵢ = tᵢ₊₁ − tᵢ. For n finite intervals, the mean is Σ IKIᵢ/n. Each family of moments below includes the arithmetic mean, population standard deviation (divisor n) and median. No finite values produce missing moments. A single finite observation has standard deviation zero.

In Figshare [25], inter-press differences span successive presses in the sorted window without a same-tab restriction. For holds, the pending key is indexed by tab and key code. Repeated downs count as presses but leave the first pending time unchanged. A matching release closes that hold. Every release updates the tab's last-release time, even without a match. Subsequent downs in that tab can reuse that release reference until another release occurs. This is not a one-to-one flight-time pairing. No releases occur in the acquired data. In Kaggle [26], each source row already pairs a press with a release. The next eligible pair's press minus the previous eligible pair's release may be negative when keys overlap.

For adjacent Figshare moves, dᵢ = √((Δxᵢ)² + (Δyᵢ)²) in screen pixels. A segment is valid only for the same tab, finite distance and 0 < Δtᵢ ≤ 2 seconds. Then vᵢ = dᵢ/Δtᵢ. For two consecutive valid segments, aᵢ = (vᵢ − vᵢ₋₁)/Δtᵢ. This is signed change in scalar speed. Event gaps include both window boundaries and all mouse event types. The inactivity proxy sums only the excess over two seconds in each gap. It measures silence in the recording, which can also occur during reading or device switching.

**TABLE III. Implemented predictor families (M denotes mean, population SD and median)**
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

## 3.6 Privacy Methodology and Experimental Design

Raw logs and derived measurements have different disclosure risks. Key identities used transiently for pairing, absolute coordinates used for primary geometry, XPath, tab identifiers, absolute time, demographics, other ratings and typed content are excluded from the predictor matrix. Participant identifiers are used for grouping, never prediction. The selector admits keyboard and mouse feature prefixes and excludes the mouse usability flag. Raw material remains locally accessible. Timing and movement can distinguish users in authentication research [10], [15]. Aggregation limits direct exposure without demonstrating anonymity. The implementation has no randomized privacy mechanism or privacy budget [20].

For each estimable feature set, logistic regression uses balanced class weights, max_iter = 3000 and seed 498. Random forest uses 200 trees, a minimum leaf size of two, balanced weights, one worker and seed 498. The support vector classifier uses an RBF kernel, C = 1, balanced weights and the library's default scale setting for gamma. A most-frequent-class dummy provides the reference prediction. Configurations were fixed. No tuning, cross-source training or external validation was performed.

LeaveOneGroupOut holds out one entire participant per fold. A group-disjointness assertion precedes fitting. Row-level splitting could place person-specific behavior on both sides [21], [22]. Each training fold fits median imputation with missingness indicators and retention of entirely empty columns, followed by standard scaling and the estimator. The fitted transformations are applied to the held-out participant. All included people must supply both labels. The primary evaluation requires at least three people; the explicitly exploratory secondary evaluation permits two. Missing coverage yields a not-estimable result rather than a fabricated score.

Pooled out-of-fold predictions yield a confusion matrix with true labels in rows, predictions in columns and class order 0, 1. Accuracy is (TP + TN)/N. Balanced accuracy averages sensitivity and specificity. Positive precision is TP/(TP + FP) and recall is TP/(TP + FN). Macro F1 averages the two class-specific harmonic means of precision and recall. Undefined precision, recall or F1 terms use zero. In particular, a model predicting no positives has positive precision zero under this convention. The 49:11 secondary imbalance makes a majority-class comparison essential [24].

Results are also calculated within each held-out participant and averaged with equal participant weights. The pooled and participant-mean summaries need not agree. For at least three folds, seed 498 generates 2,000 resamples of the participant balanced-accuracy values, with replacement and the original participant count. The 2.5th and 97.5th percentiles of resampled means form a descriptive interval. Models are not refitted. With three people the interval is unstable, and overlapping training sets do not yield independent replications [23]. With two people, only fold results and descriptive summaries are defensible; no population confidence interval is reported.

## 3.7 Software architecture and reproducibility

The two source-specific paths share an evaluation routine and retain separate fitted models and targets. Data loading and audits precede window feature assembly. The feature matrix flows through eligibility checks and participant-disjoint training before summary generation.

![Separate Figshare and Kaggle workflows](../parts/part3/part3_architecture_flowchart.png)

Figure 1. Source-specific processing and evaluation paths.

The repository pins NumPy 2.5.5, pandas 3.1.1 and scikit-learn 1.9.1. The documented Python interpreter is 3.14.10. Five executed Jupyter notebooks cover audit, exploration, feature engineering, baseline fitting and evaluation. Thirteen historical test cases cover event continuity, feature validity, group separation and saved-result reconciliation. The frozen evidence manifest contains 29 checksums. An authorized reproduction should use a separate working copy because the training and notebook entry points write repository-relative outputs. The historical Kaggle manifest is needed because its download slug does not pin a release. See the Part 3 reproduction guide for entry-point write effects.

# Chapter 4 Investigation/Experiment, Result, Analysis and Discussion
## 4.1 Experimental Overview and Dataset Feasibility

The experiments assess whether each source supports participant-held-out comparison of keyboard, mouse and combined numerical features. Figshare uses the first and last protocol baselines [25]. Kaggle uses below-average versus at-least-average subjective fatigue [26]. The analyses use separate labels and model fits.

**TABLE IV. Recorded window eligibility and exclusions**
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

![Fig. 1. Separate cohort flows from event records to eligible windows. Figshare uses protocol labels and Kaggle uses subjective ratings.](../parts/part4/figures/01_cohort_flow.png)

Figure 2. Separate cohort flows from event records to eligible windows. Figshare uses protocol labels and Kaggle uses subjective ratings.

![Fig. 2. Class distributions in the evaluated cohorts. The same class number represents different outcomes across the two sources.](../parts/part4/figures/02_class_distribution.png)

Figure 3. Class distributions in the evaluated cohorts. The same class number represents different outcomes across the two sources.

## 4.2 Figshare Experimental Results

The complete Figshare release subset included 4,772 keydown events and 496,178 mouse events across ten HCI pairs [25]. The complete first baselines contained one keyboard event and the last baselines contained none. No releases were recorded. A keyboard window required at least five keydowns, and a mouse window required at least ten movements. None of the explicitly labeled candidate windows met the keyboard threshold. This is an eligibility failure before training. It does not establish model failure or lack of a keyboard signal in a more suitable recording.

The evaluated cohort contains 12 mouse-only windows from three participants, six per class. Each model used three held-out folds. Table V reports pooled window metrics and a separate equal-participant mean BA. Precision and recall use class 1. The complete fold metrics appear in the participant analysis.

**TABLE V. Figshare mouse-only scores**
| Group | Model | Acc. | BA | Prec. | Recall | Macro F1 | Mean BA |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mouse exploration | LR | 0.750 | 0.750 | 1.000 | 0.500 | 0.733 | 0.806 |
| mouse exploration | RF | 0.583 | 0.583 | 0.600 | 0.500 | 0.580 | 0.556 |
| mouse exploration | SVM | 0.750 | 0.750 | 0.714 | 0.833 | 0.748 | 0.778 |
| mouse exploration | Dummy | 0.333 | 0.333 | 0.375 | 0.500 | 0.314 | 0.500 |

**TABLE VI. Figshare pooled confusion counts**
| Group | Model | TN | FP | FN | TP |
| --- | --- | --- | --- | --- | --- |
| mouse exploration | LR | 6 | 0 | 3 | 3 |
| mouse exploration | RF | 4 | 2 | 3 | 3 |
| mouse exploration | SVM | 4 | 2 | 1 | 5 |
| mouse exploration | Dummy | 1 | 5 | 3 | 3 |

The SVM detected five of six positive windows and misclassified two negatives. Logistic regression detected three positives with zero false positives. The accuracy and BA tie conceals these different errors. The dummy's pooled BA differs from its mean fold BA because its predictions and class distributions vary across folds. None of these results estimates a matched keyboard–mouse contrast.

![Fig. 3. Pooled confusion matrices for the 12-window Figshare mouse exploration. Cells count windows.](../parts/part4/figures/06_confusion_figshare.png)

Figure 4. Pooled confusion matrices for the 12-window Figshare mouse exploration. Cells count windows.

## 4.3 Kaggle Experimental Results

The secondary experiment retained 60 pre-rating windows from two participants [26]. The two held-out folds have 21 and 39 windows, respectively, with eight and three positive ratings. Overall, 49 ratings were below average and 11 were at least average. Three feature groups were evaluated on identical rows and held-out groups. The mouse predictors summarize recorded speed samples in undocumented source units. Positive outcomes include the average category.

**TABLE VII. Kaggle common-cohort scores**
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

**TABLE VIII. Kaggle pooled confusion counts**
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

![Fig. 4. Pooled confusion matrices for the 60-window Kaggle common cohort. Cells count windows.](../parts/part4/figures/06_confusion_kaggle.png)

Figure 5. Pooled confusion matrices for the 60-window Kaggle common cohort. Cells count windows.

## 4.4 Model and Modality Comparison

Kaggle provides the controlled comparison across feature groups in this study. Each modality uses the same 60 windows and two participant holdouts. Figshare supplies a separate mouse exploration with different labels and eligibility. Comparing their scores as a modality experiment would confound dataset and cohort differences.

Among secondary configurations, mouse logistic regression has the highest pooled BA (0.605) and macro F1 (0.581). The dummy has the highest accuracy (0.817). Keyboard SVM has the lowest pooled BA (0.392), and combined logistic regression has the lowest accuracy (0.383) and macro F1 (0.362). These rankings depend on the metric. Mouse logistic regression records both held-out BA scores below 0.5. Its pooled advantage therefore does not translate into an equal-participant advantage.

Combined random forest has the highest equal-participant BA (0.528) in the secondary comparison. Its pooled BA (0.464) remains below the dummy's 0.500. Its macro F1 (0.460) exceeds that of the mouse-only forest (0.444), while its pooled BA is lower. With combined features, SVM also has a slightly higher participant mean than its mouse-only counterpart. The comparison shows isolated improvements alongside losses. Fusion has no consistent advantage across measures or learners. The observed ranking does not select a universal model.

![Fig. 5. Pooled balanced accuracy by model on the 60 common Kaggle windows from two participants.](../parts/part4/figures/03_model_comparison.png)

Figure 6. Pooled balanced accuracy by model on the 60 common Kaggle windows from two participants.

![Fig. 6. Keyboard, mouse and combined scores for each Kaggle model on the same windows and folds.](../parts/part4/figures/07_modality_comparison.png)

Figure 7. Keyboard, mouse and combined scores for each Kaggle model on the same windows and folds.

## 4.5 Participant Level Performance and Error Analysis

Pooled balanced accuracy averages class recalls after summing fold confusion counts. Equal-participant balanced accuracy averages fold balanced accuracies, giving each person equal weight [23]. Because each class can be distributed differently across people, pooling gives different weights to each person's sensitivity and specificity. For Kaggle mouse logistic regression, the pooled value is 0.605 while the equal-person value is 0.438. The two folds are 0.389 and 0.486. This difference follows from aggregation and the opposing class prevalences, without evidence about psychological causes.

**TABLE IX. Figshare mouse-only participant folds**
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

**TABLE X. Kaggle common-cohort participant folds**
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

F and K identifiers are ordinal held-out folds. The matrix convention is true labels in rows and predicted labels in columns. A false positive is a negative window predicted positive. A false negative is a positive window predicted negative. The pooled matrices appear in the source-specific sections above. The companion numerical file also contains every fold matrix. Precision is zero if there are no positive predictions, and all scores shown are rounded only for display.

**TABLE XI. Figshare descriptive bootstrap of mean held-out BA**
| Model | Mean BA | 2.5th percentile | 97.5th percentile |
| --- | --- | --- | --- |
| LR | 0.806 | 0.667 | 1.000 |
| RF | 0.556 | 0.250 | 0.833 |
| SVM | 0.778 | 0.583 | 1.000 |
| Dummy | 0.500 | 0.500 | 0.500 |

The bootstrap resamples the three saved participant BA values 2,000 times with replacement and takes percentile bounds without fitting new models. A constant dummy fold BA yields a degenerate descriptive interval. Window-level variation differs from variation among participants, and overlapping training folds do not provide independent replications. Small-sample validation can understate uncertainty [23]. No population interval is available for the two-person secondary experiment, and the primary intervals should be read only as descriptions of these folds.

![Fig. 7. Pooled and equally weighted participant balanced accuracy for the Kaggle common cohort.](../parts/part4/figures/04_pooled_vs_participant.png)

Figure 8. Pooled and equally weighted participant balanced accuracy for the Kaggle common cohort.

![Fig. 8. Held-out balanced accuracy for the separate mouse-only evaluations. Panels use different targets and cohorts.](../parts/part4/figures/05_participant_performance.png)

Figure 9. Held-out balanced accuracy for the separate mouse-only evaluations. Panels use different targets and cohorts.

## 4.6 Discussion Interpretation and Limitations

The first finding is a mismatch between the available event streams and explicitly labeled baseline periods. The second is that a matched comparison can be executed in the secondary source, but neither pooled scores nor the variation of two folds establishes useful reliability across people. Weak positive recall and disagreement between aggregation choices warrant particular caution.

### Research questions
RQ1 is answered for the selected releases and thresholds. Figshare provides coordinate-based mouse features where movement is available, but keyup-dependent features are absent and no common keyboard–mouse observations qualify. Kaggle supplies paired keystrokes and mouse-speed samples for a matched comparison, with no calibrated speed unit or acquired trajectory data. RQ2 is addressed descriptively only in Kaggle. The three feature sets were compared on the same windows, and fusion offered isolated metric improvements without a consistent advantage. RQ3 is answered for the saved cohorts. Positive errors and the equal-person mean change the reading of pooled accuracy and BA. Reliable population uncertainty remains unresolved. RQ4 is answered as an inventory of excluded fields and retained records. The implementation did not measure disclosure risk.

### Relation to prior work
Typing behavior has been studied under sleep inertia and naturalistic office work [5], [6]. Our primary absence of keyboard windows is a coverage result under protocol baselines, so it does not contradict sensitivity of typing measures in those settings. Mouse-based fatigue studies using vertical movement and clicks have access to signals absent from the selected secondary data [11]. Multimodal affect work shares the secondary source but uses a different outcome and does not serve as an independent replication [18]. Record-wise identity confounding observed in repeated-measures studies motivates testing on people absent from training [21], [22].

### Threats to validity
For internal validity, participant separation and training-fold preprocessing reduce leakage. Selection into eligibility may still track activity level or tasks. Explicit baselines operationalize a protocol contrast, while subjective ratings can have different meanings across participants. Label calibration and cross-device synchronization remain unverified. The available streams also differ in event granularity and in the type of mouse information they preserve. These are measurement and construct limitations. Generalization is limited by two or three people, fixed baseline models, no hyperparameter search and no external validation. Class imbalance and sparse positive windows increase metric sensitivity to individual predictions. No significance test supports claims of superiority.

### Privacy and practical implications
Key identities, typed content, raw positions, timestamps and contextual fields are excluded from model inputs. Local raw files and aggregate patterns still carry exposure. The project demonstrates minimization and does not implement a differential privacy mechanism [20] or establish anonymity. A future consented study could predefine a validated outcome, record synchronized input events in labeled intervals, collect more participants and reserve an external cohort. A registered analysis could compare modalities on common observations, examine sensitivity to the window rules and separately test disclosure risk. The present evidence supports feasibility assessment and data-design improvements. Clinical deployment remains outside the evidence base.

# Chapter 5 Impacts of the Project
## 5.1 Impact on societal, health, safety, legal and cultural issues
Everyday computer interactions provide a possible basis for voluntary fatigue awareness in occupational research, human-computer interaction studies and adaptive interfaces. A future interface could offer a break prompt or adapt task presentation. The completed project assessed offline data feasibility and held-out classifier behavior. It collected no evidence of improvements in productivity, user acceptance or health.

Behavioral fatigue indicators could complement questionnaires or controlled performance measures in future research. The present labels represent a protocol contrast and subjective categories. Clinical validity remains unestablished. False alarms and missed positives in the saved results also rule out relying on these models for fitness-for-duty assessments or safety-critical decisions.

Keyboard and mouse logs may disclose behavior and identity. Prior keyboard and mouse authentication work illustrates why removing content does not eliminate identity signals [10], [15]. This project excludes direct identifiers and content from predictors, but locally retained inputs and numerical patterns still carry risk. Formal differential privacy requires a defined mechanism [20], which is outside the implemented processing. Responsible reuse should follow recorded license terms and institutional policies for consent, access, retention and sharing. The public dataset records establish attribution and version context [25], [26]. They do not establish the consent conditions for every future reuse.

Language, keyboard layout, device familiarity, working habits and accessibility needs can influence behavior. A prospective study should test these factors across consenting groups before drawing cultural or demographic conclusions. Voluntary participation and safeguards against punitive monitoring would matter in a workplace setting.
## 5.2 Impact on environment and sustainability
The implementation uses existing computing resources and conventional supervised models. No significant dedicated hardware expenditure was reported. Training, data processing and storage consume resources, but energy use, emissions and lifecycle impacts were not measured. Reusing frozen outputs for reporting, limiting acquisitions to relevant files and documenting efficient batch processing can reduce avoidable work. A future study could record runtime, hardware and energy measurements before assessing environmental effects.

# Chapter 6 Project Planning and Budget
## 6.1 Project planning
The timeline records dated evidence, not inferred start or completion dates for each task. September and October milestones come from the historical Git audit. The November milestone comes from the project validation record. The departmental review and submission date remain pending.

**TABLE XII. Project timeline and evidence**
| Stage | Date or status | Basis |
|---|---|---|
| Research topic selection | Exact date unrecorded | Project setup recorded September 30, 2026 |
| Literature review | October 25, 2026 milestone | Literature material added in historical log |
| Dataset investigation | By November 20, 2026 | Recorded dataset audit |
| Dataset acquisition | By November 20, 2026 | Selected-file verification record |
| Data preprocessing | By November 20, 2026 | Executed audit and validation |
| Feature engineering | By November 20, 2026 | Saved window features |
| System architecture | December 4, 2026 documented revision | Part 3 flowchart and review |
| Machine learning implementation | By November 20, 2026 | Recorded model artifacts |
| Experimental evaluation | November 20, 2026 recorded run | Existing validation and result summaries |
| Results analysis | December 5, 2026 reporting checkpoint | Part 4 reporting and review artifacts |
| Research paper preparation | November 20, 2026 IEEE milestone | Existing manuscript format review |
| Capstone report preparation | December 12, 2026 integration | Current report preparation |
| Final review and submission | Proposed, dates pending | Supervisor and departmental confirmation |

**TABLE XIII. Confirmed contribution matrix**
| Activity | Most. Tasnima Nasrin | A.B.M Fuad Ahmed Nur | Kazi Hamim Ahmed |
|---|---|---|---|
| Research | Joint contribution | Joint contribution | Joint contribution |
| Implementation | Joint contribution | Joint contribution | Joint contribution |
| Individual assignments and hours | Unrecorded | Unrecorded | Unrecorded |

## 6.2 Project budget
The team reported no significant project-specific expenditure. Existing equipment, connectivity and licenses can have costs without creating an itemized project expense. No aggregate monetary total is available.

**TABLE XIV. Budget and confirmation status**
| Resource | Evidence | Amount or confirmation |
|---|---|---|
| Existing computer and local storage | Used for development and processing | Not separately recorded |
| Python and research libraries | Open-source pipeline dependencies | Not separately recorded |
| Selected public dataset access | No project access fee documented | Not separately recorded |
| Word and document preparation | Existing installed software | Not separately recorded |
| Internet and electricity | No project allocation documented | Not separately recorded |
| Printing, binding or submission | Requirements and charges pending | Not separately recorded |

# Chapter 7 Complex Engineering Problems and Activities
## 7.1 Complex engineering problems
Draft for supervisor validation. These entries map evidence to the template attributes. Formal accreditation assessment remains pending.

**TABLE XV. Complex engineering problem attributes**
| Code | Attribute | Project application | Evidence |
|---|---|---|---|
| P1 | Depth of knowledge required | Combines temporal signal extraction, supervised learning and privacy reasoning. K3–K8 correspondence awaits review. | Chapter 3 and Part 3 source map |
| P2 | Range of conflicting requirements | Increasing measurement detail can improve coverage while increasing disclosure risk. Strict eligibility protects comparability while shrinking samples. | Feature exclusions and eligibility audit |
| P3 | Depth of analysis required | Reconciles incomplete events, class imbalance and disagreement between aggregation methods. | Fold and confusion-matrix tables |
| P4 | Familiarity of issues | Standard classifiers are applied to incompatible clocks, outcome definitions and event formats. | Source-specific segmentation procedures |
| P5 | Extent of applicable codes | Dataset attribution and governance considerations were recorded. Standards applicability requires supervisor review. | Dataset card and license metadata |
| P6 | Extent of stakeholder involvement | Team collaboration is confirmed. External engagement and advisor consultation remain to be confirmed. | Contribution matrix |
| P7 | Interdependence | Coverage controls eligibility, which constrains fold construction and interpretation. | Architecture and cohort figures |

## 7.2 Complex engineering activities
Draft for supervisor validation. No official BAETE score or approval is recorded.

**TABLE XVI. Complex engineering activity attributes**
| Code | Attribute | Project application | Evidence |
|---|---|---|---|
| A1 | Range of resources | Uses existing computing, Python, scikit-learn, Jupyter, research datasets, academic literature and the GitHub workspace. | Environment pins, notebooks and repository audit |
| A2 | Level of interactions | The three students collaborated in research and implementation. External interactions lack confirmation. | Confirmed contribution statement |
| A3 | Innovation | Documents a feasibility comparison with explicit eligibility, matched modality conditions and comparison of pooled and person-level outcomes. | Saved eligibility and evaluation records |
| A4 | Consequences to society and environment | Considers privacy exposure, false alarms, missed cases and use of computing resources. | Chapter 5 and observed confusion counts |
| A5 | Familiarity | Adapts established tools to sparse event coverage and distinct dataset targets. | Loading, feature, validation and reproducibility records |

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

# References

[1] M. A. S. Boksem, T. F. Meijman, and M. M. Lorist, “Effects of mental fatigue on attention: An ERP study,” *Cognitive Brain Research*, vol. 25, no. 1, pp. 107-116, 2005. https://doi.org/10.1016/j.cogbrainres.2005.04.011

[2] D. van der Linden, M. Frese, and T. F. Meijman, “Mental fatigue and the control of cognitive processes: effects on perseveration and planning,” *Acta Psychologica*, vol. 113, no. 1, pp. 45-65, 2003. https://doi.org/10.1016/s0001-6918(02)00150-6

[3] Y. Chen, W. Fang, B. Guo, and H. Bao, “The moderation effects of task attributes and mental fatigue on post-interruption task performance in a concurrent multitasking environment,” *Applied Ergonomics*, vol. 102, Art. no. 103764, 2022. https://doi.org/10.1016/j.apergo.2022.103764

[4] R. Varandas, R. Lima, S. Bermúdez I Badia, H. Silva, and H. Gamboa, “Automatic Cognitive Fatigue Detection Using Wearable fNIRS and Machine Learning,” *Sensors*, vol. 22, no. 11, Art. no. 4010, 2022. https://doi.org/10.3390/s22114010

[5] A. Acien, A. Morales, R. Vera-Rodriguez, J. Fierrez, I. Mondesire-Crump, and T. Arroyo-Gallego, “Detection of Mental Fatigue in the General Population: Feasibility Study of Keystroke Dynamics as a Real-world Biomarker,” *JMIR Biomedical Engineering*, vol. 7, no. 2, Art. no. e41003, 2022. https://doi.org/10.2196/41003

[6] M. de Jong, A. M. Bonvanie, J. Jolij, and M. M. Lorist, “Dynamics in typewriting performance reflect mental fatigue during real-life office work,” *PLOS ONE*, vol. 15, no. 10, Art. no. e0239984, 2020. https://doi.org/10.1371/journal.pone.0239984

[7] H. W. Liang, Y. H. Hwang, and F. H. Chang, “Temporal Change in Bimanual Interkeypress Intervals and Self-Reported Symptoms During Continuous Typing,” *Journal of Occupational Rehabilitation*, vol. 18, no. 4, pp. 319-325, 2008. https://doi.org/10.1007/s10926-008-9150-3

[8] Y. Fang et al., “Patterns of smartphone typing performance by time awake: implications for unobtrusive ambulatory mental fatigue assessment,” *PLOS Digital Health*, vol. 5, no. 3, Art. no. e0001281, 2026. https://doi.org/10.1371/journal.pdig.0001281

[9] M. Ulinskas, R. Damaševičius, R. Maskeliūnas, and M. Woźniak, “Recognition of human daytime fatigue using keystroke data,” *Procedia Computer Science*, vol. 130, pp. 947-952, 2018. https://doi.org/10.1016/j.procs.2018.04.094

[10] K. S. Killourhy and R. A. Maxion, “Comparing anomaly-detection algorithms for keystroke dynamics,” *2009 IEEE/IFIP International Conference on Dependable Systems and Networks*, pp. 125-134, 2009. https://doi.org/10.1109/dsn.2009.5270346

[11] R. Hagimoto, E. Kamioka, C. M. Tran, and P. X. Tan, “Fatigue Detection Using Computer Mouse Operation Patterns,” *2025 the 15th International Workshop on Computer Science and Engineering (WCSE 2025)*, pp. 195–200, 2025. https://doi.org/10.18178/wcse.2025.06.031

[12] H. Rheem, V. Verma, and D. V. Becker, “Use of Mouse-tracking Method to Measure Cognitive Load,” *Proceedings of the Human Factors and Ergonomics Society Annual Meeting*, vol. 62, no. 1, pp. 1982-1986, 2018. https://doi.org/10.1177/1541931218621449

[13] N. Banholzer, S. Feuerriegel, E. Fleisch, G. F. Bauer, and T. Kowatsch, “Computer Mouse Movements as an Indicator of Work Stress: Longitudinal Observational Field Study,” *Journal of Medical Internet Research*, vol. 23, no. 4, Art. no. e27121, 2021. https://doi.org/10.2196/27121

[14] P. Freihaut, A. S. Göritz, C. Rockstroh, and J. Blum, “Tracking stress via the computer mouse? Promises and challenges of a potential behavioral stress marker,” *Behavior Research Methods*, vol. 53, no. 6, pp. 2281-2301, 2021. https://doi.org/10.3758/s13428-021-01568-8

[15] M. Antal and E. Egyed-Zsigmond, “Intrusion detection using mouse dynamics,” *IET Biometrics*, vol. 8, no. 5, pp. 285-294, 2019. https://doi.org/10.1049/iet-bmt.2018.5126

[16] M. Naegelin et al., “An interpretable machine learning approach to multimodal stress detection in a simulated office environment,” *Journal of Biomedical Informatics*, vol. 139, Art. no. 104299, 2023. https://doi.org/10.1016/j.jbi.2023.104299

[17] D. R. da C. Silva, Z. Wang, and R. Gutierrez-Osuna, “Towards Participant-Independent Stress Detection Using Instrumented Peripherals,” *IEEE Transactions on Affective Computing*, vol. 14, no. 1, pp. 773-787, 2023. https://doi.org/10.1109/taffc.2021.3061417

[18] R. Gautam, B. Lin, and M. Yang, “Few-Shot Learning for Detecting Affective States from Keyboard and Mouse Data,” *2024 IEEE 11th International Conference on Data Science and Advanced Analytics (DSAA)*, pp. 1-7, 2024. https://doi.org/10.1109/dsaa61799.2024.10722795

[19] J. Mescarenhas, J. P. M. Dhas, and D. P. Isravel, “Adaptive Micro-Break Scheduling Using Reinforcement Learning and Multi-Modal Fatigue Detection,” *2026 5th International Conference on Communication, Computing and Electronics Systems (ICCCES)*, pp. 1575-1581, 2026. https://doi.org/10.1109/iccces62661.2026.11436440

[20] C. Dwork and A. Roth, “The Algorithmic Foundations of Differential Privacy,” *Foundations and Trends® in Theoretical Computer Science*, vol. 9, no. 3-4, pp. 211-487, 2014. https://doi.org/10.1561/0400000042

[21] S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, and K. P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] E. Chaibub Neto et al., “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] G. Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[24] T. Saito and M. Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes
