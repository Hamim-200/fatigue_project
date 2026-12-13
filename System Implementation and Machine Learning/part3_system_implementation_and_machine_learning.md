# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Part 3 — System Implementation and Machine Learning

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

This chapter follows the implemented research pipeline from source files to participant-held-out predictions and saved evidence.

## I. System Architecture and Software Design

The system tests whether recorded keyboard and mouse behavior can support participant-held-out classification of fatigue-related outcomes. The Figshare path aligns browser input events with protocol baselines [25]. The Kaggle path aligns paired keystrokes and source-speed observations with subjective ratings [26]. Both paths produce numerical window rows and call the same validation implementation. Each invocation has its own input matrix, labels and fitted models.

FIGURE 1. Separate processing branches and their shared reporting endpoint

![Separate Figshare and Kaggle workflows](part3_architecture_flowchart.png)

[Editable flowchart source](part3_architecture_diagram.md)

The source package separates acquisition and schema validation in data_loader.py from Figshare feature construction in feature_extraction.py. Secondary acquisition, segmentation and feature assembly are in secondary.py. The preprocessing module controls eligible rows, predictor selection and fold transformations. train.py coordinates evaluation, returns nested results and writes primary artifacts from its command-line entry point. scripts/report_results.py reads both saved result files and writes a report and metrics CSV. Reporting brings the outputs together without pooling training data. Local inputs and derived files reside below data, notebooks document execution, tests check invariants, and docs preserves analysis decisions and evidence hashes.

The local interpreter is Python 3.14.10. Pandas handles event tables, NumPy handles numerical summaries and resampling, and scikit-learn handles pipelines, grouping and estimation. Matplotlib renders notebook figures. The notebook toolchain uses nbformat, nbclient, ipykernel and nbconvert. The dependency inventory appears in the reproducibility section.

The primary common cohort is empty, although a separate mouse-only cohort is evaluable. The secondary comparison contains two people. The software is a batch research pipeline. It supplies no prospective collector, deployed monitoring interface or externally validated detector. The modality selector is prefix-based and relies on a controlled schema.

## II. Python Implementation and Data Pipeline

The Python modules exchange pandas frames, numerical aggregates and JSON-compatible dictionaries. The virtual environment supplies the pinned packages. Notebook kernels use an explicitly configured interpreter when run by the execution helper. The notebook summaries below were obtained by reading stored cells and outputs.

TABLE I. Experimental notebooks
| Notebook | Inputs and implementation | Saved outputs |
| --- | --- | --- |
| 01_dataset_audit | Acquired inputs; audit_figshare and build_secondary | Schema, coverage and source audits (11 output objects) |
| 02_exploratory_analysis | Raw events; both feature builders | Eligibility and class distributions (2 output objects) |
| 03_feature_engineering | Raw events; feature builders and feature_columns | Derived feature CSVs and availability summaries (3 output objects) |
| 04_baseline_models | Raw events; both feature builders, run_figshare and run_secondary | Saved result JSON and model summaries (3 output objects) |
| 05_model_evaluation | Saved result JSON; read_json | Evaluation summaries and confusion visualizations (4 output objects) |

For Figshare, participant names are derived from baseline-description filenames. load_events reads a modality-specific CSV, checks required fields, rejects invalid time and stably sorts epoch-second records. baseline_intervals reads First and Last bounds and rejects nonfinite, reversed or overlapping intervals. build_figshare_features forms half-open 30-second windows that end at least ten seconds before the baseline end. It flags windows using five keydowns and ten movement events as modality-specific minima. The common experiment requires both flags. The distinct mouse-only analysis retains people with both labels.

