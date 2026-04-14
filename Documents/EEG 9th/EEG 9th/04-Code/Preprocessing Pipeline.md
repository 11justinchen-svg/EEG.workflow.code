---
tags: [code]
---

# Preprocessing Pipeline

## Purpose
Clean raw EEG data: filter, remove artifacts, epoch into analysis windows.

## File Location
`/path/to/preprocessing.py`

## Pseudocode
```
load_raw_eeg(path)
  → apply_bandpass(1, 40 Hz)
  → notch_filter(60 Hz)
  → run_ICA()
  → reject_bad_components()
  → epoch(window=2s, overlap=50%)
  → save_cleaned_epochs()
```

## Dependencies
- MNE-Python
- NumPy

## Known Issues / Notes
