# Architecture flowchart

```mermaid
flowchart TB
  N00["Figshare v3"]
  N01["Keyboard and mouse CSVs"]
  N02["Protocol baseline windows"]
  N03["Numerical window features"]
  N04["Separate mouse-only cohort"]
  N05["Participant-held-out evaluation"]
  N06["figshare_results.json"]
  N00 --> N01 --> N02 --> N03 --> N04 --> N05 --> N06 --> R
  N10["Kaggle v1"]
  N11["Keyboard and mouse-speed TSVs"]
  N12["Pre-rating windows"]
  N13["Numerical window features"]
  N14["Common keyboard–mouse cohort"]
  N15["Participant-held-out evaluation"]
  N16["kaggle_results.json"]
  N10 --> N11 --> N12 --> N13 --> N14 --> N15 --> N16 --> R
  R["Report and metrics CSV"]
```

The Figshare common-modality comparison is not estimable. The reporting step consumes separate result files.