For Kaggle, read_kaggle accepts a plain TSV or a one-member archive whose member name matches the expected stream. It reads the member in memory and drops wholly empty columns. parse_time validates naive fractional-second timestamps. build_secondary audits missingness, duplicates and backward steps, then sorts the usable event streams and ratings for alignment. Each window is bounded by the rating and the later of the preceding rating or five minutes before the current rating. Missing timestamps, duplicate rating times and unknown labels require correction before modeling. The code flags windows shorter than 30 seconds or having fewer than five presses or five nonnegative speed samples. Only common eligible rows pass to run_secondary. The cohort and model checks remain separate from parsing.

The feature assembler uses half-open membership, illustrated by the implementation expression events[(events.time >= start) & (events.time < end)]. This keeps events on a shared boundary from appearing in successive windows. The source-code map documents signatures, returns, responsibilities and validation behavior.

TABLE V. Pipeline entry points and contracts
| Function | Responsibility and return |
| --- | --- |
| read_json | Read UTF-8 BOM tolerant JSON into a Python value; parsing and I/O failures propagate |
| write_json | Write indented JSON after creating parent folders; nonfinite numbers are rejected |
| selected_figshare | Return a Boolean for the keyboard, mouse, baseline JSON and subject-information core |
| acquire_figshare | Fetch pinned metadata, check disk space and filenames, verify publisher MD5, return selected size and count |
| participants | Return sorted participant IDs derived from baseline filenames |
| load_events | Return checked CSV frame sorted by finite epoch seconds; reject modality, schema or timestamp violations |
| baseline_intervals | Return two labeled interval dictionaries; reject invalid or overlapping boundaries |
| read_kaggle | Return TSV frame without empty columns; reject unexpected ZIP member layout |
| profile | Return frame schema, row, missingness and timing diagnostics |
| audit_figshare | Return aggregate event coverage and baseline diagnostics |
| moments | Return finite-only mean, population SD and median keyed by prefix; empty returns NaN |
| keyboard_features | Return window keyboard counts and timing summaries with tab-local pairing |
| mouse_features | Return pointer counts and valid segment/gap aggregates |
| build_figshare_features | Return per-window labeled Figshare frame with eligibility flags; reject invalid window settings |
| feature_columns | Return schema-selected predictor column names; reject unknown modality |
| make_pipeline | Return scikit-learn median-imputation, scaling and classifier pipeline |
| eligible_rows | Return eligible reset-index rows for the designated cohort |
| check_design | Return reason for empty, undersized or single-class-per-person design; else None |
| assert_group_separation | Raise when train and test groups intersect |
| metrics | Return accuracies, precision, recall, macro F1 and fixed-order confusion counts |
| evaluate | Return guarded per-model pooled and participant metrics plus descriptive resampling interval when applicable |
| run_figshare | Return three common comparisons and a separate both-class mouse exploration |
| acquire_kaggle | Download individual manifest-selected TSVs; check stored or uncompressed size before writing newly fetched payload |
| parse_time | Return naive fraction-second datetimes; reject missing or invalid times |
| build_secondary | Return feature frame and audit; validate rating categories, timestamp uniqueness and lookback |
| run_secondary | Return three evaluations on identical eligible secondary windows |

## III. Keyboard and Mouse Feature Extraction Implementation

Let T denote window length in seconds and N the number of selected presses. Press rate is N/T in events per second. Given chronological press times tᵢ, inter-press intervals are tᵢ₊₁ − tᵢ in seconds. Both implementations count intervals greater than two seconds as pauses. For a finite series x with n observations, the mean is Σxᵢ/n, the population standard deviation is √(Σ(xᵢ − mean)²/n), and the median is the middle order statistic or the mean of the middle two. Empty finite series yield missing moments.

keyboard_features pairs holds by tab and key inside the window. A repeat down contributes to press counts but keeps the first pending press for that hold. Release-to-press differences reference the latest release in the same tab, which may be reused. The primary release contains no keyups, so hold and release-to-press moments are unavailable. Press intervals themselves can cross tab boundaries. In build_secondary the input row pairs press and release already. A hold is release minus press and counts only when nonnegative with release before the rating. The next valid pair's press minus the prior valid pair's release can be negative when the keys overlap.

In mouse_features, adjacent screen positions (xᵢ,yᵢ) yield dᵢ = √((xᵢ − xᵢ₋₁)² + (yᵢ − yᵢ₋₁)²). A usable segment has finite distance, the same tab and a positive time difference Δtᵢ of at most two seconds. Speed vᵢ = dᵢ/Δtᵢ is measured in pixels per second. Signed acceleration aᵢ = (vᵢ − vᵢ₋₁)/Δtᵢ requires two consecutive usable segments and has units of pixels per second squared. Distance sums usable segments. All event rows enter the event rate, whereas only explicit left and right click events enter the click rate. Event gaps include window boundaries. The inactivity proxy sums max(gap − 2, 0) seconds and the pause count counts gaps above two seconds.

Kaggle speed moments, count and count divided by T use nonnegative samples. Source speed units are undocumented. Its selected input supplies no coordinate-derived path, acceleration or click frequency. The standalone feature matrix distinguishes missing measurements, source-specific features and observed zero counts. Equal or reversed mouse times cannot yield infinite speed. Event count thresholds are eligibility screens, so an eligible row can still carry missing individual summaries.

TABLE II. Predictor definitions by source
| Feature | Figshare implementation | Kaggle implementation | Unit |
| --- | --- | --- | --- |
| kb_press_count | Window keydown count | Window press-row count | count |
| kb_press_hz | Press count / T | Press count / T | events/s |
| kb_pause_count | Count of inter-press gaps > 2 s | Same rule | count |
| kb_release_count | Count of release events (zero observed) | Number of valid pairs | count |
| kb_pair_count | Matched holds (zero observed) | Valid holds | count |
| kb_hold_seconds_{mean,std,median} | Paired hold duration; unavailable | Release minus press, valid pairs only (mean, population standard deviation and median) | seconds |
| kb_interkey_seconds_{mean,std,median} | Successive press-time differences (mean, population standard deviation and median) | Successive press-time differences (mean, population standard deviation and median) | seconds |
| kb_release_to_press_seconds_{mean,std,median} | Press minus last release in tab; unavailable | Press minus preceding valid pair release (mean, population standard deviation and median) | seconds |
| mouse_move_count | Count of Mouse Move events | Unavailable | count |
| mouse_event_hz | All mouse events / T | Unavailable | events/s |
| mouse_distance_pixels | Sum of valid segment lengths | Unavailable | pixels |
| mouse_click_hz | Explicit Left Click and Right Click count / T | Unavailable | events/s |
| mouse_idle_seconds | Sum of max(gap − 2 s, 0) | Unavailable | seconds |
| mouse_pause_count | Number of event gaps > 2 s | Unavailable | count |
| mouse_speed_pixels_s_{mean,std,median} | Valid segment speeds, pixels/s (mean, population standard deviation and median) | Unavailable | pixels/s |
| mouse_acceleration_pixels_s2_{mean,std,median} | Successive valid speed differences / current Δt, pixels/s² (mean, population standard deviation and median) | Unavailable | pixels/s² |
| mouse_sample_count | Unavailable | Nonnegative speed sample count | count |
| mouse_sample_hz | Unavailable | Valid speed samples / T | events/s |
| mouse_speed_source_units_{mean,std,median} | Unavailable | Nonnegative speeds, source units (mean, population standard deviation and median) | source units |

## IV. Machine Learning Model Implementation

Each supervised observation is a vector x of window aggregates paired with an outcome y. In the primary source y denotes protocol baseline position [25]. In the secondary source it denotes below-average versus at-least-average subjective fatigue [26]. Fit and prediction occur inside a source and a participant holdout fold.

Logistic regression uses a linear score z = wᵀx + b. The fitted probability is σ(z) = 1/(1 + exp(−z)), and log(p/(1 − p)) = z. Its boundary is linear in the transformed feature space. Balanced class weights alter the training loss contribution of each class. It provides a compact baseline whose linearity may miss interactions.

