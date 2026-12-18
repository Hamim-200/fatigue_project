# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Python Implementation and Data Pipeline

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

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