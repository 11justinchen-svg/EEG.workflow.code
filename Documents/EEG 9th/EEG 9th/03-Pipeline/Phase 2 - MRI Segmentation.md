---
tags: [pipeline]
status: not-started
---

# Phase 2 — MRI Segmentation

## Goal
Segment stroke lesion and peri-lesional cortex from structural MRI to define scaffold target geometry.

## Inputs
- T1-weighted MRI (.nii or .dcm)
- Optional: FLAIR for lesion delineation

## Steps
- [ ] 1. Skull stripping (FSL BET or FreeSurfer)
- [ ] 2. Lesion segmentation (manual or automated)
- [ ] 3. Peri-lesional zone delineation
- [ ] 4. Register to EEG source space (MNI)
- [ ] 5. Export geometry for scaffold generation

## Outputs
- `lesion_mask.nii`
- `perilesional_roi.nii`
- `mni_transform.mat`

## Tools
- FSL / FreeSurfer / ANTs
- [[ATLAS v2.0]]

## Notes
