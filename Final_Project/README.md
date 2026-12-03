# Final Project

## Predicting Changes in Medicaid GLP-1 Utilization Gaps Across U.S. States

**A Temporal Analysis, 2023–2025**

University of Illinois Urbana-Champaign

IS 507: Data, Statistical Models, and Information | Fall 2026 | Group 1

## Final Deliverables

- **[Final Report (PDF)](./%28Group%201%29%20Final%20Report_Medicaid%20GLP-1%20Utilization%20Gaps.pdf)**
- **[Final Presentation (PDF)](./%28Group%201%29%20Final%20Presentation_Medicaid%20GLP-1%20Utilization%20Gaps.pdf)**

## Research Question

Can historical utilization patterns predict whether states with relatively low Medicaid GLP-1 prescription rates narrow their utilization gaps, and does state-level disease prevalence provide additional predictive value?

## Research Design

The final project revises the initial regression-based research framework in response to midterm feedback and empirical findings.

Instead of estimating utilization gaps from disease prevalence alone, we define relative utilization gaps using quarterly median prescription rates and formulate a binary classification task to predict subsequent gap improvement.

The analytical framework includes:

- Integration of prescription, enrollment, and disease prevalence data from 2023 to 2025.
- Construction of a state-quarter panel containing 600 observations across 50 jurisdictions.
- Identification of 196 eligible classification observations across 32 jurisdictions.
- Forward-chaining validation using 2024 data and chronological evaluation using 2025 data.
- Comparison of disease-only, historical-only, and combined feature sets.
- Comparison of Logistic Regression, Random Forest, and Gradient Boosting models against baseline strategies.
- Exploratory model optimization, permutation importance, and feature ablation.
- Robustness analysis through quarterly evaluation, suppression sensitivity, and state-cluster bootstrap analysis.

## Repository Structure

    Final_Project/
    ├── Appendix_Figures/
    ├── Processed_Dataset/
    ├── Raw_Dataset/
    ├── Results/
    ├── (Group 1) Final Presentation_Medicaid GLP-1 Utilization Gaps.pdf
    ├── (Group 1) Final Report_Medicaid GLP-1 Utilization Gaps.pdf
    ├── 01_Data_Processing.ipynb
    ├── 02_Model_Analysis.ipynb
    ├── 03_Report_Visualizations.ipynb
    └── README.md

## Analytical Pipeline

The final analysis is organized into three Jupyter notebooks.

| Notebook | Description |
|---|---|
| **[01_Data_Processing.ipynb](./01_Data_Processing.ipynb)** | Data cleaning, GLP-1 prescription aggregation, Medicaid enrollment processing, BRFSS prevalence estimation, and dataset integration |
| **[02_Model_Analysis.ipynb](./02_Model_Analysis.ipynb)** | Initial regression, revised classification, baseline comparisons, model evaluation, exploratory optimization, feature diagnostics, and robustness analysis |
| **[03_Report_Visualizations.ipynb](./03_Report_Visualizations.ipynb)** | Generation of publication-ready figures using the exported analytical results |

### Analytical Workflow

    Raw Datasets
         |
         v
    01_Data_Processing.ipynb
         |
         v
    Processed Datasets
         |
         v
    02_Model_Analysis.ipynb
         |
         v
    Analytical Results
         |
         v
    03_Report_Visualizations.ipynb
         |
         v
    Appendix Figures

## Data Sources

