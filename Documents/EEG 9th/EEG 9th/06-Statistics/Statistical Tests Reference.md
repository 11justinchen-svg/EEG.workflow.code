---
tags: [statistics]
---

# Statistical Tests Reference

## Tests Used in This Project

### Mann-Whitney U
- **When to use:** Comparing two independent groups (healthy vs. stroke); non-normal distributions
- **Used for:** All 14 biomarker comparisons
- **Python:** `scipy.stats.mannwhitneyu`

### FDR Correction (Benjamini-Hochberg)
- **When to use:** Multiple comparisons (14 metrics = 14 p-values)
- **Used for:** Controlling false discovery rate across biomarker table
- **Python:** `statsmodels.stats.multitest.fdrcorrection`

### Cohen's d / Rank-Biserial Correlation
- **When to use:** Effect size for group comparisons
- **Used for:** Reporting magnitude alongside p-values
- **Python:** `pingouin.compute_effsize`

### Spearman Correlation
- **When to use:** Relationship between two ordinal/non-normal variables
- **Used for:** Biomarker-to-outcome correlation
- **Python:** `scipy.stats.spearmanr`

## Notes
