# Exploratory Model Diagnostics

**IS 507 — GLP-1 Utilization & Health Needs Across U.S. States**  
**Contributor:** Koyou Wu  
**Status:** Preliminary real-data analysis

## Overview

This folder contains exploratory diagnostics investigating why the multiple linear regression (MLR) and decision tree models underperform relative to simple baselines. The analysis uses real-source data from Medicaid-specific BRFSS, quarterly SDUD prescription estimates, and Medicaid enrollment, rather than synthetic data.

## Files

| File | Description |
| --- | --- |
| `IS507_Model_Diagnostics.ipynb` | Correlation, outlier, residual, model comparison, and feature importance analysis. |
| `provisional_integrated_dataset.csv` | Input dataset combining BRFSS, SDUD, and Medicaid enrollment. |
| `provisional_oof_predictions.csv` | Input file containing provisional out-of-fold predictions and fold assignments. |
| `diagnostic_residuals.csv` | Exported state-quarter residuals, outlier flags, and quarter-mean predictions. |
| `diagnostic_state_errors.csv` | Exported state-level mean gaps and mean squared prediction errors. |

## Analysis

- State-level Pearson and Spearman correlations between disease prevalence and mean GLP-1 prescription rates.
- Outlier identification using the 1.5 × IQR rule, without removing observations.
- Residual analysis by state and quarter.
- Out-of-fold MSE comparison of MLR, decision tree, overall mean, and quarter mean baselines.
- Held-out permutation importance for the decision tree.

## How to Run

1. Keep the notebook and both provisional input CSV files in this folder.
2. Install the required Python packages if needed:

   ```bash
   pip install pandas numpy matplotlib scikit-learn jupyter
   ```

3. Open `IS507_Model_Diagnostics.ipynb` in Jupyter, with this folder as the working directory.
4. Restart the kernel and run all cells. The notebook generates the two diagnostic CSV files.

## Interpretation and Limitations

The analysis is based on provisional real-source data, including estimates for suppressed SDUD prescription counts. Annual disease prevalence is repeated across quarters. State-level correlations are descriptive, and residuals do not directly establish access barriers. The five state-grouped cross-validation folds are inherited from the provisional predictions and have not been verified against the team's exact fold assignments. Results should be revisited once the final research question, dataset, suppression treatment, and evaluation settings are confirmed.
