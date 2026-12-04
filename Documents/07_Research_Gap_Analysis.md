# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Research Gap Analysis

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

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

The privacy gap concerns evidence of residual risk. Authentication studies [10], [15] establish that behavior can distinguish users in their study settings. Whether a person can be linked using these particular window summaries remains untested.

## References cited in this document

[5] Alejandro Acien, Aythami Morales, Ruben Vera-Rodriguez, Julian Fierrez, Ijah Mondesire-Crump, Teresa Arroyo-Gallego, “Detection of Mental Fatigue in the General Population: Feasibility Study of Keystroke Dynamics as a Real-world Biomarker,” *JMIR Biomedical Engineering*, vol. 7, no. 2, Art. no. e41003, 2022. https://doi.org/10.2196/41003

[6] Marlon de Jong, Anne M. Bonvanie, Jacob Jolij, Monicque M. Lorist, “Dynamics in typewriting performance reflect mental fatigue during real-life office work,” *PLOS ONE*, vol. 15, no. 10, Art. no. e0239984, 2020. https://doi.org/10.1371/journal.pone.0239984

[9] Mindaugas Ulinskas, Robertas Damaševičius, Rytis Maskeliūnas, Marcin Woźniak, “Recognition of human daytime fatigue using keystroke data,” *Procedia Computer Science*, vol. 130, pp. 947-952, 2018. https://doi.org/10.1016/j.procs.2018.04.094

[10] Kevin S. Killourhy, Roy A. Maxion, “Comparing anomaly-detection algorithms for keystroke dynamics,” *2009 IEEE/IFIP International Conference on Dependable Systems and Networks*, pp. 125-134, 2009. https://doi.org/10.1109/dsn.2009.5270346

[11] Ryosuke Hagimoto, Eiji Kamioka, Chanh Minh Tran, Phan Xuan Tan, “Fatigue Detection Using Computer Mouse Operation Patterns,” *2025 the 15th International Workshop on Computer Science and Engineering (WCSE 2025)*, pp. 195–200, 2025. https://doi.org/10.18178/wcse.2025.06.031

[12] Hansol Rheem, Vipin Verma, D. Vaughn Becker, “Use of Mouse-tracking Method to Measure Cognitive Load,” *Proceedings of the Human Factors and Ergonomics Society Annual Meeting*, vol. 62, no. 1, pp. 1982-1986, 2018. https://doi.org/10.1177/1541931218621449

[15] Margit Antal, Előd Egyed-Zsigmond, “Intrusion detection using mouse dynamics,” *IET Biometrics*, vol. 8, no. 5, pp. 285-294, 2019. https://doi.org/10.1049/iet-bmt.2018.5126

[16] Mara Naegelin, Raphael P. Weibel, Jasmine I. Kerr, Victor R. Schinazi, Roberto La Marca, Florian von Wangenheim, Christoph Hoelscher, Andrea Ferrario, “An interpretable machine learning approach to multimodal stress detection in a simulated office environment,” *Journal of Biomedical Informatics*, vol. 139, Art. no. 104299, 2023. https://doi.org/10.1016/j.jbi.2023.104299

[17] Dennis R. da C. Silva, Zelun Wang, Ricardo Gutierrez-Osuna, “Towards Participant-Independent Stress Detection Using Instrumented Peripherals,” *IEEE Transactions on Affective Computing*, vol. 14, no. 1, pp. 773-787, 2023. https://doi.org/10.1109/taffc.2021.3061417

[18] Ramu Gautam, Beiyu Lin, Mei Yang, “Few-Shot Learning for Detecting Affective States from Keyboard and Mouse Data,” *2024 IEEE 11th International Conference on Data Science and Advanced Analytics (DSAA)*, pp. 1-7, 2024. https://doi.org/10.1109/dsaa61799.2024.10722795

[19] Jones Mescarenhas, Julia Punitha Malar Dhas, Deva Priya Isravel, “Adaptive Micro-Break Scheduling Using Reinforcement Learning and Multi-Modal Fatigue Detection,” *2026 5th International Conference on Communication, Computing and Electronics Systems (ICCCES)*, pp. 1575-1581, 2026. https://doi.org/10.1109/iccces62661.2026.11436440

[21] Sohrab Saeb, Luca Lonini, Arun Jayaraman, David C. Mohr, Konrad P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] Elias Chaibub Neto, Abhishek Pratap, Thanneer M. Perumal, Meghasyam Tummalacherla, Phil Snyder, Brian M. Bot, Andrew D. Trister, Stephen H. Friend, Lara Mangravite, Larsson Omberg, “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] Gaël Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[24] Takaya Saito, Marc Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432