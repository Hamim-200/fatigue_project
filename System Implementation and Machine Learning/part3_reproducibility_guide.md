# Reproducibility guide

The evidence check can be run from the project root with .venv/Scripts/python.exe -B scripts/verify_paper_evidence.py. It reads frozen evidence. Use read-only operations to inspect JSON, notebook cells and dependency pins. The historical pytest suite includes skips when saved inputs are absent. Test execution can create cache files, so run it in a separate copy.

For an authorized rerun, make a complete writable copy including untracked implementation files and authorized local inputs. Create a Python 3.14 environment, install requirements.txt, verify file hashes and review where each entry point writes. The training CLIs have fixed repository-relative output paths. Supply an isolated project root or adapt the entry points before running.

| Entry point | Prerequisite and exact write boundary |
|---|---|
| python -m src.train | Local Figshare core; overwrites primary feature CSV and results JSON |
| python -m src.secondary | Local Kaggle TSVs; overwrites secondary features, audit and results. The optional download flag accesses Kaggle. |
| python scripts/report_results.py | Both saved results and raw directories; overwrites metrics CSV, experimental results Markdown and local hashes |
| python scripts/build_notebooks.py | Writes replacement notebook sources |
| python scripts/execute_notebooks.py | Writes kernel configuration, executes notebooks and overwrites saved notebook outputs and previews. Relevant notebooks also write derived evidence. |
| python scripts/build_paper_draft.py | Rewrites the manuscript draft |
| python scripts/verify_ieee_manuscript.py | Writes verification artifacts despite its name |
| src/peek.py and notebooks/01_labels.ipynb | Legacy external-drive dependency. The former can print records. Keep outside reproduction runs. |

Never treat a green run with skipped artifact checks as a full reproduction. Keep new outputs apart from the reference copy. Compare inventories, eligibility, fold membership, class counts and confusion matrices before interpreting score differences.
