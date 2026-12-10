# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Data Acquisition and Selection

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

The historical acquisition selected files for a behavioral analysis rather than mirroring either repository. The Figshare version-specific API identifies version 3 and supplies filenames, byte counts, download URLs and computed MD5 values [25]. Of 171 release files (approximately 3.20 GB), the recorded acquisition retained 10 keyboard CSVs, 10 mouse CSVs and 41 participant/task metadata or result files. These 61 files total 52,270,233 bytes. All 61 matched publisher MD5 values. Screenshots and physiological signals were outside the analysis and were excluded.

The current reproduction function selects a narrower core of 31 files: ten keyboard CSVs, ten mouse CSVs, ten baseline-description JSONs and one subject-information CSV. The function checks the release version, available space and filename safety. It compares local or newly downloaded bytes with the published MD5 before accepting a file. This core selector does not recreate the entire historical selection. The release manifest records file sizes and membership in the core.

For Kaggle [26], the saved version-1 metadata and manifest identify twelve listed files. Eight individual files, comprising four types for each person, total 5,863,949 uncompressed bytes. Keyboard, mouse-speed, inactivity and rating files were selected. Raw coordinates and application-window logs were excluded to reduce exposure and because the secondary design uses speed summaries. The loader accepts plain TSV or a one-member ZIP wrapper. Acquisition checks uncompressed member size against the manifest for wrapped downloads and byte length for plain downloads. The loader also checks the expected member name. No upstream cryptographic digest was available. The download function uses the dataset slug without an immutable version parameter. Reproduction therefore requires comparing the returned metadata and manifest with the archived version-1 evidence.

Raw inputs were retained locally in the project's data directory. Locally recorded SHA-256 values identify the acquired artifacts for later comparison. They do not authenticate Kaggle files against a publisher digest. The dataset card records CC BY 4.0 for Figshare and CC BY-SA 4.0 for Kaggle. Attribution follows the records above. These metadata do not establish individual consent for additional uses.

## References

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes