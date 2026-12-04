# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Literature Review

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

### A. Fatigue depends on how the outcome is defined
A useful distinction across the literature is between a state, the exposure expected to induce it and the observation used to measure it. Boksem and colleagues recorded subjective fatigue and changes in attention during prolonged work [1]. Van der Linden and colleagues compared performance across tasks after cognitive exertion [2]. Chen and colleagues manipulated interruptions as well as task complexity and fatigue [3]. These designs allow narrower inferences than a universal claim that mental fatigue slows every action. An individual can preserve performance on a simple task while planning or resumption becomes less efficient.

The distinction also affects interpretation of physiological models. Varandas and colleagues fitted models within each of ten volunteers and observed marked differences between people [4]. Their early and late labels depend on a protocol assumption. A successful within-person classifier can distinguish changes during a session even if its features are unsuitable for a new participant. Conversely, a lack of keyboard events in those periods says nothing about whether the physiological response exists. Reusing the associated HCI release requires an independent assessment of its event coverage.

### B. Typing studies agree on sensitivity but differ on the meaning of change
Acien and colleagues adapted a representation originally developed for authentication and tested it on sleep-inertia sessions [5]. This shows how a learned timing representation can distinguish particular conditions. Unlabeled habitual typing in the same paper supported a study of daily trends, with weaker evidence about a person's fatigue at a particular instant. Ulinskas and colleagues used press and release information to recognize three qualitative daytime-fatigue classes [9]. Their reported accuracy concerns that particular classification task. It is not a benchmark for a binary self-rating task or for a dataset with presses alone.

Naturalistic and controlled studies also differ on the role of speed. In six weeks of office work, de Jong and colleagues observed that the balance between typing speed and correction changed with time of day [6]. Only 22 of 45 enrolled workers had sufficient continuous typing for analysis. Liang and colleagues found increasing symptoms and hand-specific interval changes during a 90-minute typing task despite stable average speed [7]. In 366 medical interns, Fang and colleagues linked smartphone typing speed nonlinearly to elapsed time since waking [8]. Task, device and time reference therefore change what one can infer from a slowing or speeding typist. The office study's exclusion count is particularly relevant here. A system that requires enough typing may systematically omit people or activities generating the least typing.

### C. Mouse evidence ranges from direct fatigue reports to null stress results
Hagimoto and colleagues compared recent mouse behavior with an early personal reference, relating vertical movement and left clicks to hourly reports of fatigue in ten students [11]. Their correlation rule achieved precision of 0.54 and recall of 0.53. Its precision advantage over the reported baselines came with lower recall than the random forest. Their comparison models used an 80/20 split of data points. A participant-held-out estimate is not established by that description. The early reference and the need for click and trajectory data are material differences from the present study.

Different tasks can produce opposing movement changes. Adding arithmetic demand reduced trajectory deviation in a pointing experiment, whereas decreasing the target size increased deviation [12]. In seven weeks of ordinary office work, a Bayesian analysis of 70 people found an association between self-reported stress and the speed–accuracy trade-off [13]. By contrast, four cursor tasks in a 994-person stress experiment showed little systematic discrimination despite a difference in reported stress [14]. The field study estimated an association under natural task selection. The experiment asked whether an induced condition could be recognized across people. Neither is a direct validation of mouse speed as an indicator of fatigue.

### D. Combining inputs changes the measurement question
Naegelin and colleagues compared keyboard, mouse and heart-rate variability features from 90 participants in a simulated office. Gradient boosting with behavioral features performed well relative to the cardiac alternatives for the studied stress and affect targets [16]. Silva and colleagues evaluated instrumented keyboards and mice with participant holdout. Adding pressure to keyboard timing improved classification of induced stress relative to timing alone [17]. Pressure plus timing on one keyboard is a different comparison from combining ordinary mouse speed and keyboard timing. The feature set, availability of instrumentation and target all matter.

Gautam and colleagues used few-shot learning for sparsely represented photographic affect categories [18]. Their source overlaps with the present secondary study. Different labels and evaluation protocols prevent treating that work as independent replication. Mescarenhas and colleagues explicitly proposed multimodal fatigue-aware break scheduling [19]. The accessible abstract describes a system design without establishing participant-independent accuracy or the contribution of each peripheral. Together these publications establish precedents for multimodal monitoring, including fatigue-oriented designs. They leave open whether adding a sparse channel helps when all models must use the same people and intervals.

### E. Identity signal, content minimization and evaluation
The shared-password experiment of Killourhy and Maxion is useful because lexical content is held constant across users [10]. Timing differences remain useful to an authentication system in that setting. Antal and Egyed-Zsigmond obtained impostor discrimination from mouse actions, with differences across action types and session lengths [15]. Neither study measures re-identification from this project's aggregate features. Both give a reason to withhold any anonymity claim. De Jong and colleagues' selective key marking [6] illustrates a collection-level intervention. Our implementation can restrict modeling inputs after acquisition, but that cannot retroactively minimize the original collection. Nor can dropping columns certify differential privacy [20].

Validation has a related unit-of-analysis problem. Saeb and colleagues compared record-wise and subject-wise splits using real and simulated data [21]. Chaibub Neto and colleagues used permutations to show how repeated observations can carry identity signal into record-wise diagnostic estimates [22]. Diagnosis may be constant for a person while fatigue varies, so their numerical results do not quantify bias here. The design implication is to state the intended test unit and prevent the same individual appearing on both sides. Varoquaux's experiments further show why dispersion across folds can understate prediction uncertainty [23]. Holding people apart is necessary for the present question, but two independent test people remain two people.

With 49 negative and 11 positive secondary windows, always predicting the majority is correct on 49 of 60 windows while missing every positive. Saito and Rehmsmeier showed how evaluation under class imbalance changes when attention shifts to precision and recall [24]. Here we report positive-class errors, macro F1 and balanced accuracy, the mean of sensitivity and specificity. We do not infer a precision–recall curve from a single confusion matrix. Pooled class recalls weight people according to the number of examples they supply for each class. Equal-participant averaging answers a different question.

**TABLE I. Comparison of prior designs with the present feasibility question**

| Evidence | What it establishes | What remains open here |
|---|---|---|
| Typing [5], [6], [9] | Timing can distinguish selected states or vary across work periods. | Are there enough labeled presses or releases? |
| Mouse [11], [12] | Personal click–motion changes and task geometry can affect interpretation. | Can sampled speed recover either measure? |
| Joint inputs [16]–[19] | Multiple channels have been studied for stress, affect or fatigue-oriented scheduling. | Does fusion help on identical fatigue-labeled windows? |
| Evaluation [21]–[24] | Participant overlap, sample size and prevalence change interpretation. | Do pooled and per-person results agree? |
| Identity [10], [15] | Timing and movement can distinguish users in authentication tasks. | Which identifying inputs or residual traces remain? |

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

[21] Sohrab Saeb, Luca Lonini, Arun Jayaraman, David C. Mohr, Konrad P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] Elias Chaibub Neto, Abhishek Pratap, Thanneer M. Perumal, Meghasyam Tummalacherla, Phil Snyder, Brian M. Bot, Andrew D. Trister, Stephen H. Friend, Lara Mangravite, Larsson Omberg, “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] Gaël Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[24] Takaya Saito, Marc Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432