# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Software Testing and Reproducibility

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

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