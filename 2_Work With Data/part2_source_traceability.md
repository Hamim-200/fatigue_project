# Methodological source traceability

## Dataset Sources and Descriptions

docs/dataset_card.md, docs/research_scope.md and docs/research_state.md; Figshare [25], Kaggle [26] and related protocol [4]. Source schemas and counts are recorded in the two derived audit JSONs.

## Data Acquisition and Selection

src/data_loader.py selected_figshare and acquire_figshare; src/secondary.py acquire_kaggle; docs/figshare_file_manifest.csv and docs/validation.md distinguish historical acquisition, core selection, publisher MD5 and local fingerprints.

## Data Preprocessing and Segmentation

src/data_loader.py participants, load_events, baseline_intervals and read_kaggle; src/feature_extraction.py build_figshare_features; src/secondary.py parse_time and build_secondary. docs/methodology.md documents inclusion rules and docs/experimental_results.md the counts.

## Fatigue Label Construction

src/data_loader.py baseline_intervals; src/secondary.py LOW, HIGH and build_secondary; docs/dataset_card.md and docs/experimental_results.md document proxy interpretation and eligible class counts.

## Keyboard and Mouse Feature Engineering

src/feature_extraction.py keyboard_features, mouse_features and moments; src/secondary.py build_secondary. tests/test_pipeline.py checks repeat downs, pairing boundaries, absent releases, tab jumps, long gaps and equal times.

## Privacy Methodology and Experimental Design

src/preprocessing.py feature_columns, eligible_rows, make_pipeline, check_design and assert_group_separation; src/train.py metrics, evaluate and run_figshare; src/secondary.py run_secondary. tests/test_pipeline.py covers overlap and class checks; tests/test_results.py reconciles confusion counts and interval policy. docs/baseline_metrics.csv and docs/phase6_evidence_freeze.json identify saved results and frozen inputs.

Citation numbering and publication details are retained from docs/parts/part1_research_foundation.md and docs/parts/part1_references.bib.