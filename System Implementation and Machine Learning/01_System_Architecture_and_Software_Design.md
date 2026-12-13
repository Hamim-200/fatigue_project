# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## System Architecture and Software Design

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

The system tests whether recorded keyboard and mouse behavior can support participant-held-out classification of fatigue-related outcomes. The Figshare path aligns browser input events with protocol baselines [25]. The Kaggle path aligns paired keystrokes and source-speed observations with subjective ratings [26]. Both paths produce numerical window rows and call the same validation implementation. Each invocation has its own input matrix, labels and fitted models.

FIGURE 1. Separate processing branches and their shared reporting endpoint

![Separate Figshare and Kaggle workflows](part3_architecture_flowchart.png)

[Editable flowchart source](part3_architecture_diagram.md)

The source package separates acquisition and schema validation in data_loader.py from Figshare feature construction in feature_extraction.py. Secondary acquisition, segmentation and feature assembly are in secondary.py. The preprocessing module controls eligible rows, predictor selection and fold transformations. train.py coordinates evaluation, returns nested results and writes primary artifacts from its command-line entry point. scripts/report_results.py reads both saved result files and writes a report and metrics CSV. Reporting brings the outputs together without pooling training data. Local inputs and derived files reside below data, notebooks document execution, tests check invariants, and docs preserves analysis decisions and evidence hashes.

The local interpreter is Python 3.14.10. Pandas handles event tables, NumPy handles numerical summaries and resampling, and scikit-learn handles pipelines, grouping and estimation. Matplotlib renders notebook figures. The notebook toolchain uses nbformat, nbclient, ipykernel and nbconvert. The dependency inventory appears in the reproducibility section.

The primary common cohort is empty, although a separate mouse-only cohort is evaluable. The secondary comparison contains two people. The software is a batch research pipeline. It supplies no prospective collector, deployed monitoring interface or externally validated detector. The modality selector is prefix-based and relies on a controlled schema.

## References

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes