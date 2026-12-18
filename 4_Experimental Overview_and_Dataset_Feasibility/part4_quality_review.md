# Part 4 quality review

## Numerical reconciliation

The read-only evidence verifier passed all 29 frozen-file checks and reconciled saved cohort counts, confusion matrices, fold summaries, the baseline metrics CSV and the experimental notebook. The Part 4 generator separately recomputes accuracy, balanced accuracy, positive precision, positive recall and macro F1 from each pooled and fold confusion matrix. It reconciles fold class marginals with the eligible feature rows, verifies that fold matrices sum to the pooled matrix and checks equal-participant scalar means against the stored means. The report contains 16 evaluated model–feature configurations, 36 model-specific fold summaries and 52 pooled or fold confusion matrices. There are three distinct Figshare test groups and two distinct Kaggle test groups, reused within their respective evaluations.

The three primary common-cohort comparisons are recorded as not estimable. There is no secondary population interval. The primary percentile intervals are reported as descriptive participant resampling. No reusable window-level prediction ledger or individual bootstrap draws were found in the inspected results. Consequently, the chapter reports saved counts and scores and does not reconstruct per-window predictions, ROC curves or uncertainty from absent records.

## Interpretation and citations

The source traceability CSV identifies JSON paths and validation for all configurations. The eligibility CSV reconciles inclusion and exclusion to the source feature rows. The RQ matrix links all four Part 1 questions to evidence and limitations. The modality comparison uses the same secondary cohort and folds. The discussion recognizes the distinction between protocol baselines and subjective categories, instability with few participants, and lack of measured privacy guarantees. The numerical references and entry text match Part 1.

## Figures and formatting

The eight image files are derived from saved evidence, including separate confusion heatmaps by source. The editable generator supports `--charts-only` in the project Python environment and `--documents-only` in an environment with lxml and Pillow. It reads the existing evidence and writes Part 4 deliverables. It does not train models. The existing IEEE A4 template supplied the document styles and section geometry. Template styles were checked byte for byte in the seven DOCX files. Microsoft Word opened and exported all seven. The initial 19 PDF pages were visually checked. The targeted revision below records the final pagination.

## Final page counts

| Document | Pages |
|---|---:|
| Experimental overview and dataset feasibility | 2 |
| Figshare experimental results | 2 |
| Kaggle experimental results | 2 |
| Model and modality comparison | 1 |
| Participant-level performance and error analysis | 2 |
| Discussion, interpretation and limitations | 1 |
| Integrated Part 4 | 7 |

## Preservation

All 29 frozen evidence files and 58 files in the historical baseline inventory matched their recorded hashes after export. Work was confined to the Part 4 directory. No experiments, downloads, retraining or Git actions were performed.

## Targeted revision

The traceability CSV identifies the three-value descriptive bootstrap for the separate Figshare mouse-only exploration and the unavailable intervals for all Kaggle configurations. The unavailable primary common-cohort mouse comparison has its own status and source path. RQ1 states the zero eligible Figshare common windows and the 60 eligible Kaggle common windows from two participants. Only the two metadata CSVs changed among the numerical and traceability exports.

Selected figure display sizes were adjusted without changing figure files or caption text. The short participant-analysis reference list follows the final figure in the full-width section. Word re-exported both documents, reducing their counts from three to two and eight to seven. All nine affected PDF pages were visually inspected. Table headers, references and figure links were retained. The Word text hashes match the pre-layout hashes, including all figures’ captions, table entries and references. The authored manuscript Markdown remains in sync because the edits were pagination-only. All 29 frozen evidence hashes match.
