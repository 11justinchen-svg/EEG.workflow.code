---
tags: [pipeline]
status: not-started
---

# Phase 1 — EEG Connectivity Analysis

## Goal
Extract graph-theory biomarkers from resting-state EEG to identify diaschisis signatures in stroke patients.

## Inputs
- Raw EEG (.edf or .set)
- Channel montage file
- Patient metadata

## Steps
- [ ] 1. Preprocessing (bandpass, artifact rejection, ICA)
- [ ] 2. Epoching (resting-state windows)
- [ ] 3. Compute wPLI connectivity matrix
- [ ] 4. Compute dDTF directed flow
- [ ] 5. Source localization via eLORETA
- [ ] 6. Extract graph metrics (SWI, clustering, path length, etc.)
- [ ] 7. Export biomarker table

## Outputs
- `connectivity_matrix.csv`
- `biomarkers_table.csv`

## Code
- [[Preprocessing Pipeline]]
- [[Connectivity Computation]]
- [[Graph Theory Metrics]]

## Notes
