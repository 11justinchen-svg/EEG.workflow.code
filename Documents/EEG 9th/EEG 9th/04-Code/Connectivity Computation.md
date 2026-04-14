---
tags: [code]
---

# Connectivity Computation

## Purpose
Compute wPLI and dDTF connectivity matrices from cleaned EEG epochs.

## File Location
`/path/to/connectivity.py`

## Pseudocode
```
load_epochs(path)
  → compute_wPLI(freq_bands=[delta, theta, alpha, beta])
  → compute_dDTF(model_order=10)
  → assemble_connectivity_matrix()
  → save_as_csv()
```

## Dependencies
- MNE-Connectivity
- mne-bids
- scipy

## Known Issues / Notes
