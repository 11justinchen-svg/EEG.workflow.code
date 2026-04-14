---
tags: [code]
---

# ML Classification

## Purpose
Classify EEG connectivity patterns as healthy vs. stroke, and identify diaschisis severity.

## File Location
`/path/to/classifier.py`

## Model(s)
- [ ] Random Forest (baseline)
- [ ] SVM with RBF kernel
- [ ] XGBoost

## Features
- 14 graph-theory biomarkers from [[Graph Theory Metrics]]
- Frequency-band-specific wPLI features

## Evaluation
- Leave-one-subject-out cross-validation
- Metrics: AUC, accuracy, F1

## Known Issues / Notes