| Dataset | Source | Description |
|---|---|---|
| [State Drug Utilization Data (SDUD)](https://data.medicaid.gov/dataset/158a1baa-5506-400a-8ec3-97756f0b0536) | CMS | Quarterly Medicaid prescription counts |
| [Medicaid Enrollment](https://data.medicaid.gov/dataset/6165f45b-ca93-5bb5-9d06-db29c692a360) | CMS | Monthly Medicaid enrollment |
| BRFSS ([2023](https://www.cdc.gov/brfss/annual_data/annual_2023.html), [2024](https://www.cdc.gov/brfss/annual_data/annual_2024.html), [2025](https://www.cdc.gov/brfss/annual_data/annual_2025.html)) | CDC | Survey-weighted obesity and diabetes prevalence among adults reporting Medicaid as their primary health coverage |

Raw datasets are not included in the repository due to their file sizes. Source links and dataset preparation instructions are available in the **[Raw_Dataset](./Raw_Dataset/)** directory.

Processed datasets are included to facilitate reproduction of the modeling analysis without downloading and processing the original raw datasets.

## Data and Results

| Directory | Contents |
|---|---|
| **[Raw_Dataset](./Raw_Dataset/)** | Original data source links and dataset preparation instructions |
| **[Processed_Dataset](./Processed_Dataset/)** | Cleaned, aggregated, and integrated datasets used in the analysis |
| **[Results](./Results/)** | Exported model performance metrics, diagnostic results, and robustness analysis |
| **[Appendix_Figures](./Appendix_Figures/)** | Figures included in the final report appendix |

## Main Results

### Selected Model Performance

The following table summarizes selected model performance on the 2025 evaluation data.

| Model | ROC-AUC | F1 | Accuracy | Balanced Accuracy |
|---|---:|---:|---:|---:|
| Majority | 0.5000 | 0.0000 | 56.25% | 50.00% |
| Always Positive | 0.5000 | 0.6087 | 43.75% | 50.00% |
| Prior Deficit | 0.4665 | 0.5000 | 50.00% | 50.79% |
| Previous Trend | 0.3188 | 0.2353 | 45.83% | 42.86% |
| Combined RF | 0.6966 | 0.6067 | 63.54% | 63.62% |
| Historical GB | 0.7324 | 0.6486 | 59.38% | 62.30% |
| Tuned GB | 0.6828 | 0.6517 | 67.71% | 67.86% |
| Reduced GB | **0.7392** | **0.6939** | **68.75%** | **70.11%** |

RF = Random Forest; GB = Gradient Boosting.

The reduced Gradient Boosting model achieved the strongest observed overall performance among the reported models. However, feature reduction was exploratory and informed by the 2025 evaluation results. These results should not be interpreted as independent confirmation of improved predictive performance.

### Key Findings

- The initial disease-based regression model failed to outperform a simple baseline.
- Historical utilization features consistently outperformed disease-only features across the three classification models.
- Adding disease prevalence did not consistently improve predictive performance.
- Previous gap change was the most informative historical predictor in exploratory model diagnostics.
- Removing the previous prescription rate produced a promising reduced model.
- Suppression sensitivity analysis showed relatively stable ROC-AUC but variation in threshold-based metrics.
- Quarterly performance declined substantially during 2025, limiting confidence in future predictive performance.

## Appendix Figures

The following figures are generated by `03_Report_Visualizations.ipynb` using exported analytical results.

| Figure | Description |
|---|---|
| [Figure A1](./Appendix_Figures/Figure_A1_Feature_Comparison.png) | Predictive performance across feature sets |
| [Figure A2](./Appendix_Figures/Figure_A2_Model_Performance.png) | Selected model performance comparison |
| [Figure A3](./Appendix_Figures/Figure_A3_Feature_Importance.png) | Permutation feature importance |
| [Figure A4](./Appendix_Figures/Figure_A4_Temporal_Stability.png) | Quarterly temporal performance |
| [Figure A5](./Appendix_Figures/Figure_A5_Suppression_Sensitivity.png) | Suppression sensitivity analysis |

## Reproducibility

### Software Requirements

The analysis was developed in Python using Jupyter notebooks.

Required Python packages include:

- pandas
- numpy
- scikit-learn
- scipy
- statsmodels
- matplotlib
- seaborn
- jupyterlab

Install the required packages using:

    pip install pandas numpy scikit-learn scipy statsmodels matplotlib seaborn jupyterlab

### Option 1. Reproduce the Complete Analytical Pipeline

1. Download or clone this repository.
2. Follow the instructions in the [Raw_Dataset](./Raw_Dataset/) directory to obtain the original datasets.
3. Set the working directory to `Final_Project/`.
4. Run the notebooks in the following order:

       01_Data_Processing.ipynb
       02_Model_Analysis.ipynb
       03_Report_Visualizations.ipynb

This workflow reconstructs the processed datasets, performs the modeling analysis, and generates the appendix figures.

### Option 2. Reproduce the Modeling Analysis

The processed datasets are already included in the repository.

To reproduce the modeling analysis without downloading the raw datasets:

1. Set the working directory to `Final_Project/`.
2. Run `02_Model_Analysis.ipynb`.
3. Run `03_Report_Visualizations.ipynb` to regenerate the appendix figures.

### Option 3. Reproduce the Report Visualizations Only

The analytical results are already included in the `Results/` directory.

To regenerate the appendix figures without repeating data processing or model training:

1. Set the working directory to `Final_Project/`.
2. Run `03_Report_Visualizations.ipynb`.

All notebooks use relative file paths based on the `Final_Project/` directory.

## Limitations and Recommendations

The outcome measures relative prescription utilization gap improvement rather than unmet medical need, healthcare access, or clinical outcomes.

The analysis is limited by small evaluation samples, suppressed prescription counts, reporting delays, temporal instability, and repeated evaluation of the same 2025 data.

The reduced model remains exploratory and requires independent temporal validation before any operational use.

Future research should incorporate Medicaid coverage policies, extend the observation period, and evaluate predictive performance using previously untouched temporal data.

## Academic Context

This project was conducted as part of IS 507: Data, Statistical Models, and Information at the University of Illinois Urbana-Champaign during Fall 2026.

The analysis is intended for academic exploration and hypothesis generation rather than clinical or operational decision-making.

For the complete project history, see the [main repository README](../README.md).
