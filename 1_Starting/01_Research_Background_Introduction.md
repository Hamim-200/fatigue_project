# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Research Background and Introduction

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

**Abstract—** A computer can record how a person types or moves a pointer, but the usefulness of those observations for fatigue research depends on when they occur and what the corresponding label measures. This study asks whether two existing data sources permit a fair comparison of keyboard, mouse and combined numerical features for people excluded from training. A thematic review distinguishes induced fatigue, time awake, self-reported fatigue, workload, stress and identity. These distinctions explain why published performance estimates cannot be transferred directly to the present study. In the Figshare release, no explicitly labeled window meets the keyboard event requirement. The Kaggle source permits a matched comparison on 60 windows from two people. Together, the cases establish the importance of reporting eligibility, label provenance, participant-level performance and residual privacy exposure before interpreting a classifier score.

**Index Terms—** Cognitive fatigue, keystroke dynamics, mouse dynamics, data minimization, participant-independent evaluation.

### A. Background of the Study
Cognitive or mental fatigue describes changes in perceived effort and in the ability or willingness to sustain cognitive performance after demanding activity. Its effects depend on what a task requires. During prolonged visual attention, responses slowed and both missed targets and false alarms increased [1]. Following sustained cognitive work, performance deteriorated on planning and flexibility tasks while a simple memory task showed no comparable decrement [2]. Interruptions can make these changes consequential at a workstation. In a multitasking experiment, fatigue affected how rapidly participants resumed their primary task [3]. Physical fatigue, by comparison, concerns the capacity to sustain muscular activity. During typing, discomfort, motor effort and attention can vary together. A pause or a slow movement cannot identify which changed.

Researchers have assessed fatigue through ratings, performance tests, electrophysiological measurements and wearable functional near-infrared spectroscopy (fNIRS) [1], [3], [4]. A physiological signal provides another observation of the task, but the experimental label still requires scrutiny. In the fNIRS study, early and late protocol periods defined the classification target. Effectiveness varied across personalized models [4]. Routine input devices offer a different opportunity. They can measure the timing of actions during ordinary work, subject to the condition that a person is actually using the observed device [5], [6].

### B. Keystroke Dynamics
Keystroke dynamics describe the timing and sequence of keyboard actions. Dwell time runs from pressing a key to releasing it. A press-to-press interval runs between successive presses and includes any intervening hold or overlap. Release-to-next-press timing answers a different question. A press rate counts events per unit of observation time. The spread of intervals, long gaps and changes in rate describe variability that a mean can conceal. Symptoms can increase during sustained typing even when average speed remains stable [7]. Smartphone results also suggest a nonlinear relationship between typing performance and time awake [8]. Release-based daytime fatigue classification [9] and fixed-password authentication [10] illustrate two different uses of similar timing observations.

The primary Figshare keyboard stream contains presses but no releases. Inter-press intervals are possible where sufficient events occur. Dwell is unobserved, and no primary labeled window qualifies for keyboard modeling. The secondary source supplies paired times, allowing summaries of holds for valid pairs inside the observation window. Neither rate is a words-per-minute estimate. The implementation omits typed text, and it does not reconstruct words to estimate typing accuracy.

### C. Mouse Dynamics
Mouse dynamics describe how a pointer moves and how buttons are used. Given successive timestamped coordinates, path distance is the sum of valid segment lengths, speed divides segment length by elapsed time, and acceleration measures change in velocity or speed per unit time according to the chosen definition. Click frequency counts observed button events per unit time. A gap in the event stream can mark reading, device switching or missing capture. The present analysis calls it an event gap without assuming the user was resting. A mouse-fatigue study used vertical movement and left clicks [11]. Other studies linked trajectories to experimentally manipulated workload [12] and examined their association with stress, with mixed findings [13], [14]. Cursor actions have also been used to recognize impostors [15].

Figshare provides timestamped coordinates and action types. The feature extractor excludes segments crossing tabs, gaps longer than two seconds and invalid time increments. Kaggle supplies sampled mouse speed of undocumented physical units. The secondary model summarizes these samples and their frequency. Coordinates and click histories were not acquired for that comparison, so the model cannot reproduce the movement–click correlation in [11].