The random forest combines trees trained on bootstrap samples under the library defaults. Each split considers a random subset of features, and the classifier predicts from mean tree class probabilities. Minimum leaf size constrains very small partitions. Ensemble averaging can reduce variance relative to a single tree, while a small number of independent participants still limits the evidence.

The support vector classifier uses a soft margin with an RBF kernel K(x,z) = exp(−γ‖x − z‖²). Support vectors determine the boundary, and C controls the penalty for margin violations. The default gamma setting is scale. Scaling is fitted inside the fold because feature magnitudes affect the kernel. The dummy classifier predicts the training fold's most frequent class, providing a reference for the effect of class imbalance on accuracy. Saito and Rehmsmeier compare precision–recall and ROC displays for evaluating binary classifiers on imbalanced datasets [24].

TABLE III. Model configurations
| Model | Library | Explicit settings | Fold preprocessing and fit | Purpose |
| --- | --- | --- | --- | --- |
| Logistic regression | sklearn.linear_model | max_iter=3000, class_weight=balanced, random_state=498 | Median + indicators, scale, fit training people | Linear baseline |
| Random forest | sklearn.ensemble | n_estimators=200, min_samples_leaf=2, class_weight=balanced, random_state=498, n_jobs=1 | Same pipeline and folds | Tree ensemble |
| RBF SVM | sklearn.svm | C=1, kernel=rbf, class_weight=balanced | Same pipeline and folds | Nonlinear margin |
| Dummy | sklearn.dummy | strategy=most_frequent | Same pipeline and folds | Training majority |

These configurations compare linear, tree-based and nonlinear decision rules with a simple baseline. Configuration selection was fixed. The implementation contains no hyperparameter search.

## V. Model Training and Validation Implementation

feature_columns selects kb_ and/or mouse_ prefixes and excludes mouse_usable. It removes grouping and label information from X through the schema convention. The primary common comparison applies the same eligibility intersection to every modality. It stops before training on the empty cohort. The separate Figshare mouse exploration applies mouse eligibility and retains people who contribute both classes. Kaggle applies the common filter and permits two participants. The design guard checks the minimum cohort size and verifies both labels per person.

For each model and modality, LeaveOneGroupOut partitions by person. The code checks that the train and test group sets are disjoint, fits a new pipeline on training rows, predicts the held-out rows and writes those predictions into their original positions. A final check rejects incomplete out-of-fold coverage. A row split could allow identity-linked signals to cross sides [21], [22]. Fitting medians and scaling on the full dataset would expose held-out distributions. The fold pipeline fits median imputation, training-observed missingness indicators, retention of empty columns and standard scaling before estimating the classifier. Held-out rows use the previously fitted transformations.

In confusion matrices, rows are true classes, columns predicted classes and order is 0 then 1. Accuracy = (TP + TN)/N. Balanced accuracy = (TP/(TP + FN) + TN/(TN + FP))/2. Positive precision = TP/(TP + FP) and recall = TP/(TP + FN). Macro F1 averages classwise 2PR/(P + R). Metrics with a zero denominator use zero under the configured precision, recall and F1 conventions. A classifier that predicts no positives therefore gets zero positive precision.

The implementation reports pooled out-of-fold metrics and separate participant metrics. Equal-participant means average scalar fold scores. When at least three participants are present, it samples their existing balanced-accuracy scores with replacement 2,000 times using seed 498, then takes the 2.5th and 97.5th percentiles of resampled means. This descriptive procedure does not refit models or account for overlapping training sets. Small-sample validation uncertainty remains severe [23]. No interval is generated in the two-person comparison. Figshare and Kaggle use separate targets and separate models throughout.

## VI. Software Testing and Reproducibility

