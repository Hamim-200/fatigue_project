# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Discussion Interpretation and Limitations

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

The first finding is a mismatch between the available event streams and explicitly labeled baseline periods. The second is that a matched comparison can be executed in the secondary source, but neither pooled scores nor the variation of two folds establishes useful reliability across people. Weak positive recall and disagreement between aggregation choices warrant particular caution.

### Research questions
RQ1 is answered for the selected releases and thresholds. Figshare provides coordinate-based mouse features where movement is available, but keyup-dependent features are absent and no common keyboard–mouse observations qualify. Kaggle supplies paired keystrokes and mouse-speed samples for a matched comparison, with no calibrated speed unit or acquired trajectory data. RQ2 is addressed descriptively only in Kaggle. The three feature sets were compared on the same windows, and fusion offered isolated metric improvements without a consistent advantage. RQ3 is answered for the saved cohorts. Positive errors and the equal-person mean change the reading of pooled accuracy and BA. Reliable population uncertainty remains unresolved. RQ4 is answered as an inventory of excluded fields and retained records. The implementation did not measure disclosure risk.

### Relation to prior work
Typing behavior has been studied under sleep inertia and naturalistic office work [5], [6]. Our primary absence of keyboard windows is a coverage result under protocol baselines, so it does not contradict sensitivity of typing measures in those settings. Mouse-based fatigue studies using vertical movement and clicks have access to signals absent from the selected secondary data [11]. Multimodal affect work shares the secondary source but uses a different outcome and does not serve as an independent replication [18]. Record-wise identity confounding observed in repeated-measures studies motivates testing on people absent from training [21], [22].

### Threats to validity
For internal validity, participant separation and training-fold preprocessing reduce leakage. Selection into eligibility may still track activity level or tasks. Explicit baselines operationalize a protocol contrast, while subjective ratings can have different meanings across participants. Label calibration and cross-device synchronization remain unverified. The available streams also differ in event granularity and in the type of mouse information they preserve. These are measurement and construct limitations. Generalization is limited by two or three people, fixed baseline models, no hyperparameter search and no external validation. Class imbalance and sparse positive windows increase metric sensitivity to individual predictions. No significance test supports claims of superiority.

### Privacy and practical implications
Key identities, typed content, raw positions, timestamps and contextual fields are excluded from model inputs. Local raw files and aggregate patterns still carry exposure. The project demonstrates minimization and does not implement a differential privacy mechanism [20] or establish anonymity. A future consented study could predefine a validated outcome, record synchronized input events in labeled intervals, collect more participants and reserve an external cohort. A registered analysis could compare modalities on common observations, examine sensitivity to the window rules and separately test disclosure risk. The present evidence supports feasibility assessment and data-design improvements. Clinical deployment remains outside the evidence base.

## References

[5] A. Acien, A. Morales, R. Vera-Rodriguez, J. Fierrez, I. Mondesire-Crump, and T. Arroyo-Gallego, “Detection of Mental Fatigue in the General Population: Feasibility Study of Keystroke Dynamics as a Real-world Biomarker,” *JMIR Biomedical Engineering*, vol. 7, no. 2, Art. no. e41003, 2022. https://doi.org/10.2196/41003

[6] M. de Jong, A. M. Bonvanie, J. Jolij, and M. M. Lorist, “Dynamics in typewriting performance reflect mental fatigue during real-life office work,” *PLOS ONE*, vol. 15, no. 10, Art. no. e0239984, 2020. https://doi.org/10.1371/journal.pone.0239984

[11] R. Hagimoto, E. Kamioka, C. M. Tran, and P. X. Tan, “Fatigue Detection Using Computer Mouse Operation Patterns,” *2025 the 15th International Workshop on Computer Science and Engineering (WCSE 2025)*, pp. 195–200, 2025. https://doi.org/10.18178/wcse.2025.06.031

[18] R. Gautam, B. Lin, and M. Yang, “Few-Shot Learning for Detecting Affective States from Keyboard and Mouse Data,” *2024 IEEE 11th International Conference on Data Science and Advanced Analytics (DSAA)*, pp. 1-7, 2024. https://doi.org/10.1109/dsaa61799.2024.10722795

[20] C. Dwork and A. Roth, “The Algorithmic Foundations of Differential Privacy,” *Foundations and Trends® in Theoretical Computer Science*, vol. 9, no. 3-4, pp. 211-487, 2014. https://doi.org/10.1561/0400000042

[21] S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, and K. P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] E. Chaibub Neto et al., “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x