### D. Multimodal Behavioral Analysis
Typing and pointing can sample different phases of one task. A person may alternate between composing text and selecting objects, so one channel may be sparse precisely when the other is active. Combining their summaries is meaningful only if the streams refer to the same person, interval and outcome. A simulated office study compared behavioral and cardiac features for stress and affect [16]. Instrumented-peripheral work tested pressure and timing under induced stress [17]. Few-shot classification of photographic affect categories used keyboard and mouse data from two people [18]. A break-scheduling framework explicitly includes typing rhythm and mouse movement among its fatigue-related inputs [19]. These studies motivate a matched comparison. They provide no general ordering of keyboard-only, mouse-only and combined fatigue classifiers.

### E. Privacy Considerations
Input logs can contain text, timestamps, window context, positions and stable movement rhythms. Even with identical typed content, timing can distinguish users [10]. Mouse-action sequences also supported impostor detection [15]. One concrete alternative is to retain timing and a limited correction marker at collection, as in the office typing study [6]. Our retrospective analysis has a different boundary. It excludes key identities, text, raw coordinates, application context, absolute times and participant identifiers from the predictor matrix. Identifiers remain necessary to keep a person's windows together during evaluation. Raw source files already retained locally remain sensitive.

Minimizing predictors limits direct exposure and can also remove useful context, such as target geometry or the reason for a pause. No experiment here measures the privacy–utility trade-off or an attacker's success. Differential privacy requires a specified randomized mechanism with a bound on how its output distribution changes between neighboring datasets [20]. This project specifies neither a privacy budget nor such a mechanism. Its title identifies a research direction. The demonstrated measure is data minimization.

## References cited in this document

[1] Maarten A.S. Boksem, Theo F. Meijman, Monicque M. Lorist, “Effects of mental fatigue on attention: An ERP study,” *Cognitive Brain Research*, vol. 25, no. 1, pp. 107-116, 2005. https://doi.org/10.1016/j.cogbrainres.2005.04.011

[2] Dimitri van der Linden, Michael Frese, Theo F Meijman, “Mental fatigue and the control of cognitive processes: effects on perseveration and planning,” *Acta Psychologica*, vol. 113, no. 1, pp. 45-65, 2003. https://doi.org/10.1016/s0001-6918(02)00150-6

[3] Yueyuan Chen, Weining Fang, Beiyuan Guo, Haifeng Bao, “The moderation effects of task attributes and mental fatigue on post-interruption task performance in a concurrent multitasking environment,” *Applied Ergonomics*, vol. 102, Art. no. 103764, 2022. https://doi.org/10.1016/j.apergo.2022.103764

[4] Rui Varandas, Rodrigo Lima, Sergi Bermúdez I Badia, Hugo Silva, Hugo Gamboa, “Automatic Cognitive Fatigue Detection Using Wearable fNIRS and Machine Learning,” *Sensors*, vol. 22, no. 11, Art. no. 4010, 2022. https://doi.org/10.3390/s22114010

[5] Alejandro Acien, Aythami Morales, Ruben Vera-Rodriguez, Julian Fierrez, Ijah Mondesire-Crump, Teresa Arroyo-Gallego, “Detection of Mental Fatigue in the General Population: Feasibility Study of Keystroke Dynamics as a Real-world Biomarker,” *JMIR Biomedical Engineering*, vol. 7, no. 2, Art. no. e41003, 2022. https://doi.org/10.2196/41003

[6] Marlon de Jong, Anne M. Bonvanie, Jacob Jolij, Monicque M. Lorist, “Dynamics in typewriting performance reflect mental fatigue during real-life office work,” *PLOS ONE*, vol. 15, no. 10, Art. no. e0239984, 2020. https://doi.org/10.1371/journal.pone.0239984

[7] Huey-Wen Liang, Yaw-Huei Hwang, Fu-Han Chang, “Temporal Change in Bimanual Interkeypress Intervals and Self-Reported Symptoms During Continuous Typing,” *Journal of Occupational Rehabilitation*, vol. 18, no. 4, pp. 319-325, 2008. https://doi.org/10.1007/s10926-008-9150-3

[8] Yu Fang, Peter Yang, Elena Frank, Cathy Goldstein, Aidan G. C. Wright, Amy S. B. Bohnert, Vik Kheterpal, Srijan Sen, Zhenke Wu, “Patterns of smartphone typing performance by time awake: implications for unobtrusive ambulatory mental fatigue assessment,” *PLOS Digital Health*, vol. 5, no. 3, Art. no. e0001281, 2026. https://doi.org/10.1371/journal.pdig.0001281