The test suite contains nine pipeline tests and three result-test functions. One result test is parameterized over both saved result files, yielding thirteen cases in the historical validation run. The tests cover pairing, event continuity, feature missingness, predictor selection, participant separation and arithmetic reconciliation. Missing result files cause result checks to skip. The suite does not measure branch coverage, verify raw licensing or establish generalization.

TABLE IV. Test contracts
| Test | Expected behavior |
| --- | --- |
| test_keyboard_pairing_repeats_and_boundary | Repeat-down keeps first pending time; window end is excluded |
| test_pairing_does_not_cross_tabs | Different tabs cannot complete a hold |
| test_keydown_only_hold_is_unknown | Keydown-only hold moments are missing |
| test_mouse_speed_ignores_pause_and_tab_jump | Large gaps and tab jumps are excluded from movement speed |
| test_equal_time_events_do_not_create_infinite_speed | Equal timestamps do not produce infinite speed |
| test_feature_allowlist_excludes_targets_and_identifiers | Labels, identifiers and eligibility flags are excluded |
| test_group_leakage_rejected | Shared group raises ValueError |
| test_missing_class_within_participant_rejected | Participant lacking a class is rejected |
| test_no_observations_produces_no_scores | Empty data yields not_estimable |
| test_confusion_matrices_reconcile_with_metrics | Saved confusion totals, class counts, accuracy, balanced accuracy and fold averages reconcile |
| test_primary_coverage_prevents_invented_keyboard_results | Primary common comparisons are all not_estimable |
| test_two_participants_do_not_receive_population_intervals | Both secondary folds exist and bootstrap interval is null |

Dependency versions are pinned by requirements.txt. The historical validation record reports thirteen passing cases. It is distinct from this read-only documentation review.

Local Python 3.14.10. Pinned packages are numpy 2.5.5, pandas 3.1.1, scikit-learn 1.9.1, scipy 1.18.1, matplotlib 3.11.2, nbformat 5.11.1, nbclient 0.11.0, ipykernel 7.4.0, nbconvert 7.17.2, pytest 9.2.0.

The freeze manifest records SHA-256 for 29 files. The hashes verify byte integrity against the chosen snapshot. The result verifier reads saved artifacts and independently reconciles outputs. The local raw-file checksum inventory records a different set of files and is separate from the Figshare MD5 checks.

The reproduction guide identifies entry points and their write effects. In an isolated project copy, supply authorized input files, compare the saved manifests, install the pinned requirements into a dedicated environment, and only then run the pipeline and checks. A fresh checkout may be incomplete because the existing project audit records untracked implementation files. The Kaggle download function uses a version-independent slug, so the saved manifest is essential to identify the historical selection. Timestamp synchronization and questionnaire calibration remain incomplete.

The five experimental notebooks have valid saved outputs. The older 01_labels notebook refers to an external Windows drive and is outside the experimental chain. The mouse-dynamics attachment has malformed JSON and concerns behavioral authentication according to the prior audit. It is outside the fatigue notebook series. Neither legacy artifact is a prerequisite.

## References

[21] S. Saeb, L. Lonini, A. Jayaraman, D. C. Mohr, and K. P. Kording, “The need to approximate the use-case in clinical machine learning,” *GigaScience*, vol. 6, no. 5, Art. no. gix019, 2017. https://doi.org/10.1093/gigascience/gix019

[22] E. Chaibub Neto et al., “Detecting the impact of subject characteristics on machine learning-based diagnostic applications,” *npj Digital Medicine*, vol. 2, no. 1, Art. no. 99, 2019. https://doi.org/10.1038/s41746-019-0178-x

[23] G. Varoquaux, “Cross-validation failure: Small sample sizes lead to large error bars,” *NeuroImage*, vol. 180, pp. 68-77, 2018. https://doi.org/10.1016/j.neuroimage.2017.06.061

[24] T. Saito and M. Rehmsmeier, “The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets,” *PLOS ONE*, vol. 10, no. 3, Art. no. e0118432, 2015. https://doi.org/10.1371/journal.pone.0118432

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes