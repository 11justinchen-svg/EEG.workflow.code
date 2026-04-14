---
tags: [pipeline]
status: not-started
---

# Phase 3 — Scaffold Generation

## Goal
Translate EEG connectivity maps and MRI geometry into a patient-specific scaffold design.

## Inputs
- `biomarkers_table.csv` (from Phase 1)
- `lesion_mask.nii` + `perilesional_roi.nii` (from Phase 2)

## Steps
- [ ] 1. Map connectivity gradient onto lesion geometry
- [ ] 2. Define channel/gradient architecture
- [ ] 3. Parameterize porosity, stiffness, and biochemical gradients
- [ ] 4. Export scaffold design (STL or JSON spec)

## Outputs
- `scaffold_design.stl`
- `scaffold_parameters.json`

## Notes