[9] Mindaugas Ulinskas, Robertas Damaševičius, Rytis Maskeliūnas, Marcin Woźniak, “Recognition of human daytime fatigue using keystroke data,” *Procedia Computer Science*, vol. 130, pp. 947-952, 2018. https://doi.org/10.1016/j.procs.2018.04.094

[10] Kevin S. Killourhy, Roy A. Maxion, “Comparing anomaly-detection algorithms for keystroke dynamics,” *2009 IEEE/IFIP International Conference on Dependable Systems and Networks*, pp. 125-134, 2009. https://doi.org/10.1109/dsn.2009.5270346

[11] Ryosuke Hagimoto, Eiji Kamioka, Chanh Minh Tran, Phan Xuan Tan, “Fatigue Detection Using Computer Mouse Operation Patterns,” *2025 the 15th International Workshop on Computer Science and Engineering (WCSE 2025)*, pp. 195–200, 2025. https://doi.org/10.18178/wcse.2025.06.031

[12] Hansol Rheem, Vipin Verma, D. Vaughn Becker, “Use of Mouse-tracking Method to Measure Cognitive Load,” *Proceedings of the Human Factors and Ergonomics Society Annual Meeting*, vol. 62, no. 1, pp. 1982-1986, 2018. https://doi.org/10.1177/1541931218621449

[13] Nicolas Banholzer, Stefan Feuerriegel, Elgar Fleisch, Georg Friedrich Bauer, Tobias Kowatsch, “Computer Mouse Movements as an Indicator of Work Stress: Longitudinal Observational Field Study,” *Journal of Medical Internet Research*, vol. 23, no. 4, Art. no. e27121, 2021. https://doi.org/10.2196/27121

[14] Paul Freihaut, Anja S. Göritz, Christoph Rockstroh, Johannes Blum, “Tracking stress via the computer mouse? Promises and challenges of a potential behavioral stress marker,” *Behavior Research Methods*, vol. 53, no. 6, pp. 2281-2301, 2021. https://doi.org/10.3758/s13428-021-01568-8

[15] Margit Antal, Előd Egyed-Zsigmond, “Intrusion detection using mouse dynamics,” *IET Biometrics*, vol. 8, no. 5, pp. 285-294, 2019. https://doi.org/10.1049/iet-bmt.2018.5126

[16] Mara Naegelin, Raphael P. Weibel, Jasmine I. Kerr, Victor R. Schinazi, Roberto La Marca, Florian von Wangenheim, Christoph Hoelscher, Andrea Ferrario, “An interpretable machine learning approach to multimodal stress detection in a simulated office environment,” *Journal of Biomedical Informatics*, vol. 139, Art. no. 104299, 2023. https://doi.org/10.1016/j.jbi.2023.104299

[17] Dennis R. da C. Silva, Zelun Wang, Ricardo Gutierrez-Osuna, “Towards Participant-Independent Stress Detection Using Instrumented Peripherals,” *IEEE Transactions on Affective Computing*, vol. 14, no. 1, pp. 773-787, 2023. https://doi.org/10.1109/taffc.2021.3061417

[18] Ramu Gautam, Beiyu Lin, Mei Yang, “Few-Shot Learning for Detecting Affective States from Keyboard and Mouse Data,” *2024 IEEE 11th International Conference on Data Science and Advanced Analytics (DSAA)*, pp. 1-7, 2024. https://doi.org/10.1109/dsaa61799.2024.10722795

[19] Jones Mescarenhas, Julia Punitha Malar Dhas, Deva Priya Isravel, “Adaptive Micro-Break Scheduling Using Reinforcement Learning and Multi-Modal Fatigue Detection,” *2026 5th International Conference on Communication, Computing and Electronics Systems (ICCCES)*, pp. 1575-1581, 2026. https://doi.org/10.1109/iccces62661.2026.11436440

[20] Cynthia Dwork, Aaron Roth, “The Algorithmic Foundations of Differential Privacy,” *Foundations and Trends® in Theoretical Computer Science*, vol. 9, no. 3-4, pp. 211-487, 2014. https://doi.org/10.1561/0400000042